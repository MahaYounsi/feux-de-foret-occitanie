

import datetime as dt
import gzip
import json
import pathlib
import sys

import pandas as pd
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from pipeline import config, fusion, nettoyage  # noqa: E402


def ms(annee, mois, jour, heure=12, minute=0):
    """Horodatage UTC en millisecondes, comme dans la BDIFF."""
    return int((dt.datetime(annee, mois, jour, heure, minute) - dt.datetime(1970, 1, 1)).total_seconds() * 1000)


def feu(numero, departement, date_ms, surface=10_000, nature="Accidentelle"):
    return {"OBJECTID": numero, "Annee": 2025, "Numero": numero, "Departement": departement, "Code_INSEE": "31555",
            "Nom_de_la_commune": "Toulouse", "Date_de_premiere_alerte": date_ms, "Surface_parcourue": surface,
            "Surface_foret": surface, "Nature": nature, "SurfaceFeuArriveeSecour": 100}


@pytest.fixture
def brut(tmp_path, monkeypatch):
    """Dossier brut minimal : BDIFF 2025 et Météo des forêts 2025 (séparateur « ; », département « 1 » sans zéro)."""
    monkeypatch.setattr(config, "DOSSIER_BRUT", tmp_path)
    monkeypatch.setattr(config, "COUCHES_BDIFF", {2025: "x"})
    monkeypatch.setattr(config, "ANNEES_MDF", [2025])
    feux = [
        feu(1, "31", ms(2025, 7, 10, 10)),                       # jour couvert, niveau 3 la veille
        feu(2, "31", ms(2025, 7, 9, 23, 30)),                    # 23 h 30 UTC = 1 h 30 le 10 juillet à Paris
        feu(3, "31", ms(2025, 7, 10, 10)),                       # doublon du n° 1
        feu(4, "31", None),                                      # sans date : retiré
        feu(5, "75", ms(2025, 7, 10, 10)),                       # hors Occitanie : retiré
        feu(6, "31", ms(2025, 1, 15, 10)),                       # hors période de l'indice
    ]
    feux[2]["Numero"] = 1
    (tmp_path / "bdiff_2025.json").write_text(json.dumps(feux), encoding="utf-8")
    csv = "\n".join([
        "num_dep;date;niveau_j1;niveau_j2",
        "31;2025-07-09 06:00:00;3;4",          # niveau du 10 juillet : 3
        "31;2025-07-09 16:00:00;2;4",          # second bulletin du même jour : le dernier est gardé
        "31;2025-07-08 06:00:00;1;2",          # niveau du 9 juillet : 1
        "31;2025-07-10 06:00:00;9;2",          # niveau hors de 1 à 4 : retiré
        "9;2025-07-09 06:00:00;2;2",           # « 9 » devient « 09 » (Ariège)
        "75;2025-07-09 06:00:00;2;2",          # hors Occitanie : retiré
    ])
    (tmp_path / "mdf_2025.csv.gz").write_bytes(gzip.compress(csv.encode("utf-8")))
    return tmp_path


def test_heure_de_paris_ete_et_hiver():
    assert nettoyage.heure_de_paris(ms(2025, 7, 10, 10)).hour == 12          # été : UTC+2
    assert nettoyage.heure_de_paris(ms(2025, 1, 15, 10)).hour == 11          # hiver : UTC+1
    assert nettoyage.heure_de_paris(ms(2025, 3, 30, 0, 59)).hour == 1        # avant le passage à l'heure d'été
    assert nettoyage.heure_de_paris(ms(2025, 3, 30, 1, 0)).hour == 3         # après


def test_nettoyage_des_feux(brut):
    rapport = {}
    feux = nettoyage.nettoyer_feux(rapport)
    assert sorted(feux["id"]) == ["2025-1", "2025-2", "2025-6"]              # doublon, sans date et hors région retirés
    assert feux.loc[feux["id"] == "2025-2", "date"].item() == "2025-07-10"   # jour local, pas jour UTC
    assert feux["surface_ha"].iloc[0] == pytest.approx(1.0)                  # 10 000 m² = 1 ha
    assert set(feux["groupe"]) == {"Haute-Garonne"}


def test_nettoyage_des_niveaux(brut):
    jours = nettoyage.nettoyer_niveaux({})
    niveau = lambda dep, jour: jours[(jours["departement"] == dep) & (jours["jour"] == jour)]["niveau"].item()
    assert niveau("31", pd.Timestamp("2025-07-10")) == 2     # D-013 : niveau J+1 publié la veille, dernier bulletin gardé
    assert niveau("31", pd.Timestamp("2025-07-09")) == 1
    assert niveau("09", pd.Timestamp("2025-07-10")) == 2     # « 9 » devient « 09 »
    assert set(jours["departement"]) == {"31", "09"}         # 75 retiré
    assert jours["niveau"].between(1, 4).all()               # le niveau 9 a été retiré
    assert not jours.duplicated(["departement", "jour"]).any()


def test_fusion_feux_et_jours(brut):
    rapport = {}
    feux, jours = fusion.fusionner(nettoyage.nettoyer_feux(rapport), nettoyage.nettoyer_niveaux(rapport), rapport)
    f = feux.set_index("id")
    assert bool(f.loc["2025-1", "en_saison"]) and f.loc["2025-1", "niveau"] == 2
    assert not bool(f.loc["2025-6", "en_saison"])             # 15 janvier : aucun niveau ce jour-là
    jour = jours[(jours["departement"] == "31") & (jours["jour"] == pd.Timestamp("2025-07-10"))].iloc[0]
    assert jour["nb_feux"] == 2                               # les feux 1 et 2 tombent le même jour local
    assert bool(jour["bdiff_publiee"])
    assert rapport["fusion"]["feux_hors_saison"] == 1

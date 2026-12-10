
import datetime as dt
import gzip
import io
import json

import pandas as pd

from pipeline import config


def _dernier_dimanche(annee, mois):
    jour = dt.date(annee, mois + 1, 1) - dt.timedelta(days=1)
    return jour - dt.timedelta(days=(jour.weekday() + 1) % 7)


def heure_de_paris(ms):
    """Horodatage UTC (millisecondes) → heure de Paris. UTC+2 du dernier dimanche de mars au dernier dimanche
    d'octobre (changement à 1 h UTC), UTC+1 sinon. Calcul explicite : ne dépend d'aucune base de fuseaux."""
    utc = dt.datetime(1970, 1, 1) + dt.timedelta(milliseconds=int(ms))
    debut = dt.datetime.combine(_dernier_dimanche(utc.year, 3), dt.time(1))
    fin = dt.datetime.combine(_dernier_dimanche(utc.year, 10), dt.time(1))
    return utc + dt.timedelta(hours=2 if debut <= utc < fin else 1)


def remplissage(serie):
    return round(100 * serie.notna().mean(), 1) if len(serie) else None


def nettoyer_feux(rapport):
    brut = []
    for annee in config.COUCHES_BDIFF:
        lignes = json.loads((config.DOSSIER_BRUT / f"bdiff_{annee}.json").read_text(encoding="utf-8"))
        for ligne in lignes:
            ligne["annee_bdiff"] = annee
        brut.extend(lignes)
    feux = pd.DataFrame(brut)
    etapes = [("lignes téléchargées", len(feux))]

    feux["departement"] = feux["Departement"].astype(str).str.strip().str.zfill(2)
    feux = feux[feux["departement"].isin(config.DEPARTEMENTS)]
    etapes.append(("dans les 13 départements d'Occitanie", len(feux)))

    avant = len(feux)
    feux = feux.drop_duplicates(subset=["annee_bdiff", "Numero", "departement"])
    etapes.append((f"doublons retirés ({avant - len(feux)})", len(feux)))

    avant = len(feux)
    feux = feux[feux["Date_de_premiere_alerte"].notna()]
    etapes.append((f"sans date de première alerte retirés ({avant - len(feux)})", len(feux)))

    locale = feux["Date_de_premiere_alerte"].map(heure_de_paris)
    propre = pd.DataFrame({
        "id": feux["annee_bdiff"].astype(str) + "-" + feux["Numero"].astype(str),
        "annee": feux["annee_bdiff"],
        "departement": feux["departement"],
        "nom_departement": feux["departement"].map(config.DEPARTEMENTS),
        "groupe": feux["departement"].map(config.groupe),
        "code_insee": feux["Code_INSEE"],
        "commune": feux["Nom_de_la_commune"],
        "alerte_locale": locale.dt.strftime("%Y-%m-%d %H:%M"),
        "date": locale.dt.strftime("%Y-%m-%d"),
        "heure": locale.dt.hour,
        "mois": locale.dt.month,
        # BDIFF : surfaces en m² (unité à confirmer dans la documentation), converties en hectares.
        "surface_ha": feux["Surface_parcourue"] / 10_000,
        "surface_foret_ha": feux["Surface_foret"] / 10_000,
        "cause": feux["Nature"].fillna("non renseignée"),
    }).sort_values(["date", "departement"]).reset_index(drop=True)

    rapport["feux"] = {
        "etapes": etapes,
        "par_annee": propre.groupby("annee").size().to_dict(),
        "remplissage_pct": {
            "Date_de_premiere_alerte": remplissage(feux["Date_de_premiere_alerte"]),
            "Code_INSEE": remplissage(feux["Code_INSEE"]),
            "Surface_parcourue": remplissage(feux["Surface_parcourue"]),
            "Nature (cause)": remplissage(feux["Nature"]),
            "SurfaceFeuArriveeSecour": remplissage(feux["SurfaceFeuArriveeSecour"]),
        },
        "surfaces_negatives": int((propre["surface_ha"] < 0).sum()),
    }
    return propre


def nettoyer_niveaux(rapport):
    morceaux, etapes = [], []
    for annee in config.ANNEES_MDF:
        texte = gzip.decompress((config.DOSSIER_BRUT / f"mdf_{annee}.csv.gz").read_bytes()).decode("utf-8")
        entete = texte.splitlines()[0]
        separateur = ";" if entete.count(";") > entete.count(",") else ","   # « , » en 2024-2025, « ; » en 2026
        table = pd.read_csv(io.StringIO(texte), sep=separateur, dtype=str)
        table["fichier"] = annee
        morceaux.append(table)
        etapes.append((f"lignes du fichier {annee} (France entière, séparateur « {separateur} »)", len(table)))
    niveaux = pd.concat(morceaux, ignore_index=True)

    niveaux["departement"] = niveaux["num_dep"].str.strip().str.zfill(2)   # « 1 » devient « 01 »
    niveaux = niveaux[niveaux["departement"].isin(config.DEPARTEMENTS)].copy()
    etapes.append(("dans les 13 départements d'Occitanie", len(niveaux)))

    niveaux["emission"] = pd.to_datetime(niveaux["date"].str[:10])
    for colonne in ("niveau_j1", "niveau_j2"):
        niveaux[colonne] = pd.to_numeric(niveaux[colonne], errors="coerce")
    avant = len(niveaux)
    niveaux = niveaux[niveaux["niveau_j1"].between(1, 4)]
    etapes.append((f"niveau J+1 absent ou hors de 1 à 4 retirés ({avant - len(niveaux)})", len(niveaux)))

    avant = len(niveaux)
    niveaux = niveaux.sort_values("date").drop_duplicates(subset=["departement", "emission"], keep="last")
    etapes.append((f"bulletins en double le même jour retirés, le dernier est gardé ({avant - len(niveaux)})",
                   len(niveaux)))

    # Règle D-013 : le niveau d'un jour D est le niveau J+1 publié la veille (D-1).
    jours = pd.DataFrame({
        "departement": niveaux["departement"],
        "jour": niveaux["emission"] + pd.Timedelta(days=1),
        "niveau": niveaux["niveau_j1"].astype(int),
    })
    # Pour juger la prévision à deux jours : niveau annoncé en J+2, deux jours avant, pour le même jour D.
    j2 = pd.DataFrame({
        "departement": niveaux["departement"],
        "jour": niveaux["emission"] + pd.Timedelta(days=2),
        "niveau_j2_avant": niveaux["niveau_j2"],
    })
    jours = jours.merge(j2, on=["departement", "jour"], how="left")
    jours["annee"] = jours["jour"].dt.year
    jours["mois"] = jours["jour"].dt.month
    jours["nom_departement"] = jours["departement"].map(config.DEPARTEMENTS)
    jours["groupe"] = jours["departement"].map(config.groupe)

    rapport["meteo"] = {
        "etapes": etapes,
        "couverture": {int(a): {"premier_jour": g["jour"].min().strftime("%Y-%m-%d"),
                                "dernier_jour": g["jour"].max().strftime("%Y-%m-%d"),
                                "jours_par_departement": int(g.groupby("departement").size().max())}
                       for a, g in jours.groupby("annee")},
        "remplissage_pct": {"niveau_j1": remplissage(niveaux["niveau_j1"]),
                            "niveau_j2": remplissage(niveaux["niveau_j2"])},
    }
    return jours.sort_values(["departement", "jour"]).reset_index(drop=True)

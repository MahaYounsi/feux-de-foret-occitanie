"""Les deux KPI de l'objectif O2 (question G4, décision D2), calculés sur la couche propre du pipeline.

Jeu d'indicateurs v1 (D-019) :
  - KPI principal  : part des départs de feu partis un jour de niveau J+1 inférieur au seuil N ;
  - KPI secondaire : nombre de jours de renfort (niveau J+1 ≥ N), comparé au budget.

Règles communes (D-013) : le niveau d'un jour D est le niveau J+1 publié la veille ; la date d'un feu est le jour
local de la première alerte ; un département × un jour ; seuil d'essai N = 3.

Aucune dépendance à Streamlit : ces fonctions se testent seules (tests/test_kpi.py).
"""

import json
import pathlib

import pandas as pd

from pipeline import config

RACINE = pathlib.Path(__file__).resolve().parents[1]
PROPRE = RACINE / "data" / "clean"

SAISONS_FEUX = tuple(sorted(set(config.COUCHES_BDIFF) & set(config.ANNEES_MDF)))   # feux (BDIFF) et niveaux se croisent (D-015) : 2024-2025
PERIODE = f"{SAISONS_FEUX[0]}-{SAISONS_FEUX[-1]}"
SEUILS = (2, 3, 4)            # seuils de renfort testés
SEUIL_REFERENCE = 3           # seuil d'essai, auquel on compare (D-013)
SEUIL_PLANCHER = 10           # [à valider en groupe] : sous ce nombre de feux, la valeur du 31 ne se lit pas seule

HG = "Haute-Garonne"
GROUPE = "Groupe de comparaison (09, 12, 32, 46, 81, 82)"
OCCITANIE = "Occitanie (13 départements, contexte)"
TERRITOIRES = {HG: "Haute-Garonne", GROUPE: "Groupe de comparaison", OCCITANIE: None}


def charger():
    """Lit la couche propre : feux, jours-départements, rapport qualité."""
    feux = pd.read_csv(PROPRE / "feux.csv", dtype={"departement": str, "code_insee": str})
    jours = pd.read_csv(PROPRE / "jours.csv", dtype={"departement": str}, parse_dates=["jour"])
    qualite = json.loads((PROPRE / "qualite.json").read_text(encoding="utf-8"))
    return feux, jours, qualite


def filtrer(table, territoire):
    """Garde les lignes du territoire (clé de TERRITOIRES). L'Occitanie garde tout."""
    groupe = TERRITOIRES[territoire]
    return table if groupe is None else table[table["groupe"] == groupe]


def nb_departements(jours, territoire):
    return int(filtrer(jours, territoire)["departement"].nunique())


# ------------------------------------------------------------------ KPI principal
def feux_en_saison(feux, territoire):
    """Feux de 2024-2025 tombés un jour couvert par la Météo des forêts (donc avec un niveau)."""
    sel = feux[feux["annee"].isin(SAISONS_FEUX) & feux["en_saison"]]
    return filtrer(sel, territoire)


def part_feux_sous_seuil(feux, territoire, seuil):
    """Part des feux partis un jour de niveau strictement inférieur au seuil (= un jour sans renfort)."""
    f = feux_en_saison(feux, territoire)
    sous, total = int((f["niveau"] < seuil).sum()), int(len(f))
    return {"sous": sous, "total": total, "part": sous / total if total else None,
            "lisible": total >= SEUIL_PLANCHER}


def ecart_au_seuil_reference(feux, territoire, seuil):
    """Écart en points de la part au seuil N par rapport au seuil 3, sur les mêmes feux (effet mécanique du choix de N)."""
    p, ref = part_feux_sous_seuil(feux, territoire, seuil), part_feux_sous_seuil(feux, territoire, SEUIL_REFERENCE)
    if p["part"] is None or ref["part"] is None:
        return None
    return 100 * (p["part"] - ref["part"])


# ------------------------------------------------------------------ KPI secondaire
def jours_renfort_par_saison(jours, territoire, seuil):
    """Jours-départements de niveau ≥ seuil, par saison (2026 comprise : les niveaux seuls suffisent)."""
    j = filtrer(jours, territoire)
    out = j[j["niveau"] >= seuil].groupby("annee").size().reindex(sorted(jours["annee"].unique()), fill_value=0)
    out.index.name = "saison"
    return out.rename("jours_renfort")


def jours_renfort_par_departement(jours, territoire, seuil):
    """Moyenne par département des jours de renfort, par saison : rend le 31 et le groupe comparables."""
    return (jours_renfort_par_saison(jours, territoire, seuil) / nb_departements(jours, territoire)).rename("jours_par_dep")


def budget_necessaire(jours, seuil):
    """Jours de renfort que le 31 aurait dû financer au seuil donné, sur la saison la plus chargée observée."""
    par_saison = jours_renfort_par_saison(jours, HG, seuil)
    return int(par_saison.max()), int(par_saison.idxmax())


def recommander(jours, budget):
    """Seuil le plus bas dont le coût (saison la plus chargée observée) tient dans le budget ; None si aucun."""
    if not budget:
        return None
    for n in sorted(SEUILS):
        if budget_necessaire(jours, n)[0] <= budget:
            return n
    return None


# ------------------------------------------------------------------ vues pour l'application
def scenarios(feux, jours, territoires=(HG, GROUPE, OCCITANIE)):
    """Pour chaque territoire et chaque seuil : KPI principal, écart au seuil 3 et jours de renfort."""
    lignes = []
    for t in territoires:
        for n in SEUILS:
            p = part_feux_sous_seuil(feux, t, n)
            lignes.append({"territoire": t, "seuil": n, "feux_sous_seuil": p["sous"], "feux": p["total"],
                           "part_sous_seuil": p["part"], "lisible": p["lisible"],
                           "ecart_seuil_3_points": ecart_au_seuil_reference(feux, t, n),
                           "jours_renfort_2024_2025": int(jours_renfort_par_saison(jours, t, n).loc[list(SAISONS_FEUX)].sum())})
    return pd.DataFrame(lignes)


def feux_par_niveau(feux, jours, territoire):
    """Feux pour 100 jours-départements selon le niveau du jour (saisons à feux publiés)."""
    j = filtrer(jours, territoire)
    j = j[j["bdiff_publiee"]]
    f = feux_en_saison(feux, territoire)
    t = pd.DataFrame({"jours": j.groupby("niveau").size(), "feux": f.groupby("niveau").size()})
    t = t.reindex([1, 2, 3, 4]).fillna(0).astype(int)
    t["feux_pour_100_jours"] = (100 * t["feux"] / t["jours"]).where(t["jours"] > 0)
    return t.rename_axis("niveau").reset_index()


# ------------------------------------------------------------------ contexte (sans rôle de KPI)
def feux_hors_saison(feux):
    f = feux[feux["annee"].isin(SAISONS_FEUX)].copy()
    f["periode"] = f["en_saison"].map({True: "Période de l'indice", False: "Hors période de l'indice"})
    return f.groupby(["mois", "periode"]).size().rename("feux").reset_index()


def part_hors_saison(feux):
    f = feux[feux["annee"].isin(SAISONS_FEUX)]
    return int((~f["en_saison"]).sum()), int(len(f))



import math

import pandas as pd

from app import kpi

HORIZON = 3                      # années : 2027, 2028, 2029
NIVEAU_PALIER_1 = 2              # le palier 1 couvre les jours de niveau 2 (le renfort complet reste dès le niveau 3)
SOURCE = "sourcé"
HYPOTHESE = "hypothèse"

# Valeur d'un hectare : deux publications, prises comme bornes (valeur du « sauvé », pas un prix de marché).
VALEUR_HA_ONF = 8_550            # ONF, hectare brûlé, travaux compris (Que Choisir, enquête « feux de forêt »)
VALEUR_HA_SDIS = 10_000          # modélisation SDIS 13 / PACA, ≈ 9,5 k€ (dossier de presse des sapeurs-pompiers)
COUT_HORAIRE = 30                # € par heure-agent, chargé : hypothèse, à demander au SDIS

# Ordre = ordre d'affichage. (clé, libellé, unité)
PARAMETRES = [
    ("jours_an", "Jours de veille légère par an (31)", "jours"),
    ("feux_par_jour", "Feux par jour de niveau 2 et par département", "feux"),
    ("surface_ha", "Surface parcourue par feu, jours de niveau 2", "ha"),
    ("valeur_ha", "Valeur d'un hectare évité", "€/ha"),
    ("efficacite", "Part des feux évités ou stoppés tôt par la veille", "%"),
    ("cout_jour", "Coût d'un jour de veille légère", "€/jour"),
    ("cout_initial", "Coût initial (règle, consigne, formation)", "€"),
    ("cout_recurrent", "Coût récurrent hors veille (lecture du niveau, mesure)", "€/an"),
]
STATUTS = {
    "jours_an": SOURCE, "feux_par_jour": SOURCE, "surface_ha": SOURCE, "valeur_ha": SOURCE,
    "efficacite": HYPOTHESE, "cout_jour": HYPOTHESE, "cout_initial": HYPOTHESE, "cout_recurrent": HYPOTHESE,
}
ORIGINES = {
    "jours_an": "couche nettoyée : jours de niveau 2 du 31, moyenne 2024-2026",
    "feux_par_jour": "couche nettoyée : groupe de comparaison, 2024-2025",
    "surface_ha": "couche nettoyée : feux du groupe aux jours de niveau 2",
    "valeur_ha": "ONF 8 550 €/ha ; SDIS 13 environ 10 000 €/ha",
    "efficacite": "aucune source : à mesurer en 2027",
    "cout_jour": "4 agents × 8 h × 30 €/h = 960 € : à demander au SDIS",
    "cout_initial": "40 h × 30 €/h : à demander au SDIS",
    "cout_recurrent": "20 h × 30 €/h : à demander au SDIS",
}


def donnees(feux, jours):
    """Ce que la couche nettoyée apporte au ROI : jours de niveau 2 du 31, taux de feux et surfaces du groupe."""
    j31 = kpi.filtrer(jours, kpi.HG)
    par_saison = j31[j31["niveau"] == NIVEAU_PALIER_1].groupby("annee").size()
    par_saison = par_saison.reindex(sorted(jours["annee"].unique()), fill_value=0)

    jg = kpi.filtrer(jours, kpi.GROUPE)
    jg = jg[jg["annee"].isin(kpi.SAISONS_FEUX) & (jg["niveau"] == NIVEAU_PALIER_1)]
    fg = kpi.feux_en_saison(feux, kpi.GROUPE)
    fg = fg[fg["niveau"] == NIVEAU_PALIER_1]
    surfaces = fg["surface_ha"]
    sans_max = surfaces.drop(surfaces.idxmax()) if len(surfaces) > 1 else surfaces
    return {
        "jours_par_saison": {int(a): int(n) for a, n in par_saison.items()},
        "jours_an": float(par_saison.mean()),
        "feux_niveau_2": int(len(fg)),
        "jours_dep_niveau_2": int(len(jg)),
        "feux_par_jour": len(fg) / len(jg) if len(jg) else 0.0,
        "surface_mediane": float(surfaces.median()),
        "surface_moyenne_sans_max": float(sans_max.mean()),
        "surface_moyenne": float(surfaces.mean()),
        "surface_max": float(surfaces.max()),
    }


def scenarios_parametres(d):
    """Trois jeux de paramètres. Prudent : bénéfices bas, coûts hauts. Optimiste : l'inverse. Les jours de veille et le
    taux de feux restent ceux des données : ils ne sont pas des hypothèses."""
    commun = {"jours_an": d["jours_an"], "feux_par_jour": d["feux_par_jour"]}
    return {
        "Prudent": {**commun, "surface_ha": d["surface_mediane"], "valeur_ha": VALEUR_HA_ONF, "efficacite": 0.05,
                    "cout_jour": 1_200, "cout_initial": 2_400, "cout_recurrent": 1_200},
        "Central": {**commun, "surface_ha": d["surface_moyenne_sans_max"], "valeur_ha": VALEUR_HA_ONF, "efficacite": 0.15,
                    "cout_jour": 4 * 8 * COUT_HORAIRE, "cout_initial": 40 * COUT_HORAIRE, "cout_recurrent": 20 * COUT_HORAIRE},
        "Optimiste": {**commun, "surface_ha": d["surface_moyenne"], "valeur_ha": VALEUR_HA_SDIS, "efficacite": 0.30,
                      "cout_jour": 2 * 8 * COUT_HORAIRE, "cout_initial": 20 * COUT_HORAIRE, "cout_recurrent": 10 * COUT_HORAIRE},
    }


def feux_evites_par_an(p):
    return p["jours_an"] * p["feux_par_jour"] * p["efficacite"]


def benefice_annuel(p):
    """Bénéfice évité monétisé : hectares évités × valeur de l'hectare."""
    return feux_evites_par_an(p) * p["surface_ha"] * p["valeur_ha"]


def cout_annuel(p):
    return p["jours_an"] * p["cout_jour"] + p["cout_recurrent"]


def plafond_benefice_annuel(d, valeur_ha=VALEUR_HA_SDIS):
    """Plafond : la veille évite tous les feux des jours de niveau 2, avec la surface moyenne observée."""
    return d["jours_an"] * d["feux_par_jour"] * d["surface_moyenne"] * valeur_ha


def calculer(p, horizon=HORIZON):
    """Échéancier : année 0 (coût initial) puis une ligne par année. Renvoie aussi coûts, bénéfices, ROI, délai de retour."""
    lignes, cumul = [{"annee": 0, "couts": p["cout_initial"], "benefices": 0.0, "net": -p["cout_initial"],
                      "cumul": -p["cout_initial"]}], -p["cout_initial"]
    for a in range(1, horizon + 1):
        c, b = cout_annuel(p), benefice_annuel(p)
        cumul += b - c
        lignes.append({"annee": a, "couts": c, "benefices": b, "net": b - c, "cumul": cumul})
    couts = sum(x["couts"] for x in lignes)
    benefices = sum(x["benefices"] for x in lignes)
    retour = next((x["annee"] for x in lignes if x["cumul"] >= 0), None)
    return {"echeancier": pd.DataFrame(lignes), "couts": couts, "benefices": benefices,
            "roi": (benefices - couts) / couts if couts else None, "delai_retour": retour,
            "feux_evites_an": feux_evites_par_an(p), "hectares_evites_an": feux_evites_par_an(p) * p["surface_ha"]}


def roi(p, horizon=HORIZON):
    return calculer(p, horizon)["roi"]


def facteur_de_bascule(p, cle, horizon=HORIZON):
    """Facteur à appliquer à un paramètre (les autres inchangés) pour que le ROI soit nul. None s'il n'existe pas."""
    f = lambda k: roi({**p, cle: p[cle] * k}, horizon)
    bas, haut = 1e-3, 1e3
    if f(bas) is None or f(haut) is None or (f(bas) > 0) == (f(haut) > 0):
        return None
    for _ in range(200):
        milieu = math.sqrt(bas * haut)
        if (f(milieu) > 0) == (f(bas) > 0):
            bas = milieu
        else:
            haut = milieu
    return math.sqrt(bas * haut)


def sensibilite(p, horizon=HORIZON, variation=0.5):
    """Un paramètre à la fois : ROI à −50 % et +50 %, et facteur qui annule le ROI. L'hypothèse critique est celle,
    de statut « hypothèse », dont le facteur de bascule est le plus proche de 1."""
    lignes = []
    for cle, libelle, unite in PARAMETRES:
        bas, haut = roi({**p, cle: p[cle] * (1 - variation)}, horizon), roi({**p, cle: p[cle] * (1 + variation)}, horizon)
        lignes.append({"cle": cle, "parametre": libelle, "statut": STATUTS[cle], "central": p[cle],
                       "roi_bas": bas, "roi_haut": haut, "facteur_bascule": facteur_de_bascule(p, cle, horizon)})
    return pd.DataFrame(lignes)


def hypothese_critique(table):
    cand = table[(table["statut"] == HYPOTHESE) & table["facteur_bascule"].notna()].copy()
    if cand.empty:
        return None
    cand["ecart"] = cand["facteur_bascule"].map(lambda k: abs(math.log(k)))
    return cand.sort_values("ecart").iloc[0]


def euros(x):
    return f"{x:,.0f} €".replace(",", " ")


def phrase_de_synthese(p, horizon=HORIZON):
    """La phrase que le comité retiendra : à quelle condition la recommandation vaut son coût."""
    res = calculer(p, horizon)
    k_eff, k_cout = facteur_de_bascule(p, "efficacite", horizon), facteur_de_bascule(p, "cout_jour", horizon)
    if res["roi"] >= 0:
        return (f"À {horizon} ans, la veille légère aux jours de niveau 2 se rentabilise (ROI {100 * res['roi']:.0f} %) "
                f"si elle évite au moins {100 * p['efficacite'] * (k_eff or 1):.0f} % des feux de ces jours "
                f"et si un jour de veille ne coûte pas plus de {euros(p['cout_jour'] * (k_cout or 1))}.")
    return (f"À {horizon} ans, la veille légère aux jours de niveau 2 ne se rentabilise que si elle évite au moins "
            f"{100 * p['efficacite'] * k_eff:.0f} % des feux de ces jours (hypothèse retenue : {100 * p['efficacite']:.0f} %), "
            f"ou si un jour de veille coûte moins de {euros(p['cout_jour'] * k_cout)} (hypothèse retenue : {euros(p['cout_jour'])}), "
            "hors bénéfices non monétaires." if k_eff and k_cout else
            f"À {horizon} ans, la veille légère aux jours de niveau 2 ne se rentabilise dans aucun cas testé.")

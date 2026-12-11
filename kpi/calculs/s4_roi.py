

import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
from app import kpi, roi  # noqa: E402

SORTIE = RACINE / "kpi" / "04_roi_previsionnel.md"


def tableau(entetes, lignes):
    sortie = ["| " + " | ".join(entetes) + " |", "|" + "|".join("---" for _ in entetes) + "|"]
    sortie += ["| " + " | ".join(str(c) for c in ligne) + " |" for ligne in lignes]
    return "\n".join(sortie)


def fmt(cle, v):
    return {"efficacite": f"{100 * v:.0f} %", "feux_par_jour": f"{100 * v:.1f} pour 100 jours".replace(".", ","),
            "surface_ha": f"{v:.1f} ha".replace(".", ","), "jours_an": f"{v:.0f} jours"}.get(cle, roi.euros(v))


def main():
    feux, jours, _ = kpi.charger()
    d = roi.donnees(feux, jours)
    sc = roi.scenarios_parametres(d)
    res = {n: roi.calculer(p) for n, p in sc.items()}
    sens = roi.sensibilite(sc["Central"])
    crit = roi.hypothese_critique(sens)
    c = res["Central"]
    ech = c["echeancier"]

    t = []
    t.append("# Dossier de ROI prévisionnel : veille légère aux jours de niveau 2\n")
    t.append("*Séance 4. Généré par `kpi/calculs/s4_roi.py` à partir de la couche nettoyée (`data/clean/`). "
             "Les recommandations ne sont pas mises en œuvre dans ce projet : le ROI ne démontre rien, il dit ce qui doit être vrai "
             "pour que la recommandation vaille son coût.*\n")
    t.append("## En une phrase\n")
    t.append(f"> {roi.phrase_de_synthese(sc['Central'])}\n")
    t.append("## Recommandation chiffrée\n")
    t.append("Objectif de rang 1 : **O2**, décision D2 (à partir de quel niveau renforcer le dispositif en 2027). "
             "La recommandation est un dispositif en deux paliers : **palier 2**, renfort complet dès le niveau 3 (seuil d'essai D-013) ; "
             "**palier 1**, veille légère (patrouille mobile, guet ciblé) les jours de niveau 2. Ce dossier chiffre le **palier 1**, "
             "ajouté au dispositif de base.\n")
    t.append("- **Horizon :** 3 ans (2027 à 2029), sans actualisation. Année 0 = mise en place.\n"
             "- **Référence (sans la recommandation) :** renfort complet à partir du niveau 3, rien aux jours de niveau 2.\n"
             f"- **Jours concernés :** jours de niveau 2 du 31 : {', '.join(f'{a} : {n}' for a, n in d['jours_par_saison'].items())} "
             f"(moyenne {d['jours_an']:.0f} par an).\n")
    t.append("## Coûts\n")
    t.append(tableau(["Famille", "Coût", "Valeur centrale", "Statut", "Origine"], [
        ["Initial", "Règle, consigne, formation", roi.euros(sc["Central"]["cout_initial"]), roi.STATUTS["cout_initial"], roi.ORIGINES["cout_initial"]],
        ["Récurrent", "Jours de veille légère", f"{roi.euros(sc['Central']['cout_jour'])} par jour × {d['jours_an']:.0f} jours",
         roi.STATUTS["cout_jour"], roi.ORIGINES["cout_jour"]],
        ["Caché", "Lecture quotidienne du niveau, suivi des KPI, coordination", roi.euros(sc["Central"]["cout_recurrent"]) + " par an",
         roi.STATUTS["cout_recurrent"], roi.ORIGINES["cout_recurrent"]],
    ]))
    t.append(f"\nCoût total à 3 ans (central) : **{roi.euros(c['couts'])}** = initial + (récurrent + caché) × 3.\n")
    t.append("## Bénéfices\n")
    t.append(tableau(["Famille", "Bénéfice", "Statut", "Indicateur qui le mesurera"], [
        ["Évité", f"Feux évités ou stoppés avant d'avoir grandi : {c['feux_evites_an']:.2f} par an au central", "hypothèse (efficacité)",
         "KPI principal avec le palier 1 : part des feux sous le seuil, seuil 2"],
        ["Évité (monétisé)", f"Hectares évités × valeur de l'hectare : {c['hectares_evites_an']:.1f} ha par an × {roi.euros(sc['Central']['valeur_ha'])}",
         "sourcé (surfaces, valeur) et hypothèse (efficacité)", "**Manquant** : surface parcourue par feu aux jours de niveau 2, à ajouter au jeu"],
        ["Direct", "Moyens mieux ciblés (patrouilles les jours à risque plutôt que tous les jours)", "non chiffré",
         "KPI secondaire : nombre de jours de renfort"],
        ["Non monétaire", "Vies et biens protégés, grands feux évités", "non chiffré", "Aucun indicateur du jeu"],
    ]))
    t.append(f"\n**Plafond du bénéfice** (calculé sur la couche nettoyée) : si la veille évitait **tous** les feux des jours de niveau 2, "
             f"{roi.euros(roi.plafond_benefice_annuel(d))} par an ({d['jours_an']:.0f} jours × {100 * d['feux_par_jour']:.1f} feux pour 100 jours "
             f"× {d['surface_moyenne']:.1f} ha × {roi.euros(roi.VALEUR_HA_SDIS)}/ha). Le feux niveau 2 du groupe : {d['feux_niveau_2']} feux sur "
             f"{d['jours_dep_niveau_2']} jours-départements (2024-2025). Un feu de {d['surface_max']:.0f} ha pèse à lui seul "
             f"{100 * d['surface_max'] / (d['surface_moyenne'] * d['feux_niveau_2']):.0f} % des hectares : la moyenne est fragile.\n".replace("Le feux", "Les feux"))
    t.append("## Échéancier (scénario central)\n")
    t.append(tableau(["Année", "Coûts", "Bénéfices", "Flux net", "Cumul net"],
                     [[int(r.annee), roi.euros(r.couts), roi.euros(r.benefices), roi.euros(r.net), roi.euros(r.cumul)] for r in ech.itertuples()]))
    retour = f"année {c['delai_retour']}" if c["delai_retour"] is not None else "non atteint dans l'horizon de 3 ans"
    t.append(f"\nDélai de retour : **{retour}**. ROI à 3 ans : **{100 * c['roi']:.0f} %**.\n")
    t.append("## Trois scénarios\n")
    t.append(tableau(["Paramètre", *sc, "Statut"], [[lib, *[fmt(cle, sc[n][cle]) for n in sc], roi.STATUTS[cle]] for cle, lib, _ in roi.PARAMETRES]))
    t.append("\n" + tableau(["Résultat à 3 ans", *res], [
        ["Coûts", *[roi.euros(r["couts"]) for r in res.values()]],
        ["Bénéfices", *[roi.euros(r["benefices"]) for r in res.values()]],
        ["ROI", *[f"{100 * r['roi']:.0f} %" for r in res.values()]],
        ["Délai de retour", *[(f"année {r['delai_retour']}" if r["delai_retour"] is not None else "non atteint") for r in res.values()]],
    ]))
    t.append("\nPrudent : bénéfices bas, coûts hauts. Optimiste : l'inverse. Les jours de veille et le taux de feux sont ceux des données dans les trois cas.\n")
    t.append("## Sensibilité et hypothèse critique\n")
    t.append(tableau(["Paramètre (un seul varie)", "Statut", "ROI à −50 %", "ROI à +50 %", "Facteur qui annule le ROI"], [
        [r.parametre, r.statut, f"{100 * r.roi_bas:.0f} %", f"{100 * r.roi_haut:.0f} %",
         "ne bascule pas" if r.facteur_bascule != r.facteur_bascule else f"× {r.facteur_bascule:.2f}".replace(".", ",")] for r in sens.itertuples()]))
    if crit is not None:
        t.append(f"\n**Hypothèse critique : {crit['parametre'].lower()}** (statut « hypothèse »). Il faudrait la multiplier par "
                 f"{crit['facteur_bascule']:.1f} pour que le ROI soit nul. Le coût d'un jour de veille est le second paramètre à valider : "
                 f"le ROI devient nul s'il tombe à {roi.euros(sc['Central']['cout_jour'] * roi.facteur_de_bascule(sc['Central'], 'cout_jour'))}.\n".replace(".", ",", 0))
    t.append("## Ce qu'il faudrait observer pour confirmer ou invalider\n")
    t.append("- **En 2027, dans le 31 :** feux et hectares aux jours de niveau 2, comparés au groupe de comparaison (variation du 31 moins variation du groupe, `03_attribution.md`).\n"
             "- **Part des feux stoppés tôt** : proportion de feux de niveau 2 qui restent sous 1 hectare, avec et sans veille. C'est la mesure de l'hypothèse critique.\n"
             "- **Coût réel d'un jour de veille légère**, donné par le SDIS 31 (heures-agents × coût horaire).\n"
             "- **Jours de veille réellement déclenchés**, pour les comparer aux jours de niveau 2 simulés.\n")
    t.append("## Limites du dossier\n")
    t.append("- Les coûts (jour de veille, initial, récurrent) sont des **hypothèses** : le SDIS 31 ne nous a rien transmis.\n"
             "- L'efficacité de la veille n'a **aucune source** : c'est un pari, à mesurer en 2027.\n"
             "- Deux saisons de feux seulement, et le groupe de comparaison compte 12 feux aux jours de niveau 2 : le taux de feux est fragile. "
             "Le 31 lui-même n'a que 4 feux en saison.\n"
             "- La valeur de l'hectare (8 550 € ONF, 10 000 € SDIS 13) est une valeur du « sauvé », pas un prix de marché.\n"
             "- Hors ROI : les vies et les biens protégés, et les grands feux évités, qui peuvent dominer le bilan.\n"
             "- Pas d'actualisation, pas d'inflation : horizon court.\n")
    t.append("## Sources\n")
    t.append("- Couche nettoyée du projet : BDIFF (Géorisques) 2024-2025 et Météo des forêts 2024-2026 (`data/clean/`).\n"
             "- Valeur de l'hectare brûlé : 8 550 €, ONF, cité par Que Choisir (enquête « Feux de forêt : les budgets flambent »).\n"
             "- Valeur de l'hectare sauvé : environ 10 000 € (9,5 k€), modélisation du SDIS 13 en région PACA, dossier de presse « Les sapeurs-pompiers et l'urgence climatique » (pompiers.fr).\n")
    texte = "\n".join(t)
    texte = re.sub(r"(\d)\.(\d)", r"\1,\2", texte)         # virgule décimale
    texte = re.sub(r"(?<![\w])-(\d)", "−\\1", texte)         # vrai signe moins
    SORTIE.write_text(texte, encoding="utf-8")
    print("écrit :", SORTIE.relative_to(RACINE))


if __name__ == "__main__":
    main()

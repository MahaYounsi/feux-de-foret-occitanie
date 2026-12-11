# Dossier de ROI prévisionnel : veille légère aux jours de niveau 2

*Séance 4. Généré par `kpi/calculs/s4_roi.py` à partir de la couche nettoyée (`data/clean/`). Les recommandations ne sont pas mises en œuvre dans ce projet : le ROI ne démontre rien, il dit ce qui doit être vrai pour que la recommandation vaille son coût.*

## En une phrase

> À 3 ans, la veille légère aux jours de niveau 2 ne se rentabilise que si elle évite au moins 81 % des feux de ces jours (hypothèse retenue : 15 %), ou si un jour de veille coûte moins de 158 € (hypothèse retenue : 960 €), hors bénéfices non monétaires.

## Recommandation chiffrée

Objectif de rang 1 : **O2**, décision D2 (à partir de quel niveau renforcer le dispositif en 2027). La recommandation est un dispositif en deux paliers : **palier 2**, renfort complet dès le niveau 3 (seuil d'essai D-013) ; **palier 1**, veille légère (patrouille mobile, guet ciblé) les jours de niveau 2. Ce dossier chiffre le **palier 1**, ajouté au dispositif de base.

- **Horizon :** 3 ans (2027 à 2029), sans actualisation. Année 0 = mise en place.
- **Référence (sans la recommandation) :** renfort complet à partir du niveau 3, rien aux jours de niveau 2.
- **Jours concernés :** jours de niveau 2 du 31 : 2024 : 15, 2025 : 41, 2026 : 70 (moyenne 42 par an).

## Coûts

| Famille | Coût | Valeur centrale | Statut | Origine |
|---|---|---|---|---|
| Initial | Règle, consigne, formation | 1 200 € | hypothèse | 40 h × 30 €/h : à demander au SDIS |
| Récurrent | Jours de veille légère | 960 € par jour × 42 jours | hypothèse | 4 agents × 8 h × 30 €/h = 960 € : à demander au SDIS |
| Caché | Lecture quotidienne du niveau, suivi des KPI, coordination | 600 € par an | hypothèse | 20 h × 30 €/h : à demander au SDIS |

Coût total à 3 ans (central) : **123 960 €** = initial + (récurrent + caché) × 3.

## Bénéfices

| Famille | Bénéfice | Statut | Indicateur qui le mesurera |
|---|---|---|---|
| Évité | Feux évités ou stoppés avant d'avoir grandi : 0,35 par an au central | hypothèse (efficacité) | KPI principal avec le palier 1 : part des feux sous le seuil, seuil 2 |
| Évité (monétisé) | Hectares évités × valeur de l'hectare : 0,9 ha par an × 8 550 € | sourcé (surfaces, valeur) et hypothèse (efficacité) | **Manquant** : surface parcourue par feu aux jours de niveau 2, à ajouter au jeu |
| Direct | Moyens mieux ciblés (patrouilles les jours à risque plutôt que tous les jours) | non chiffré | KPI secondaire : nombre de jours de renfort |
| Non monétaire | Vies et biens protégés, grands feux évités | non chiffré | Aucun indicateur du jeu |

**Plafond du bénéfice** (calculé sur la couche nettoyée) : si la veille évitait **tous** les feux des jours de niveau 2, 168 183 € par an (42 jours × 5,5 feux pour 100 jours × 7,3 ha × 10 000 €/ha). Les feux niveau 2 du groupe : 12 feux sur 218 jours-départements (2024-2025). Un feu de 59 ha pèse à lui seul 68 % des hectares : la moyenne est fragile.

## Échéancier (scénario central)

| Année | Coûts | Bénéfices | Flux net | Cumul net |
|---|---|---|---|---|
| 0 | 1 200 € | 0 € | −1 200 € | −1 200 € |
| 1 | 40 920 € | 7 638 € | −33 282 € | −34 482 € |
| 2 | 40 920 € | 7 638 € | −33 282 € | −67 765 € |
| 3 | 40 920 € | 7 638 € | −33 282 € | −101 047 € |

Délai de retour : **non atteint dans l'horizon de 3 ans**. ROI à 3 ans : **−82 %**.

## Trois scénarios

| Paramètre | Prudent | Central | Optimiste | Statut |
|---|---|---|---|---|
| Jours de veille légère par an (31) | 42 jours | 42 jours | 42 jours | sourcé |
| Feux par jour de niveau 2 et par département | 5,5 pour 100 jours | 5,5 pour 100 jours | 5,5 pour 100 jours | sourcé |
| Surface parcourue par feu, jours de niveau 2 | 2,0 ha | 2,6 ha | 7,3 ha | sourcé |
| Valeur d'un hectare évité | 8 550 € | 8 550 € | 10 000 € | sourcé |
| Part des feux évités ou stoppés tôt par la veille | 5 % | 15 % | 30 % | hypothèse |
| Coût d'un jour de veille légère | 1 200 € | 960 € | 480 € | hypothèse |
| Coût initial (règle, consigne, formation) | 2 400 € | 1 200 € | 600 € | hypothèse |
| Coût récurrent hors veille (lecture du niveau, mesure) | 1 200 € | 600 € | 300 € | hypothèse |

| Résultat à 3 ans | Prudent | Central | Optimiste |
|---|---|---|---|
| Coûts | 157 200 € | 123 960 € | 61 980 € |
| Bénéfices | 5 930 € | 22 913 € | 151 365 € |
| ROI | −96 % | −82 % | 144 % |
| Délai de retour | non atteint | non atteint | année 1 |

Prudent : bénéfices bas, coûts hauts. Optimiste : l'inverse. Les jours de veille et le taux de feux sont ceux des données dans les trois cas.

## Sensibilité et hypothèse critique

| Paramètre (un seul varie) | Statut | ROI à −50 % | ROI à +50 % | Facteur qui annule le ROI |
|---|---|---|---|---|
| Jours de veille légère par an (31) | sourcé | −82 % | −81 % | ne bascule pas |
| Feux par jour de niveau 2 et par département | sourcé | −91 % | −72 % | × 5,41 |
| Surface parcourue par feu, jours de niveau 2 | sourcé | −91 % | −72 % | × 5,41 |
| Valeur d'un hectare évité | sourcé | −91 % | −72 % | × 5,41 |
| Part des feux évités ou stoppés tôt par la veille | hypothèse | −91 % | −72 % | × 5,41 |
| Coût d'un jour de veille légère | hypothèse | −64 % | −88 % | × 0,16 |
| Coût initial (règle, consigne, formation) | hypothèse | −81 % | −82 % | ne bascule pas |
| Coût récurrent hors veille (lecture du niveau, mesure) | hypothèse | −81 % | −82 % | ne bascule pas |

**Hypothèse critique : part des feux évités ou stoppés tôt par la veille** (statut « hypothèse »). Il faudrait la multiplier par 5,4 pour que le ROI soit nul. Le coût d'un jour de veille est le second paramètre à valider : le ROI devient nul s'il tombe à 158 €.

## Ce qu'il faudrait observer pour confirmer ou invalider

- **En 2027, dans le 31 :** feux et hectares aux jours de niveau 2, comparés au groupe de comparaison (variation du 31 moins variation du groupe, `03_attribution.md`).
- **Part des feux stoppés tôt** : proportion de feux de niveau 2 qui restent sous 1 hectare, avec et sans veille. C'est la mesure de l'hypothèse critique.
- **Coût réel d'un jour de veille légère**, donné par le SDIS 31 (heures-agents × coût horaire).
- **Jours de veille réellement déclenchés**, pour les comparer aux jours de niveau 2 simulés.

## Limites du dossier

- Les coûts (jour de veille, initial, récurrent) sont des **hypothèses** : le SDIS 31 ne nous a rien transmis.
- L'efficacité de la veille n'a **aucune source** : c'est un pari, à mesurer en 2027.
- Deux saisons de feux seulement, et le groupe de comparaison compte 12 feux aux jours de niveau 2 : le taux de feux est fragile. Le 31 lui-même n'a que 4 feux en saison.
- La valeur de l'hectare (8 550 € ONF, 10 000 € SDIS 13) est une valeur du « sauvé », pas un prix de marché.
- Hors ROI : les vies et les biens protégés, et les grands feux évités, qui peuvent dominer le bilan.
- Pas d'actualisation, pas d'inflation : horizon court.

## Sources

- Couche nettoyée du projet : BDIFF (Géorisques) 2024-2025 et Météo des forêts 2024-2026 (`data/clean/`).
- Valeur de l'hectare brûlé : 8 550 €, ONF, cité par Que Choisir (enquête « Feux de forêt : les budgets flambent »).
- Valeur de l'hectare sauvé : environ 10 000 € (9,5 k€), modélisation du SDIS 13 en région PACA, dossier de presse « Les sapeurs-pompiers et l'urgence climatique » (pompiers.fr).
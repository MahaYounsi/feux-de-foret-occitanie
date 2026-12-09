# Plan d'attribution

Projet feux-de-foret-occitanie · Commande : direction du SDIS 31, saison feux 2027 ([commande](../docs/commande.md))

Rédaction : Maha Younsi, à partir des fiches du groupe ([02_fiches_indicateurs.md](02_fiches_indicateurs.md)) · Statut : version 2 du 9 décembre 2026, recentrée sur l'objectif unique O2 ([D-019](../docs/matrice/journal-des-decisions.md)), à valider en groupe

Nos recommandations ne sont pas appliquées : aucun résultat d'attribution ne peut être donné. Ce document écrit **ce qu'il faudra observer en 2027** pour savoir si une variation des indicateurs vient de la recommandation, et non du contexte ou de la mesure. Les chiffres viennent de [`calculs/resultats_s3.md`](calculs/resultats_s3.md), produit par `calculs/s3_mesures.py`.

## 1. Ce qui est évalué

| Recommandation (à finaliser) | Décision | Indicateurs | Ce qui change sur le terrain |
|---|---|---|---|
| **R-D2 :** un niveau N de la Météo des forêts, fixé avant le 1er juin 2027, qui déclenche le dispositif renforcé dans le 31 | D2 | KPI principal de O2 (part des feux partis un jour sous N) et KPI secondaire (jours de renfort comparés au budget) | Les jours où patrouilles et guet sont renforcés |

D1 (où concentrer les moyens) n'a plus d'objectif chiffré : O1 est écarté faute de maille calculable (D-018, D-019). Il n'y a donc pas de plan d'attribution pour D1.

## 2. Ce qui se vérifie, ce qui se conçoit

| Se vérifie aujourd'hui (données publiées) | Se conçoit (après déploiement) |
|---|---|
| Chaque terme des indicateurs est calculable : champs présents, remplis à 100 % (BDIFF 2022-2025 : 2 273 lignes sur 2 273 ; Météo des forêts : aucune valeur vide) | Le plan de mesure de la saison 2027 |
| La situation de référence de chaque indicateur (fiches, rubrique « Référence ») | Le groupe de comparaison, la période et la règle de lecture ci-dessous |
| Le bruit sur l'historique : estimable en Occitanie, **non estimable pour le 31** (trop peu de feux) | La lecture de l'effet, une fois les données 2027 publiées |
| La comparabilité du groupe de comparaison sur 2022-2026 (section 4) | |

## 3. Trois explications pour une même variation

Si un indicateur du 31 bouge entre la période de référence et 2027, trois explications sont possibles. Le plan doit pouvoir les séparer.

| Explication | Exemple sur nos indicateurs | Comment on la contrôle |
|---|---|---|
| **L'action a marché** (hypothèse testée) | Moins de feux partis sous le seuil (O2) parce que le dispositif est déclenché aux bons jours | Effet attribuable = variation du 31 moins variation du groupe de comparaison (section 6) |
| **Le contexte a changé** | Été 2027 plus humide : moins de jours de niveau 3 ou plus et moins de feux, sans rapport avec le seuil | Comparer le nombre de jours de niveau 3 ou plus du 31 et du groupe en 2027 ; le groupe subit la même météo régionale |
| **La mesure a changé** | La BDIFF 2027 recense mieux les petits feux, ou le SDIS fournit ses interventions à la place de la BDIFF | Même source, même définition et mêmes règles (J+1, date locale de première alerte) avant et après ; contrôle du nombre de lignes et du taux de remplissage par département |

## 4. Groupe de comparaison

**Proposition : les six départements intérieurs d'Occitanie Ariège (09), Aveyron (12), Gers (32), Lot (46), Tarn (81) et Tarn-et-Garonne (82).**

### Pourquoi ces départements

- **Même région**, même publication de la Météo des forêts et même source de feux.
- **Même régime de feux, intérieur et non méditerranéen.** Les jours de niveau 1 ou 2 connaissent un feu dans 1,6 % des cas dans les départements intérieurs, contre 20,5 % dans les départements méditerranéens ; le 31 est à 0,9 % (binôme B, diagnostic). Les feux ne se répètent presque jamais dans les mêmes communes : taux de répétition de 6 %, 2 % et 0 % dans les départements intérieurs, 0 % dans le 31, contre 36 à 39 % dans les départements méditerranéens.
- **Tendances historiques proches**, testées ci-dessous.
- **C'est la référence de lecture du KPI principal** ([D-019](../docs/matrice/journal-des-decisions.md)) : la moyenne de l'Occitanie décrit surtout le littoral (5 départements font 92 % des feux en saison). Au seuil 3, la part des feux partis sans renfort vaut 72 % dans le groupe (28 sur 39, 2024-2025), contre 57 % en Occitanie ; le 31 est à 2 feux sur 4.

### Comparabilité testée sur l'historique

| Territoire | Feux de juin à septembre (BDIFF) 2022 / 2023 / 2024 / 2025 | Jours de niveau 3 ou plus (J+1) 2024 / 2025 / 2026, par département |
|---|---|---|
| Haute-Garonne (31) | 16 / 0 / 0 / 4 | 1 / 10 / 35 |
| Groupe proposé (09, 12, 32, 46, 81, 82) | 103 / 24 / 7 / 32 (total) | 0,2 / 4,5 / 22,2 (moyenne) |
| Départements méditerranéens (11, 30, 34, 48, 66) | 376 / 254 / 247 / 269 (total) | 15 / 28 / 70 (moyenne) |

- **Même profil dans le temps :** le 31 et le groupe connaissent tous deux un été 2022 exceptionnel, une chute forte en 2023 (−100 % et −77 %), un creux en 2024 et une reprise en 2025. Les départements méditerranéens restent stables (−32 %, −3 %, +9 %).
- **Même évolution du danger annoncé :** les jours de niveau 3 ou plus augmentent fortement de 2024 à 2026 dans le 31 comme dans le groupe.
- **Différence à garder en tête :** le 31 a plus de jours de niveau 3 ou plus que la moyenne du groupe (35 contre 22 en 2026). Aucun département d'Occitanie n'a exactement son profil. On compare donc des **variations**, pas des niveaux.

### Départements écartés et pourquoi

| Département | Raison |
|---|---|
| Hautes-Pyrénées (65) | Aucun jour de niveau 3 ou plus en trois saisons et 1 seul feu de juin à septembre en quatre ans : les indicateurs D2 y sont non calculables. Sans feu en saison en 2024-2025, il ne change pas la référence (72 % avec ou sans lui). Le binôme B l'avait inclus dans les départements intérieurs : **à valider avec Hocine**. |
| Lozère (48) | Sans côte, mais régime de feux méditerranéen : un jour de danger faible y connaît un feu dans 15 % des cas, contre 1,6 % dans les départements intérieurs. L'ajouter ferait passer la référence de 72 % à 86 %, avec 40 feux sur 79 (D-019). |
| Aude, Gard, Hérault, Lozère, Pyrénées-Orientales (11, 30, 34, 48, 66) | Régime méditerranéen : dix fois plus de feux, feux fréquents les jours de danger faible et répétés dans les mêmes communes. |
| Départements hors Occitanie | Écartés pour l'instant : la BDIFF nationale est disponible (fiche de Hocine), mais leur comparabilité n'est pas testée. Piste pour la version suivante. |

### Conditions de validité

- **Défini en amont :** le groupe, avec la raison de chaque département, est inscrit au journal des décisions **avant le 1er mars 2027** et n'est plus modifié.
- **Même période, même mesure :** mêmes dates, mêmes règles (J+1, date locale de première alerte, un département × un jour) et même source pour le 31 et le groupe.
- **Pas de contamination :** il faut vérifier auprès des SDIS du groupe s'ils changent eux aussi leur seuil en 2027. Si oui, le département concerné sort du groupe.

## 5. Période

| | Période | Raison |
|---|---|---|
| **Avant (référence)** | KPI principal : saisons 2024-2025 (puis 2026 à la publication de la BDIFF) ; KPI secondaire : saisons 2024 à 2026 | Toutes les saisons disponibles dans les deux sources (D-011) |
| **Après** | Saison 2027, du 1er juin au 30 septembre (saison de l'indice) | Mêmes mois que la référence, à cause de la saisonnalité |
| **Date de lecture** | À la publication de la BDIFF 2027 (la BDIFF 2025 a été mise à jour le 13 décembre 2025) ; avant, seulement avec les interventions du SDIS 31 | Publication annuelle |

## 6. Règle de lecture

**Effet attribuable = (après − avant) dans le 31 − (après − avant) dans le groupe de comparaison.**

L'effet n'est lu que si les trois conditions suivantes sont réunies :

1. **Volume suffisant :** au moins [10, à valider] départs de feu et [10, à valider] jours de renfort dans le 31 sur la saison 2027 (seuil plancher du jeu d'indicateurs). Sinon : « non concluant », sans conclure dans un sens ou dans l'autre.
2. **Au-delà du bruit :** l'effet dépasse la plus forte variation habituelle de l'écart entre le 31 et le groupe sur l'historique. Cet écart n'est pas estimable aujourd'hui pour le 31 ; il faudra l'estimer sur les interventions du SDIS 31 ou sur la BDIFF 2026.
3. **Contexte et mesure contrôlés :** la météo 2027 du 31 et du groupe évolue dans le même sens (jours de niveau 3 ou plus), et la source n'a pas changé (même nombre de champs remplis, même définition).

### Par indicateur

| Indicateur | Ce qui se lit sans groupe de comparaison | Ce qui demande le groupe |
|---|---|---|
| **KPI principal** (part des feux partis un jour sous le seuil) | **L'effet mécanique du nouveau seuil.** On recalcule l'indicateur de 2027 avec l'ancien seuil (seuil actuel, à demander ; à défaut N = 3) sur les mêmes jours et les mêmes feux. La différence est entièrement due au choix de N, puisque le seuil ne change ni la météo ni les feux. | **L'effet du dispositif sur les feux eux-mêmes** (feux évités ou plus petits les jours de renfort) : variation du 31 moins variation du groupe, sur la même saison. |
| **KPI secondaire** (jours de renfort comparés au budget) | Le nombre de jours de 2027 avec le seuil retenu et avec l'ancien seuil : la différence est le coût du changement de règle. | Si les jours de niveau 3 ou plus augmentent aussi dans le groupe, la hausse vient de la météo de l'année et non de la règle. |

## 7. Ce que l'attribution ne pourra pas dire

- **Avec la BDIFF seule, le 31 restera sous le seuil plancher** certaines années (0 à 4 feux de mars à septembre depuis 2023) : l'effet ne sera lisible qu'avec les interventions du SDIS 31.
- **Un jour de renfort sans feu peut être un feu évité.** La comparaison avec le groupe réduit ce risque sans le supprimer.
- **Les départements du groupe ne recensent peut-être pas leurs feux comme le 31.** À contrôler en comparant BDIFF et EFFIS par département (décision en attente du journal).
- **Une seule saison après** ne permet pas de séparer un effet durable d'une saison particulière : la lecture sera à refaire en 2028.

## 8. Ce qu'il faudrait observer pour confirmer le retour sur investissement (repris en S4)

- **Coût :** le nombre de jours de renfort en 2027 (KPI secondaire), multiplié par le coût d'une journée de renfort (à demander).
- **Bénéfice :** des feux évités ou des surfaces plus petites dans le 31, **au-delà** de ce que montre le groupe sur la même saison.
- **Condition :** un effet lu selon la règle de la section 6. Sans elle, une baisse des feux en 2027 ne peut pas être portée au crédit du seuil.

## 9. Décisions à inscrire au journal

| Sujet | Proposition |
|---|---|
| Historique retenu | BDIFF × Météo des forêts 2024-2025, puis 2026 à sa publication (KPI principal) ; Météo des forêts 2024-2026 (KPI secondaire) |
| Groupe de comparaison | 09, 12, 32, 46, 81, 82, référence de lecture du KPI principal ; 65, Lozère et départements méditerranéens écartés (section 4, D-019) |
| Période | Avant : 2024-2025 (KPI principal), 2024-2026 (KPI secondaire) ; après : saison 2027 aux mêmes mois |
| Règle de lecture | Effet = variation du 31 − variation du groupe, lu seulement au-dessus du seuil plancher et du bruit |

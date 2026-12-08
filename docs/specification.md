# Spécification — feux-de-foret-occitanie

Dernière mise à jour : 2026-12-08 · Rédaction : Maha Younsi · Statut : version 0, à valider en groupe

Ce document résume ce que le projet mesure et renvoie aux documents de détail. **Les fiches complètes ne sont pas recopiées ici** : chaque indicateur garde une ligne qui renvoie à sa fiche.

## 1. Commande

Direction du SDIS 31 (Haute-Garonne), saison feux 2027, réponse attendue le 11 décembre 2026 ([commande](commande.md)). Deux décisions :

- **D1 :** où concentrer les moyens humains et financiers contre les départs de feu ;
- **D2 :** à partir de quel niveau de la Météo des forêts déclencher le dispositif renforcé.

## 2. Sources

Inventaire et fiches : [sources/inventaire.md](sources/inventaire.md). Sources utilisées par les indicateurs :

| Source | Période utilisée | Grain | Fiche |
|---|---|---|---|
| BDIFF (couches Géorisques) | 2022 à 2025, Occitanie (2 273 incendies) ; 2024-2025 France entière pour O3 | un incendie | [fiche-bdiff.md](sources/fiche-bdiff.md) |
| Archives de la Météo des forêts | saisons 2024 à 2026 | un département × un jour | [fiche-archives-meteo-des-forets.md](sources/fiche-archives-meteo-des-forets.md) |

## 3. Règles communes

Fixées avant de lire les résultats ([D-013](matrice/journal-des-decisions.md)) : prévision J+1, seuil d'essai N = 3, date d'un feu = jour local de la première alerte, un département × un jour, feux hors saison comptés à part. Historique retenu : [D-015](matrice/journal-des-decisions.md). Seuil plancher : [10, à valider] feux ou jours de renfort par saison ([D-014](matrice/journal-des-decisions.md)).

## 4. Objectifs

Quatre objectifs retenus, détaillés dans la [section 5 du diagnostic](../kpi/01_diagnostic_objectifs.md) :

| # | Décision | Objectif (résumé) | Auteur |
|---|---|---|---|
| O1 | D1 | Augmenter la part des départs de feu partis dans des secteurs prioritaires désignés à l'avance | Maha Younsi |
| O2 | D2 | Réduire la part des départs de feu partis un jour sous le seuil de renfort | Soukaina Goumih |
| O3 | D2 | Rapprocher la part des jours de renfort avec feu du 31 de celle de départements comparables | Hocine Ait Yakoub |
| O4 | D2 | Tenir le nombre de jours déclenchés dans le budget | Samy Bouaouni |

## 5. Indicateurs

Jeu d'indicateurs v0 ([détail](../kpi/02_fiches_indicateurs.md#jeu-dindicateurs-v0-groupe)). Une ligne par indicateur suivi ; la fiche contient la formule, les paramètres, la faisabilité, les garde-fous et le pre-mortem. Valeurs de référence et de bruit : calcul `kpi/calculs/s3_mesures.py` et fiches.

| Indicateur | Rôle | Objectif | Référence | Bruit | Seuil d'alerte | Fiche |
|---|---|---|---|---|---|---|
| Part des départs de feu dans les secteurs prioritaires | KPI principal | O1 | 31 : 0 % (2025, 0 sur 4) ; départements intérieurs : 19 %, 12 %, 0 % (2023-2025) | Occitanie : 3 points ; 31 : non estimable | Occitanie : variation de plus de 5 points ; 31 : non estimable | [Maha](../kpi/02_fiches_indicateurs.md#maha-younsi) |
| Part des départs de feu partis un jour de niveau inférieur à N | KPI principal | O2 | Occitanie, N = 3 : 57 % (315 sur 557, 2024-2025) ; 31 : 2 feux sur 4 (2025) | à compléter (S3) | à compléter (S3) | [Soukaina](../kpi/02_fiches_indicateurs.md#soukaina-goumih) |
| Écart du 31 au groupe de comparaison sur la part des jours de renfort avec feu | KPI principal | O3 | −18 points (31 : 18 %, 2 sur 11 ; départements intérieurs : 36 %), N = 3, 2024-2025 | non estimable (une seule variation) | non estimable ; proposition : lire au-delà de 10 jours de renfort et 10 feux | [Hocine](../kpi/02_fiches_indicateurs.md#hocine-ait-yakoub) |
| Nombre de jours déclenchés par saison, comparé au budget | KPI principal | O4 | 35 jours (31, N = 3, 2026) ; 1 et 10 jours en 2024 et 2025 | à compléter (S3) | [budget] : à demander à la direction | [Samy](../kpi/02_fiches_indicateurs.md#samy-bouaouni) |
| Taux de répétition des communes | KPI secondaire | O1 | 31 : 0 % (2023-2025) ; Occitanie : 30 %, 32 %, 36 % | Occitanie : 4 points ; 31 : non estimable | — | [Maha](../kpi/02_fiches_indicateurs.md#maha-younsi) |
| Part des jours de renfort avec feu, par territoire | KPI secondaire | O3 | 31 : 18 % ; départements intérieurs : 36 % ; Occitanie hors 31 : 56 % | Occitanie hors 31 : 4 à 5 points ; 31 : non estimable | — | [Hocine](../kpi/02_fiches_indicateurs.md#hocine-ait-yakoub) |
| Surface médiane parcourue hors secteurs prioritaires | Garde-fou | O1 | Occitanie : 2 303, 627, 1 447 (2023-2025, unité à confirmer) | très fort (−73 %, +131 %) | Occitanie : au-delà de 2 303 ; 31 : non estimable | [Maha](../kpi/02_fiches_indicateurs.md#maha-younsi) |
| Part des jours de renfort sans départ recensé | Garde-fou | O2 | Occitanie, N = 3 : 46 % (116 sur 254, 2024-2025) | à compléter (S3) | à compléter (S3) | [Soukaina](../kpi/02_fiches_indicateurs.md#soukaina-goumih) |
| Part des jours sans renfort avec au moins un feu | Garde-fou | O3 | 31 : 0,9 % ; départements intérieurs : 1,6 % ; méditerranéens : 20,5 % | à compléter (S3) | à compléter (S3) | [Hocine](../kpi/02_fiches_indicateurs.md#hocine-ait-yakoub) |
| Nombre de départs de feu et de jours de renfort du 31 | Garde-fou (volume) | O1 à O4 | Feux du 31 : 18, 5, 1, 4 (2022-2025) | — | Seuil plancher : [10, à valider] | toutes |
| Nombre de jours de niveau 3 ou plus dans le 31 | Contexte | — | 1, 10, 35 (2024-2026) | — | — | [Samy](../kpi/02_fiches_indicateurs.md#samy-bouaouni) |
| Part des départs de feu hors saison de la Météo des forêts | Contexte | — | Occitanie : 37 % (2024-2025) ; 31 : 1 sur 5 | — | — | [Maha](../kpi/02_fiches_indicateurs.md#maha-younsi) |
| Mois de la saison | Contexte | — | 2025 : 9 des 10 jours de niveau 3 ou plus du 31 en août | — | — | [Samy](../kpi/02_fiches_indicateurs.md#samy-bouaouni) |

Indicateurs écartés et raisons : voir le [jeu d'indicateurs v0](../kpi/02_fiches_indicateurs.md#jeu-dindicateurs-v0-groupe).

## 6. Attribution

Plan d'attribution de la recommandation : [03_attribution.md](../kpi/03_attribution.md). Groupe de comparaison ([D-016](matrice/journal-des-decisions.md)) : 09, 12, 32, 46, 81, 82. Période et règle de lecture : [D-017](matrice/journal-des-decisions.md).

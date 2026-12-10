# Spécification — feux-de-foret-occitanie

Dernière mise à jour : 2026-12-10 · Rédaction : Maha Younsi · Statut : version 1.1 (un seul objectif, D-019 ; pipeline et application livrés), à valider en groupe

Ce document résume ce que le projet mesure et renvoie aux documents de détail. **Les fiches complètes ne sont pas recopiées ici** : chaque indicateur garde une ligne qui renvoie à sa fiche.

## 1. Commande

Direction du SDIS 31 (Haute-Garonne), saison feux 2027, réponse attendue le 11 décembre 2026 ([commande](commande.md)). Deux décisions :

- **D1 :** où concentrer les moyens humains et financiers contre les départs de feu ;
- **D2 :** à partir de quel niveau de la Météo des forêts déclencher le dispositif renforcé.

## 2. Sources

Inventaire et fiches : [sources/inventaire.md](sources/inventaire.md). Sources utilisées par les indicateurs :

| Source | Période utilisée | Grain | Fiche |
|---|---|---|---|
| BDIFF (couches Géorisques) | 2022 à 2025, Occitanie (2 273 incendies) | un incendie | [fiche-bdiff.md](sources/fiche-bdiff.md) |
| Archives de la Météo des forêts | saisons 2024 à 2026 | un département × un jour | [fiche-archives-meteo-des-forets.md](sources/fiche-archives-meteo-des-forets.md) |

## 3. Règles communes

Fixées avant de lire les résultats ([D-013](matrice/journal-des-decisions.md)) : prévision J+1, seuil d'essai N = 3, date d'un feu = jour local de la première alerte, un département × un jour, feux hors saison comptés à part. Historique retenu : [D-015](matrice/journal-des-decisions.md). Référence de lecture : le groupe de comparaison des départements intérieurs, et non l'Occitanie ([D-019](matrice/journal-des-decisions.md)). Seuil plancher : sous [10, à valider] feux dans la saison, la valeur du 31 ne se lit pas seule.

Les valeurs sont calculées sur la couche nettoyée du pipeline (`data/clean/`) et affichées dans l'application Streamlit (`app/`), voir la section 7. Calcul de la séance 3 : `kpi/calculs/s3_mesures.py`.

## 4. Objectif

Un seul objectif est calculé et présenté ([D-019](matrice/journal-des-decisions.md), [section 5 du diagnostic](../kpi/01_diagnostic_objectifs.md#5-objectif-retenu)) :

| # | Décision | Objectif (résumé) | Auteure |
|---|---|---|---|
| O2 | D2 | Réduire la part des départs de feu du 31 partis un jour sous le seuil de renfort, par rapport au seuil 3 sur les mêmes jours et les mêmes feux, sans dépasser le budget de jours de renfort | Soukaina Goumih |

Les trois autres objectifs individuels : O1 (Maha Younsi, D1) est écarté car non calculable à la maille communale ; O4 (Samy Bouaouni) devient le KPI secondaire ; O3 (Hocine Ait Yakoub) fournit le groupe de comparaison du plan d'attribution.

## 5. Indicateurs

Jeu d'indicateurs v1 ([détail](../kpi/02_fiches_indicateurs.md#jeu-dindicateurs-v1-groupe)). Une ligne par indicateur ; la fiche contient la formule, les paramètres, la faisabilité, le détournement et le pre-mortem.

| Indicateur | Rôle | Référence (N = 3) | Bruit | Seuil d'alerte | Fiche |
|---|---|---|---|---|---|
| Part des départs de feu partis un jour de niveau J+1 inférieur à N | KPI principal | Groupe de comparaison : 72 % (28 sur 39, 2024-2025) ; 31 : 2 feux sur 4 (2025), sous le seuil plancher ; Occitanie : 57 % (contexte) | Non estimable : une seule variation (2 saisons communes aux deux sources) | Non estimable pour le suivi annuel ; la comparaison au seuil 3 sur les mêmes jours et les mêmes feux ne dépend pas du bruit | [Soukaina](../kpi/02_fiches_indicateurs.md#soukaina-goumih) |
| Nombre de jours de renfort (niveau J+1 ≥ N), comparé au budget | KPI secondaire | 31 : 1, 10 et 35 jours (2024, 2025, 2026) ; groupe de comparaison : 0,2, 4,5 et 22,2 jours par département | Non estimable : 2 variations de même sens | [budget], à demander à la direction (D-006) | [Samy](../kpi/02_fiches_indicateurs.md#samy-bouaouni) |

Indicateurs de la v0 qui ne sont plus suivis, et pourquoi : voir le [jeu d'indicateurs v1](../kpi/02_fiches_indicateurs.md#jeu-dindicateurs-v1-groupe).

## 6. Attribution

Plan d'attribution de la recommandation : [03_attribution.md](../kpi/03_attribution.md). Groupe de comparaison ([D-016](matrice/journal-des-decisions.md), confirmé par [D-019](matrice/journal-des-decisions.md)) : 09, 12, 32, 46, 81, 82. Période et règle de lecture : [D-017](matrice/journal-des-decisions.md).

## 7. Livrables techniques

Réalisés par Samy Bouaouni (responsable pipeline et modèles). Commandes de lancement : [README](../README.md#lancer-le-projet).

| Livrable | Emplacement | Contenu |
|---|---|---|
| Pipeline | `pipeline/` | Extraction (BDIFF 2022-2025 et Météo des forêts 2024-2026 pour les 13 départements), nettoyage (règles de [D-013](matrice/journal-des-decisions.md)), fusion (niveau J+1 de chaque feu, feux de chaque jour-département), 9 contrôles qualité |
| Couche nettoyée | `data/clean/` | `feux.csv` (2 273 incendies), `jours.csv` (4 823 jours-départements), `qualite.json` (lignes retirées à chaque étape, résultat des contrôles). Les sources brutes (`data/raw/`) ne sont pas versionnées |
| Calcul des KPI | `app/kpi.py` | Les deux KPI de la section 5, sans dépendance à Streamlit |
| Application | `app/app.py` | Une page, cinq onglets : Objectif, Les 2 KPI, Résultats, Recommandation (seuil le plus bas qui tient dans le budget saisi, dispositif en deux paliers), Données (étapes du pipeline, contrôles, limites) |
| Tests | `tests/` | 10 tests : nettoyage, fusion, heure de Paris, calcul des KPI |

Les chiffres de l'application sont identiques à ceux des fiches : 72 % (28 sur 39) pour le groupe de comparaison, 2 feux sur 4 pour le 31, 35 jours de renfort dans le 31 en 2026 au seuil 3.

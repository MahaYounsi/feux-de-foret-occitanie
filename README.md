# feux-de-foret-occitanie

Projet de groupe HETIC MD5 : aider la direction du SDIS 31 (Haute-Garonne) à préparer la saison feux 2027 à partir des données publiques sur les feux de forêt et la Météo des forêts.

## Région

Occitanie (13 départements). Territoire étudié : la Haute-Garonne (31), comparée aux départements intérieurs de la région.

## Commanditaire

Direction du SDIS 31 (Haute-Garonne) : préparation de la saison feux 2027. Réponse attendue le 11 décembre 2026. Voir [docs/commande.md](docs/commande.md).

La commande pose deux décisions : où concentrer les moyens (D1) et à partir de quel niveau de la Météo des forêts déclencher le dispositif renforcé (D2).

## Objectif retenu

Un seul objectif est calculé et présenté ([D-019](docs/matrice/journal-des-decisions.md)) :

> D'ici le 30 septembre 2027, réduire d'au moins [x points] la part des départs de feu du 31 partis un jour de niveau J+1 inférieur au seuil de renfort, par rapport au seuil 3 sur les mêmes jours et les mêmes feux. Condition : le nombre de jours de renfort ne dépasse pas [budget, à demander].

| KPI | Valeur au seuil 3 |
|---|---|
| **Principal :** part des départs de feu partis un jour sous le seuil (sans renfort) | 72 % dans le groupe de comparaison (28 feux sur 39, 2024-2025) ; 2 feux sur 4 dans le 31, trop peu pour être lus seuls |
| **Secondaire :** nombre de jours de renfort, comparé au budget | 31 : 1 jour en 2024, 10 en 2025, 35 en 2026 |

Groupe de comparaison : Ariège (09), Aveyron (12), Gers (32), Lot (46), Tarn (81), Tarn-et-Garonne (82).

## Lancer le projet

Depuis la racine du dépôt, avec Python 3.12 ou plus :

```
python -m venv venv
.\venv\Scripts\Activate.ps1          (Windows PowerShell ; sous macOS ou Linux : source venv/bin/activate)
python -m pip install -r requirements.txt
python -m pipeline                   (télécharge les sources et reconstruit data/clean)
python -m pytest -q                  (10 tests)
python -m streamlit run app/app.py   (ouvre l'application sur http://localhost:8501)
```

La couche nettoyée (`data/clean/`) est versionnée : l'application peut être lancée sans relancer le pipeline. Les sources brutes (`data/raw/`) ne le sont pas.

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| [docs/](docs/) | Commande, analyses individuelles, [matrice et journal des décisions](docs/matrice/), [fiches sources](docs/sources/), [glossaire](docs/glossaire.md), [spécification](docs/specification.md) |
| [kpi/](kpi/) | [Diagnostic et objectif retenu](kpi/01_diagnostic_objectifs.md), objectifs individuels, [fiches indicateurs](kpi/02_fiches_indicateurs.md), [plan d'attribution](kpi/03_attribution.md), calculs de la séance 3 |
| [pipeline/](pipeline/) | Extraction, nettoyage, fusion et contrôles qualité des sources (BDIFF, Météo des forêts) |
| [data/clean/](data/clean/) | `feux.csv`, `jours.csv`, `qualite.json` produits par le pipeline |
| [app/](app/) | Application Streamlit : objectif, KPI, résultats, recommandation, données |
| [tests/](tests/) | Tests du pipeline et du calcul des KPI |

## Sources

| Source | Période | Fiche |
|---|---|---|
| BDIFF (Géorisques) | 2022 à 2025 | [fiche-bdiff.md](docs/sources/fiche-bdiff.md) |
| Archives de la Météo des forêts (Météo-France) | saisons 2024 à 2026 | [fiche-archives-meteo-des-forets.md](docs/sources/fiche-archives-meteo-des-forets.md) |

Inventaire complet : [docs/sources/inventaire.md](docs/sources/inventaire.md).

## Tableau des rôles

| Membre             | Rôle                               |
|--------------------|------------------------------------|
| Maha Younsi        | Cheffe de projet                   |
| Soukaina Goumih    | Responsable sources                |
| Hocine Ait Yakoub  | Responsable qualité                |
| Samy Bouaouni      | Responsable pipeline et modèles    |

## Limites

- Deux saisons seulement croisent les feux et les niveaux (2024-2025) : le bruit des indicateurs n'est pas estimable.
- Le 31 compte 4 feux en saison sur ces deux saisons : la référence est le groupe de comparaison.
- Les jours de renfort sont simulés à partir du niveau publié : les jours réellement renforcés par le SDIS 31 ne sont pas connus.
- La comparaison avec le reste de la France, demandée par la commande, n'est pas faite.
- À demander à la direction : le budget de jours de renfort, le seuil actuel et le délai de déclenchement (J+1 ou J+2).

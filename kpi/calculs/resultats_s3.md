# Résultats des calculs de la séance 3

Généré par `kpi/calculs/s3_mesures.py` le 2026-12-08, à partir des sources publiques (BDIFF 2022-2025 : 2273 incendies ; Météo des forêts 2024-2026 : 4823 jours × département ; 13 départements d'Occitanie). Ne pas modifier à la main : relancer le script.

## 0. Volume : départs de feu par année

| Territoire | 2022 (année) | 2023 (année) | 2024 (année) | 2025 (année) | 2022 (mars-sept.) | 2023 (mars-sept.) | 2024 (mars-sept.) | 2025 (mars-sept.) |
|---|---|---|---|---|---|---|---|---|
| Haute-Garonne (31) | 18 | 5 | 1 | 4 | 17 | 3 | 0 | 4 |
| Départements intérieurs | 145 | 45 | 9 | 47 | 136 | 36 | 8 | 41 |
| Départements méditerranéens | 624 | 551 | 403 | 421 | 473 | 385 | 313 | 320 |
| Occitanie | 787 | 601 | 413 | 472 | 626 | 424 | 321 | 365 |

## 1. O1 : part des départs de feu (mars-sept.) partis dans une commune touchée l'année précédente

**Règle R : commune touchée au moins 1 fois l'année précédente.**

| Territoire | 2023 | 2024 | 2025 | Variations d'une année sur l'autre | Plus forte variation |
|---|---|---|---|---|---|
| Haute-Garonne (31) | 0 % (0/3, 17 communes) | non calculable (0/0, 5 communes) | 0 % (0/4, 1 communes) | non calculable | non calculable |
| Départements intérieurs | 19 % (7/36, 127 communes) | 12 % (1/8, 44 communes) | 0 % (0/41, 9 communes) | -7 pts, -12 pts | 12 pts |
| Départements méditerranéens | 48 % (184/385, 377 communes) | 47 % (147/313, 340 communes) | 49 % (156/320, 274 communes) | -1 pts, +2 pts | 2 pts |
| Occitanie | 45 % (191/424, 521 communes) | 46 % (148/321, 389 communes) | 43 % (156/365, 284 communes) | +1 pts, -3 pts | 3 pts |

**Règle R : commune touchée au moins 2 fois l'année précédente.**

| Territoire | 2023 | 2024 | 2025 | Variations d'une année sur l'autre | Plus forte variation |
|---|---|---|---|---|---|
| Haute-Garonne (31) | 0 % (0/3, 1 communes) | non calculable (0/0, 0 communes) | 0 % (0/4, 0 communes) | non calculable | non calculable |
| Départements intérieurs | 3 % (1/36, 15 communes) | 0 % (0/8, 1 communes) | 0 % (0/41, 0 communes) | -3 pts, +0 pts | 3 pts |
| Départements méditerranéens | 24 % (92/385, 123 communes) | 26 % (80/313, 106 communes) | 21 % (67/320, 77 communes) | +2 pts, -5 pts | 5 pts |
| Occitanie | 22 % (93/424, 139 communes) | 25 % (80/321, 107 communes) | 18 % (67/365, 77 communes) | +3 pts, -7 pts | 7 pts |

## 2. O1, garde-fou : surface médiane parcourue (mars-sept.), hors et dans les communes touchées l'année précédente

Unité : celle du champ `Surface_parcourue` (m², à confirmer dans la documentation BDIFF).

| Territoire | 2023 hors / dans | 2024 hors / dans | 2025 hors / dans |
|---|---|---|---|
| Haute-Garonne (31) | 20000 / — | — / — | 3000 / — |
| Départements intérieurs | 15000 (29 feux) / 10000 (7 feux) | 200 (7 feux) / 100 (1 feux) | 15200 / — |
| Départements méditerranéens | 1932 (201 feux) / 1000 (184 feux) | 638 (166 feux) / 788 (147 feux) | 860 (164 feux) / 1068 (156 feux) |
| Occitanie | 2303 (233 feux) / 1000 (191 feux) | 627 (173 feux) / 752 (148 feux) | 1447 (209 feux) / 1068 (156 feux) |

## 3. O1, KPI secondaire : taux de répétition des communes (toute l'année)

| Territoire | 2022 → 2023 | 2023 → 2024 | 2024 → 2025 |
|---|---|---|---|
| Haute-Garonne (31) | 0 % (0/17) | 0 % (0/5) | 0 % (0/1) |
| Départements intérieurs | 6 % (7/127) | 2 % (1/44) | 0 % (0/9) |
| Départements méditerranéens | 39 % (148/377) | 36 % (123/340) | 37 % (102/274) |
| Occitanie | 30 % (155/521) | 32 % (124/389) | 36 % (102/284) |

## 4. Comparabilité pour le plan d'attribution

### 4.1 Départs de feu de juin à septembre (mois équivalents), BDIFF

| Territoire | 2022 | 2023 | 2024 | 2025 | Variations d'une année sur l'autre |
|---|---|---|---|---|---|
| Haute-Garonne (31) | 16 | 0 | 0 | 4 | -100 %, n.c., n.c. |
| Départements intérieurs | 104 | 24 | 7 | 32 | -77 %, -71 %, +357 % |
| Départements méditerranéens | 376 | 254 | 247 | 269 | -32 %, -3 %, +9 % |
| Occitanie | 496 | 278 | 254 | 305 | -44 %, -9 %, +20 % |

### 4.2 Jours de niveau 3 ou plus (J+1), moyenne par département et par saison, Météo des forêts

| Territoire | 2024 | 2025 | 2026 |
|---|---|---|---|
| Haute-Garonne (31) | 1.0 | 10.0 | 35.0 |
| Départements intérieurs | 0.1 | 3.9 | 19.0 |
| Départements méditerranéens | 15.0 | 28.0 | 70.0 |
| Occitanie | 5.9 | 13.6 | 39.8 |

### 4.3 Part des départs de feu en saison partis un jour de niveau inférieur à 3 (indicateur de O2)

| Territoire | 2024 | 2025 | Variation |
|---|---|---|---|
| Haute-Garonne (31) | non calculable (0/0) | 50 % (2/4) | non calculable |
| Départements intérieurs | 100 % (7/7) | 66 % (21/32) | -34 pts |
| Départements méditerranéens | 64 % (158/245) | 47 % (127/269) | -17 pts |
| Occitanie | 65 % (165/252) | 49 % (150/305) | -16 pts |

### 4.4 Détail par département (choix du groupe de comparaison)

| Département | Feux juin-sept. 2022 / 2023 / 2024 / 2025 | Jours de niveau ≥ 3 (J+1) 2024 / 2025 / 2026 | Jours de niveau ≥ 2 (J+1) 2024 / 2025 / 2026 |
|---|---|---|---|
| 31 | 16 / 0 / 0 / 4 | 1 / 10 / 35 | 16 / 51 / 105 |
| 09 | 7 / 1 / 0 / 2 | 0 / 0 / 16 | 4 / 20 / 74 |
| 12 | 15 / 13 / 2 / 7 | 0 / 6 / 39 | 14 / 39 / 94 |
| 32 | 5 / 1 / 0 / 3 | 0 / 5 / 19 | 3 / 40 / 92 |
| 46 | 38 / 2 / 3 / 12 | 0 / 6 / 15 | 8 / 33 / 67 |
| 65 | 1 / 0 / 0 / 0 | 0 / 0 / 0 | 0 / 8 / 37 |
| 81 | 28 / 4 / 2 / 3 | 0 / 4 / 25 | 3 / 32 / 88 |
| 82 | 10 / 3 / 0 / 5 | 1 / 6 / 19 | 10 / 40 / 74 |
| 11 | 105 / 91 / 98 / 89 | 28 / 44 / 107 | 96 / 105 / 126 |
| 30 | 79 / 35 / 26 / 40 | 5 / 38 / 82 | 78 / 88 / 114 |
| 34 | 92 / 73 / 84 / 92 | 20 / 29 / 78 | 81 / 92 / 122 |
| 48 | 22 / 24 / 9 / 31 | 0 / 0 / 3 | 2 / 26 / 85 |
| 66 | 78 / 31 / 30 / 17 | 22 / 29 / 80 | 88 / 77 / 124 |

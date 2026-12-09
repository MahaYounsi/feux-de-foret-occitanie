# Objectif de Maha Younsi

Projet feux-de-foret-occitanie · Auteur : Maha Younsi · Statut : brouillon, à présenter au groupe

> **Non retenu (D-019, 9 décembre 2026).** Le groupe suit un seul objectif, celui de Soukaina Goumih (O2). O1 est écarté faute de maille exploitable (D-018) et de feux en nombre suffisant dans le 31. Ce fichier est gardé comme historique.

## Question de départ

**G1** (matrice du groupe, issue de ma Q1) : dans quelles communes ou quels secteurs de la Haute-Garonne les départs de feu se concentrent-ils, et se répètent-ils d'une saison à l'autre ?

## Décision que la réponse permet de prendre

**D1 :** sur quels secteurs du 31 placer en priorité les patrouilles, le guet et les moyens financiers au printemps et à l'été 2027, au lieu de les répartir sur tout le département.

Si les départs de feu se répètent dans les mêmes communes, le SDIS peut désigner à l'avance des secteurs prioritaires. S'ils changent de place chaque saison, une liste fixe de secteurs ne sert à rien : il faut des moyens mobiles.

## Trois formulations (exercice 2)

1. **Une action, qui n'est pas un objectif :** cartographier les départs de feu du 31 par commune.
2. **Un objectif, sans être SMART :** concentrer les moyens de surveillance sur les secteurs où les feux se répètent.
3. **Un objectif SMART (un résultat, une échéance, une condition) :** d'ici le 30 septembre 2027, faire passer de [a %] à [b %] la part des départs de feu du 31 survenus entre le 1er mars et le 30 septembre 2027 dans des secteurs prioritaires. Ces secteurs sont désignés avant le 1er mars 2027 et ne dépassent pas [x %] des communes du département. Condition : la surface médiane parcourue par les feux partis hors de ces secteurs n'augmente pas.

### Le même objectif, critère par critère

- **Spécifique :**
  - départs de feu du 31 entre le 1er mars et le 30 septembre 2027 ;
  - secteurs prioritaires désignés avant la saison, à partir des saisons passées.
- **Mesurable :**
  - la part passe de [a %] à [b %] ;
  - commune du feu : `Code_INSEE` de la BDIFF, ou données d'intervention du SDIS 31 ;
  - surface parcourue : `Surface_parcourue` de la BDIFF, renseignée pour les 885 feux d'Occitanie en 2024-2025 ;
  - le champ `SurfaceFeuArriveeSecour` (surface à l'arrivée des secours) aurait mieux mesuré la rapidité d'intervention, mais il est vide pour les 885 feux.
- **Atteignable :** [b %] est fixée avec la direction une fois [a %] connue, pas avant.
- **Réaliste :**
  - le plafond de [x %] des communes empêche de gagner en déclarant tout le département prioritaire ;
  - la condition sur les feux hors secteurs empêche d'abandonner le reste du territoire.
- **Temporel :**
  - le 30 septembre 2027 ;
  - la période du 1er mars au 30 septembre reprend « le printemps et l'été prochains » de la commande.

## Situation de référence

**[a %] pour le 31, mesuré (S3) : 0 %.** Règle : un secteur prioritaire est une commune touchée l'année précédente ; on compte les feux du 1er mars au 30 septembre. Calcul sur la BDIFF 2022-2025 ([résultats](calculs/resultats_s3.md), script `kpi/calculs/s3_mesures.py`).

| Année | Feux du 31 (1er mars - 30 sept.) | dont dans une commune touchée l'année précédente | Part |
|---|---|---|---|
| 2023 | 3 | 0 (17 communes touchées en 2022) | 0 % |
| 2024 | 0 | — | non calculable |
| 2025 | 4 | 0 (1 commune touchée en 2024) | 0 % |

- **Sur 2022-2025, aucune commune du 31 touchée une année ne l'a été l'année suivante** (0 sur 17, 0 sur 5, 0 sur 1). Les 18 feux de 2022 sont répartis dans 17 communes, du nord de Toulouse au Comminges.
- **Le 31 se comporte comme les départements intérieurs d'Occitanie**, où la part est de 19 %, 12 % puis 0 % (2023 à 2025), et le taux de répétition de 6 %, 2 % puis 0 %. L'ancien repère « 43 % en Occitanie » décrit surtout les départements méditerranéens (48 %, 47 %, 49 %) : ce n'est pas la référence du 31.
- **L'écart visé dépasse-t-il le bruit ?** Non mesurable dans le 31 : le bruit n'est pas estimable (0 à 4 feux par saison) et un seul feu fait varier la part de 25 points. En Occitanie, la plus forte variation d'une année sur l'autre est de 3 points : un écart visé inférieur ne serait pas distinguable.

**Ce que ce résultat change.** Avec la commune comme maille, une liste fixe de secteurs ne capterait presque aucun feu du 31. Deux suites possibles, à discuter en groupe et avec la direction :

- **élargir la maille** : secteurs du SDIS 31, massifs ou bassins de risque (à demander, D-002), puis remesurer [a %] ;
- **ou privilégier des moyens mobiles**, déclenchés selon le niveau de la Météo des forêts (objectifs O2 à O4). C'est cette seconde voie que le groupe a retenue (D-019).

[x %] et [b %] restent à fixer avec la direction, une fois la maille choisie. Les **données d'intervention du SDIS 31** permettraient de lire l'indicateur sur un effectif suffisant.

## Test de cohérence

Comment atteindre l'objectif sans faire avancer la stratégie (« lutter au mieux contre les départs de feu ») ?

1. **Déclarer presque tout le département prioritaire.** La part atteint 100 % sans que les moyens soient concentrés. Parade : le plafond de [x %] des communes, inscrit dans l'objectif.
2. **Délaisser le reste du territoire.** Les feux partis hors des secteurs prioritaires sont atteints plus tard et brûlent davantage, mais la part ne le voit pas. Parade : la condition sur la surface médiane parcourue hors secteurs.
3. **Bien viser, sans mieux lutter.** Les feux partent bien dans les secteurs prioritaires, mais la présence des moyens n'y change rien. L'objectif mesure la justesse du ciblage, pas l'efficacité de la lutte. C'est le risque résiduel de la fiche d'indicateur (S2).
4. **Profiter d'une saison calme.** Avec 3 ou 4 feux dans la saison, la part peut passer de 0 % à 100 % par hasard. Il faudra fixer un nombre minimal de feux sous lequel l'objectif n'est pas évalué, ou juger sur un groupe de comparaison (D-004, remplacée sur ce point par D-019 : départements intérieurs).

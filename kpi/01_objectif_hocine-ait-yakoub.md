# Objectif de Hocine Ait Yakoub

Projet feux-de-foret-occitanie · Auteur : Hocine Ait Yakoub · Statut : brouillon, à présenter au groupe

## Question de départ

**G6** (matrice du groupe, issue de ma Q4) : le lien entre le niveau de la Météo des forêts et les départs de feu est-il le même dans le 31, dans les autres départements d'Occitanie et en France ?

## Décision que la réponse permet de prendre

**D2 :** pour fixer le niveau qui déclenche le dispositif renforcé dans le 31, le SDIS peut-il reprendre un seuil calé sur la région, ou doit-il fixer un seuil propre au département ? Et à quels départements se comparer ?

Si l'indice se comporte dans le 31 comme dans un groupe de départements comparables, le SDIS peut s'appuyer sur leurs résultats, plus nombreux, pour choisir son seuil. S'il se comporte autrement, un seuil régional ou national ne convient pas : il faut un seuil propre au 31, choisi sur ses propres données dès qu'elles sont assez nombreuses.

## Trois formulations (exercice 2)

1. **Une action, qui n'est pas un objectif :** comparer, niveau par niveau, la part des jours avec départ de feu dans le 31, dans les autres départements d'Occitanie et en France.
2. **Un objectif, sans être SMART :** déclencher le dispositif renforcé du 31 avec un seuil adapté à la façon dont l'indice se comporte dans le département, et pas seulement à la moyenne régionale.
3. **Un objectif SMART (un résultat, une échéance, une condition) :** d'ici le 30 septembre 2027, faire passer de [a %] à [b %] la part des jours de renfort du 31 (niveau J+1 supérieur ou égal à N) qui connaissent au moins un départ de feu, sans que cette part soit inférieure de plus de [x points] à celle du groupe de départements comparables. N et le groupe de comparaison sont fixés avant le 1er juin 2027. Condition : la part des départs de feu du 31 partis un jour sans renfort n'augmente pas.

### Le même objectif, critère par critère

- **Spécifique :**
  - les jours de la saison 2027 où le niveau J+1 du 31 est supérieur ou égal à N, et les départs de feu de ces jours ;
  - comparés à un groupe de départements désigné avant la saison.
- **Mesurable :**
  - la part passe de [a %] à [b %], et l'écart au groupe reste sous [x points] ;
  - niveau : `niveau_j1` de l'émission de la veille (archives de la Météo des forêts, `date`, `num_dep`) ;
  - feux : `Departement` et `Date_de_premiere_alerte` en heure locale (BDIFF), ou interventions du SDIS 31.
- **Atteignable :** [b %] et [x points] sont fixés avec la direction une fois [a %] mesuré sur un effectif suffisant, pas avant.
- **Réaliste :**
  - la condition sur les feux partis un jour sans renfort empêche de gagner en relevant N jusqu'à ne garder que quelques jours très dangereux ;
  - le groupe fixé à l'avance empêche de choisir après coup les départements qui flattent le 31.
- **Temporel :**
  - le 30 septembre 2027, fin de la saison de l'indice ;
  - la règle et le groupe sont fixés avant le 1er juin 2027, début habituel de la saison de l'indice.

## Situation de référence

**[a %] pour le 31 : non lisible.** Sur les saisons 2024 et 2025, avec N = 3 et les règles de la section 4 du diagnostic :

| Territoire | Jours de niveau ≥ 3 | dont avec au moins un feu | Part | Jours de niveau 1 ou 2 avec feu | Feux en saison partis sous le niveau 3 |
|---|---|---|---|---|---|
| Haute-Garonne (31) | 11 | 2 | 18 % | 2 sur 229 (0,9 %) | 2 sur 4 |
| Départements intérieurs d'Occitanie (09, 12, 32, 46, 65, 81, 82) | 28 | 10 | 36 % | 26 sur 1 652 (1,6 %) | 28 sur 39 |
| Occitanie hors 31 | 243 | 136 | 56 % | 228 sur 2 637 (8,6 %) | 313 sur 553 |
| France métropolitaine hors 31 | 712 | 349 | 49 % | 1 412 sur 22 088 (6,4 %) | 1 966 sur 2 607 |

Sources : BDIFF, couches Géorisques 2024 (`FeatureServer/16`, 1 367 incendies France entière) et 2025 (`FeatureServer/13`, 2 539 incendies) ; archives de la Météo des forêts 2024 et 2025 (96 départements, 240 jours chacun). Calcul du 7 décembre 2026, qui retrouve les chiffres du diagnostic pour l'Occitanie (254 jours, 138 avec feu, 315 feux sur 557).

- Le 18 % du 31 repose sur 2 jours sur 11 : un jour avec feu de plus ou de moins le fait passer de 9 % à 27 %. Ce n'est pas une référence. **[a %] reste à mesurer** avec les interventions du SDIS 31 (D-002) ou la BDIFF 2026.
- **Le choix du groupe change tout :** l'écart du 31 vaut −18 points face aux départements intérieurs, −38 points face à l'Occitanie hors 31 et −31 points face à la France. Le groupe doit être fixé avant de lire le résultat.
- Les départements méditerranéens (11, 30, 34, 48, 66) portent 514 des 557 feux en saison d'Occitanie. La moyenne régionale décrit donc surtout eux, alors que le 31 ressemble davantage aux départements intérieurs. C'est une réserve sur D-004, à discuter en groupe.
- Le seuil actuel et le budget sont **à demander** (D-006). [b %] et [x points] sont à fixer avec la direction.

## Test de cohérence

Comment atteindre l'objectif sans faire avancer la stratégie (« lutter au mieux contre les départs de feu ») ?

1. **Relever N jusqu'à ne garder que quelques jours.** La part des jours de renfort avec feu monte, mais presque tous les feux partent un jour sans renfort. Parade : la condition sur la part des feux partis un jour sans renfort, inscrite dans l'objectif.
2. **Choisir le groupe de comparaison après coup.** Comparer le 31 aux départements où l'indice « marche le moins bien » réduit l'écart sans rien changer dans le 31. Parade : le groupe est écrit dans le dépôt avant le 1er juin 2027, avec la raison de chaque département (ici : hors zone méditerranéenne, même type de saison).
3. **Bien comparer, sans mieux lutter.** L'objectif mesure si le seuil du 31 est aussi juste qu'ailleurs, pas si le renfort réduit les feux. Un jour de renfort sans feu peut être un feu évité. C'est le risque résiduel de la fiche d'indicateur.
4. **Conclure sur une saison calme.** Avec 1 jour de niveau 3 ou plus en 2024 et 10 en 2025 dans le 31, la part change fortement par hasard. Parade : un nombre minimal de jours de renfort et de feux sous lequel la valeur du 31 n'est pas lue ; on lit alors celle du groupe de comparaison.
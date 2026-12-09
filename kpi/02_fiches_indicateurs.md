# Fiches d'indicateurs

Projet feux-de-foret-occitanie · Statut : à remplir

Chaque membre remplit **sa** section uniquement, pour éviter les conflits de fusion. Le jeu d'indicateurs v0 est rédigé en groupe à la fin.

<!-- Gabarit d'une section : recopier ces rubriques dans votre section.

### Fiche : <nom de l'indicateur>

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | |
| 2. Formule : numérateur, dénominateur, unité | |
| 3. Paramètres (ce qui peut changer la valeur) | |
| 4. Périmètre, période, granularité, fréquence | |
| 5. Source et champs | |
| 6. Lignes utilisables (part des lignes où tous les champs de la formule sont renseignés) | |
| 7. Proxy et biais (sens du biais : surestimation ou sous-estimation) | |
| 8. Décision éclairée (ce que la valeur change pour le SDIS) | |
| 9. Propriétaire (qui calcule, qui relit) | |

**Changement de paramètre :** paramètre, nouvelle valeur ; ce qui change dans la fiche (décision comprise) ; ce qui ne change pas.

**RACER (une phrase par critère) :**
- Relevant :
- Accepted :
- Credible :
- Easy :
- Robust :

**Détournement (K4) :** par qui, comment, avec quel effet.
**Garde-fou :** indicateur qui ne mesure pas la même chose.
**Risque résiduel :** ce que le garde-fou ne voit pas.

**Second indicateur (garde-fou) :** formule et source.

**Pre-mortem :**

| Rang | Raison d'échec | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | (pas exigé) |

**Rôle de chaque indicateur :** KPI principal, KPI secondaire, garde-fou, contexte, écarté (avec la raison).
-->

## Maha Younsi

Objectif suivi : [01_objectif_maha-younsi.md](01_objectif_maha-younsi.md) (D1, question G1). Statut : brouillon, à relire par le groupe.

> **Non retenu dans la v1 (D-019).** Cette fiche est gardée comme historique ; le jeu suivi est le [jeu d'indicateurs v1](#jeu-dindicateurs-v1-groupe).

### Fiche : part des départs de feu dans les secteurs prioritaires

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | **Question G1 :** dans quelles communes ou quels secteurs du 31 les départs de feu se concentrent-ils, et se répètent-ils d'une saison à l'autre ? **Objectif :** d'ici le 30 septembre 2027, faire passer de [a %] à [b %] la part des départs de feu du 31 survenus dans des secteurs prioritaires désignés avant le 1er mars 2027 et limités à [x %] des communes, sans hausse de la surface médiane parcourue par les feux hors de ces secteurs. |
| 2. Formule : numérateur, dénominateur, unité | **Numérateur :** nombre de départs de feu du 31, du 1er mars au 30 septembre, dont la commune (`Code_INSEE`) appartient à un secteur prioritaire. **Dénominateur :** nombre de départs de feu du 31 sur la même période. **Unité :** %. |
| 3. Paramètres | **R**, la règle de désignation des secteurs. Règle de base : commune touchée au moins une fois la saison précédente ; variante : au moins deux fois. **x %**, le plafond de communes prioritaires. **La période :** 1er mars au 30 septembre, ou toute l'année. **La maille :** la commune, ou les secteurs du SDIS 31 s'il les fournit. |
| 4. Périmètre, période, granularité, fréquence | **Périmètre :** la Haute-Garonne pour l'objectif ; l'Occitanie pour la valeur indicative et quand le 31 compte trop peu de feux (D-004). **Période :** du 1er mars au 30 septembre 2027, comparée à la saison 2025 (secteurs tirés de 2024). **Granularité :** un départ de feu, rattaché à une commune. **Fréquence :** une valeur par saison avec la BDIFF (publication annuelle) ; un suivi mensuel n'est possible qu'avec les interventions du SDIS 31. |
| 5. Source et champs | BDIFF, couches Géorisques 2022 (FeatureServer/9), 2023 (FeatureServer/17), 2024 (FeatureServer/16) et 2025 (FeatureServer/13), voir la [fiche BDIFF](../docs/sources/fiche-bdiff.md). Champs : `Code_INSEE` (commune), `Departement`, `Date_de_premiere_alerte` (date, en UTC, convertie en heure locale). Garde-fou : `Surface_parcourue`. |
| 6. Lignes utilisables | **100 %** : 2 273 sur 2 273 incendies d'Occitanie en 2022-2025 ont `Code_INSEE`, `Date_de_premiere_alerte` et `Surface_parcourue`. Dans le 31 : 28 sur 28 (18, 5, 1 et 4 par année). Le champ `SurfaceFeuArriveeSecour` est vide sur les 885 lignes de 2024-2025 : il n'est pas utilisable. |
| 7. Proxy et biais | **« Secteur prioritaire » → commune.** Les secteurs du SDIS 31 ne sont pas connus (à demander). Biais : un feu parti dans la commune voisine d'un secteur compte « hors secteur », la part est **sous-estimée**. **« Départ de feu » → incendie recensé dans la BDIFF, daté par la première alerte.** Les petits feux éteints vite peuvent manquer. Si la surveillance renforcée fait détecter et recenser plus de petits feux dans les secteurs prioritaires, la part est **surestimée** (biais de détection). |
| 8. Décision éclairée | **Part élevée** (au moins [b %]) : les feux se répètent aux mêmes endroits. Le SDIS garde ses secteurs et y concentre patrouilles et guet. **Part faible** : les feux changent de place d'une saison à l'autre. Une liste fixe de secteurs ne sert pas : le SDIS passe à des moyens mobiles, déclenchés selon le niveau de la Météo des forêts (D2), ou change de règle de désignation. |
| 9. Propriétaire | **Porte l'indicateur et le présente à la direction :** Maha Younsi. **Calcule :** Maha Younsi (`kpi/calculs/s3_mesures.py`, résultats dans `kpi/calculs/resultats_s3.md`). **Relit le calcul :** Samy Bouaouni (pipeline). **Relit la qualité des données :** Hocine Ait Yakoub. Répartition à valider en groupe. |
| 10. Référence (S3) | **Période équivalente :** les feux du 1er mars au 30 septembre d'une année, comparés à ceux du 1er mars au 30 septembre de l'année précédente (même saison, à cause de la saisonnalité) ; les secteurs sont tirés des feux de toute l'année précédente. **Valeur de départ du 31 ([a %], mesurée) : 0 %** en 2025 (0 feu sur 4 dans une commune touchée en 2024) ; 0 % aussi en 2023 (0 sur 3) ; 2024 non calculable (aucun feu de mars à septembre). Sous le seuil plancher : non lisible seule. **Référence comparable : les départements intérieurs d'Occitanie**, et non l'Occitanie entière : 19 % (2023), 12 % (2024), 0 % (2025). L'Occitanie (45 %, 46 %, 43 %) est dominée par les départements méditerranéens (48 %, 47 %, 49 %), qui portent 9 feux sur 10. |
| 11. Historique retenu et bruit (S3) | **Historique :** BDIFF 2022-2025, les quatre années publiées par Géorisques (2026 n'est pas encore publiée, le portail BDIFF était inaccessible pour les années plus anciennes). L'indicateur demande l'année précédente : 3 valeurs (2023, 2024, 2025), donc 2 variations. **Tendance :** le volume baisse de 2022 à 2024 puis remonte (Occitanie, mars-septembre : 626, 424, 321, 365 feux) ; 2022 est exceptionnelle (dans le 31 : 17 feux contre 0 à 4 les années suivantes). L'indicateur, lui, ne montre pas de tendance en Occitanie. **Bruit :** Occitanie +1 puis −3 points (plus forte variation : 3 points) ; départements méditerranéens 2 points ; départements intérieurs −7 puis −12 points, sur de petits effectifs (8 feux en 2024). **31 : non estimable** (0 à 4 feux par saison, aucun en 2024). |
| 12. Seuil d'alerte (S3) | **Occitanie :** alerte si la part varie de plus de 5 points d'une saison à l'autre (au-delà de la plus forte variation observée, 3 points). Décision : revoir la règle de désignation des secteurs avant la saison suivante. **31 et départements intérieurs : non estimable**, faute de feux : un seul feu fait varier la part du 31 de 25 points. L'écart visé (de [a %] à [b %]) ne peut donc pas être distingué du bruit dans le 31 : il ne se lit qu'avec les interventions du SDIS 31, plus nombreuses que les feux de la BDIFF. |

**Corrections après revérification (S3).**

- **Référence corrigée.** Le repère « 43 % en Occitanie » ne vaut pas pour le 31 : il décrit surtout les départements méditerranéens. La référence comparable est celle des départements intérieurs (groupe de comparaison du [plan d'attribution](03_attribution.md)).
- **Résultat qui change la décision.** Dans le 31, **aucune commune touchée une année ne l'a été l'année suivante** sur 2022-2025 (0 sur 17, 0 sur 5, 0 sur 1). Dans les départements intérieurs, le taux de répétition est de 6 %, 2 % puis 0 %, contre 36 à 39 % dans les départements méditerranéens. Avec la commune comme maille, une liste fixe de secteurs ne capterait presque aucun feu du 31 : la lecture « part faible » de la rubrique 8 s'applique déjà (moyens mobiles, ou maille plus large).
- **Paramètre « maille » à revoir.** La commune est trop fine pour le 31. Il faut tester une maille plus large (secteurs du SDIS 31, massifs ou bassins de risque), à demander à la direction (D-002).
- **Exclusions écrites.** Les feux hors du 1er mars au 30 septembre sortent du numérateur et du dénominateur ; une année sans feu dans la période donne « non calculable » ; aucun feu n'est exclu pour code commune manquant (`Code_INSEE` renseigné sur 2 273 lignes sur 2 273).
- **Calcul commité.** Toutes les valeurs de cette section viennent de [`kpi/calculs/resultats_s3.md`](calculs/resultats_s3.md), produit par `kpi/calculs/s3_mesures.py`.

**Changement de paramètre.** Calcul sur l'Occitanie, feux de 2025, secteurs tirés des feux de 2024 :

| Règle R | Communes prioritaires | Part des feux 2025 (toute l'année) | Part des feux 2025 (1er mars au 30 septembre) |
|---|---|---|---|
| Au moins 1 feu en 2024 | 284 | 43 % (202 sur 472) | 43 % (156 sur 365) |
| Au moins 2 feux en 2024 | 77 | 18 % (85 sur 472) | 18 % (67 sur 365) |

- **Ce qui change** quand on passe de « 1 feu » à « 2 feux » :
  - la liste est presque 4 fois plus courte ;
  - elle ne couvre plus que 18 % des feux ;
  - avec cette règle, la lecture penche vers des moyens mobiles plutôt que vers des secteurs fixes ;
  - la cible [b %] doit être fixée à nouveau.
- **Ce qui ne change pas :**
  - la formule, la source, le dénominateur et le garde-fou ;
  - la période ne change presque rien : 43 % et 18 % dans les deux cas.
- La règle doit donc être fixée **avant** la saison, pas choisie après coup.

**RACER (une phrase par critère) :**
- **Relevant :** il mesure directement si les moyens concentrés sont là où les feux partent, ce qui est la question D1.
- **Accepted :** à confirmer avec la direction, qui doit accepter la commune comme maille ou fournir ses propres secteurs, avec les définitions du glossaire (« départ de feu »).
- **Credible :** oui si la règle R, le plafond et la période sont écrits avant la saison. Mais avec 4 ou 5 feux par saison dans le 31, deux lecteurs peuvent conclure différemment : d'où le seuil plancher.
- **Easy :** le calcul est simple (deux champs, 100 % renseignés), mais la BDIFF n'est publiée qu'une fois par an. La valeur 2027 n'arrive qu'après la saison, sauf avec les données d'intervention du SDIS 31.
- **Robust :** fragile. On peut le gonfler en élargissant les secteurs ou en choisissant la règle après coup, et il varie beaucoup avec peu de feux (voir K4).

**Détournement (K4) :**
- **Par qui :** celui qui désigne les secteurs prioritaires (l'équipe d'analyse ou l'état-major du SDIS).
- **Comment :** il ajoute en cours de saison, ou après, les communes où des feux viennent de partir.
- **Effet :** la part approche 100 % sans que les moyens aient été placés à l'avance.

**Garde-fous :**
- **Règle fixée à l'avance :** la liste des secteurs est versionnée dans le dépôt avant le 1er mars 2027 et n'est plus modifiée.
- **Volume :** le nombre de communes prioritaires et le nombre de feux de la saison sont affichés à côté de la part.
- **Seuil plancher :** sous [10, à valider] départs de feu dans la saison, la part du 31 n'est pas lue ; on lit celle de l'Occitanie.
- Aucun de ces garde-fous ne mesure la localisation des feux, comme le fait l'indicateur.

**Risque résiduel :**
- **Un feu dans un secteur prioritaire n'a pas forcément été mieux combattu.** L'indicateur et ses garde-fous montrent où partent les feux, pas si la présence des moyens a réduit leur nombre ou leur taille.
- **Si la surveillance dissuade les départs dans les secteurs prioritaires, la part baisse alors que la stratégie fonctionne.**

**Second indicateur (garde-fou) : surface médiane parcourue par les départs de feu hors secteurs prioritaires.**
- **Formule :** médiane de `Surface_parcourue` (m², unité à confirmer dans la documentation BDIFF) des départs de feu du 31, du 1er mars au 30 septembre, dont la commune n'est pas prioritaire.
- **Rôle :** contrepoids. Il se dégrade si le reste du territoire est délaissé, et il mesure la gravité, pas la localisation.
- **Médiane plutôt que moyenne :** un seul très grand feu fait passer la moyenne des feux de 2025 partis dans des communes déjà touchées en 2024 à 717 010 m², contre une médiane de 1 175 m².
- **Valeur indicative en Occitanie, en 2025 :**
  - médiane de 1 447 m² pour les 270 feux hors des communes touchées en 2024 ;
  - médiane de 1 175 m² pour les 202 feux dans ces communes.
- **Lignes utilisables :** 885 sur 885 (2 273 sur 2 273 sur 2022-2025).
- **Référence, bruit et seuil d'alerte (S3) :**
  - **référence :** médiane hors des communes touchées l'année précédente, mars à septembre ; Occitanie 2 303 (2023), 627 (2024), 1 447 (2025) ; départements intérieurs 15 000, 200, 15 200 ; 31 : 20 000 (2023, 3 feux), aucun feu en 2024, 3 000 (2025, 4 feux) ;
  - **bruit :** très fort. En Occitanie, la médiane varie de −73 % puis +131 % d'une année à l'autre ; dans les départements intérieurs, elle est multipliée ou divisée par 75. **31 : non estimable** ;
  - **seuil d'alerte :** Occitanie, alerte seulement si la médiane hors secteurs dépasse le maximum observé sur 2023-2025 (2 303) ; 31 : **non estimable**. Ce garde-fou ne se lit qu'avec un volume de feux bien plus grand que celui du 31 dans la BDIFF.

**Pre-mortem.** Dans un an, l'indicateur a échoué : le SDIS a pris une mauvaise décision à cause de lui.

| Rang | Raison d'échec | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Trop peu de feux dans le 31 : la part vaut 0 % ou 100 % par hasard, et le SDIS garde ou abandonne ses secteurs à tort. | élevée (5 feux en 2 ans dans la BDIFF) | élevée | Seuil plancher, volume affiché à côté de la part, lecture à l'échelle de l'Occitanie, et demande des interventions du SDIS 31 |
| 2 | La direction lit une part élevée comme la preuve que concentrer les moyens réduit les feux, alors qu'elle dit seulement où ils partent (corrélation lue comme une cause). | moyenne | élevée | Afficher le contrepoids (surface médiane hors secteurs) et écrire dans chaque rendu ce que l'indicateur ne mesure pas |
| 3 | Les secteurs sont désignés sur une saison qui ne ressemble pas à 2027 (2026 très chargée en danger, feux hors saison, 37 % en Occitanie). | moyenne | moyenne | (pas exigé) |

**Rôle de chaque indicateur :**

| Indicateur | Rôle | Raison |
|---|---|---|
| Part des départs de feu dans les secteurs prioritaires | KPI principal | Répond à D1 : les moyens sont-ils là où partent les feux ? |
| Taux de répétition : part des communes touchées une saison qui le sont à nouveau la saison suivante | KPI secondaire | Explique et prépare le principal : sans répétition, aucune liste de secteurs ne peut marcher. Occitanie : 30 %, 32 %, 36 % (2023 à 2025) ; départements intérieurs : 6 %, 2 %, 0 % ; 31 : 0 % sur les trois années. Bruit Occitanie : 4 points au plus ; 31 : non estimable. |
| Surface médiane parcourue hors secteurs prioritaires | Garde-fou | Contrepoids : se dégrade si le reste du territoire est délaissé. |
| Nombre de départs de feu de la saison | Garde-fou | Volume et seuil plancher : sous [10, à valider] feux, la part n'est pas lue. |
| Nombre de jours de niveau 3 ou plus dans le 31 | Contexte | Explique une saison chargée, sans guider le choix des secteurs. |
| Part des départs de feu hors saison de la Météo des forêts | Contexte | Rappelle que 37 % des feux (Occitanie) partent hors saison. On le note, on ne le pilote pas. |
| Surface parcourue à l'arrivée des secours | Écarté | Champ `SurfaceFeuArriveeSecour` vide sur les 885 lignes : infaisable. |
| Nombre total de feux en Occitanie | Écarté | Si la valeur double, aucune décision du SDIS 31 ne change : c'est une métrique de vanité. |
| Classement des communes du 31 par nombre de feux, sans plafond | Écarté | Avec 5 feux en 2 ans, il stigmatiserait quelques communes sans base solide. |

## Hocine Ait Yakoub

Objectif suivi : [01_objectif_hocine-ait-yakoub.md](01_objectif_hocine-ait-yakoub.md) (D2, question G6). Statut : brouillon, à relire par le groupe.

### Fiche : écart du 31 au groupe de comparaison sur la part des jours de renfort avec feu

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | **Question G6 :** le lien entre le niveau de la Météo des forêts et les départs de feu est-il le même dans le 31, dans les autres départements d'Occitanie et en France ? **Objectif :** d'ici le 30 septembre 2027, faire passer de [a %] à [b %] la part des jours de renfort du 31 qui connaissent au moins un départ de feu, sans être inférieure de plus de [x points] à celle du groupe de comparaison, N et le groupe étant fixés avant le 1er juin 2027, sans hausse de la part des feux partis un jour sans renfort. |
| 2. Formule : numérateur, dénominateur, unité | **Part d'un territoire T :** numérateur = nombre de jours × département de T, dans la saison de l'indice, dont le niveau J+1 est supérieur ou égal à N et qui ont au moins un départ de feu recensé ; dénominateur = nombre de jours × département de T dont le niveau J+1 est supérieur ou égal à N. **Indicateur :** part du 31 moins part du groupe de comparaison. **Unité :** points de pourcentage. Si le dénominateur du 31 vaut 0 : « non calculable ». |
| 3. Paramètres | **N**, le niveau de renfort : 2, 3 ou 4 (valeur d'essai : 3). **Le groupe de comparaison :** départements intérieurs d'Occitanie (09, 12, 32, 46, 65, 81, 82, proposé), Occitanie hors 31, ou France métropolitaine hors 31. **L'horizon :** `niveau_j1` ou `niveau_j2`. **La date d'un feu :** jour local de `Date_de_premiere_alerte`. |
| 4. Périmètre, période, granularité, fréquence | **Périmètre :** le 31 et son groupe de comparaison. **Période :** saisons 2024 et 2025 pour la référence ; saison 2027 pour l'objectif. **Granularité :** un département pour un jour. **Fréquence :** une valeur par saison avec la BDIFF (publication annuelle) ; suivi mensuel possible seulement avec les interventions du SDIS 31 et des départements du groupe. |
| 5. Source et champs | [BDIFF](../docs/sources/fiche-bdiff.md), couches Géorisques **France entière** 2024 (`FeatureServer/16`) et 2025 (`FeatureServer/13`) : `Departement`, `Date_de_premiere_alerte` (UTC, convertie en heure de Paris). [Archives de la Météo des forêts](../docs/sources/fiche-meteo-des-forets.md) 2024 et 2025 : `date` (émission), `num_dep`, `niveau_j1`. Jointure : code département sur 2 caractères (`1` → `01`) et jour prévu = jour d'émission + 1. |
| 6. Lignes utilisables | **BDIFF :** 3 906 incendies sur 3 906 ont `Departement` et `Date_de_premiere_alerte` (100 %). 2 611 tombent un jour de la saison de l'indice en métropole ; les 1 295 autres sont hors saison en métropole (1 251) ou outre-mer (44), où l'indice n'existe pas. **Météo des forêts :** 23 040 jours × département sur 23 040 (96 départements × 240 jours), sans doublon. **Dans le 31 :** 4 feux sur 5 en saison (le feu du 3 février 2024 est hors saison). |
| 7. Proxy et biais | **« Jour de renfort » → jour dont le niveau J+1 est au moins N.** Le renfort réel n'est pas connu (activations à demander) : si le SDIS renforce parfois sous le seuil, la part simulée ne décrit pas son dispositif réel, sens du biais inconnu. **« Jour avec feu » → au moins un incendie recensé dans la BDIFF.** Les petits feux non recensés manquent : la part est **sous-estimée**, et davantage dans les départements qui recensent moins bien. Si cette sous-déclaration diffère entre le 31 et le groupe, l'écart est faussé dans un sens inconnu : à vérifier en comparant BDIFF et EFFIS (décision en attente du journal). |
| 8. Décision éclairée | **Écart faible** (sous [x points]) : l'indice se comporte dans le 31 comme dans le groupe ; le SDIS peut choisir N à partir des résultats du groupe, plus nombreux. **Écart fort et stable d'une saison à l'autre :** un seuil calé sur le groupe ne convient pas ; le SDIS fixe un seuil propre au 31, sur ses données d'intervention. **Sous le seuil plancher :** on ne lit pas l'écart, on lit la part du groupe seule. |
| 9. Propriétaire | **Porte l'indicateur :** Hocine Ait Yakoub. **Calcule :** Samy Bouaouni (pipeline). **Relit :** Soukaina Goumih (sources). Répartition proposée, à valider en groupe. |

**Changement de paramètre.**

*Le groupe de comparaison* (N = 3, saisons 2024 et 2025) :

| Groupe | Part du groupe | Écart du 31 (18 %) |
|---|---|---|
| Départements intérieurs d'Occitanie | 36 % (10 sur 28) | −18 points |
| Occitanie hors 31 | 56 % (136 sur 243) | −38 points |
| France métropolitaine hors 31 | 49 % (349 sur 712) | −31 points |

*Le seuil N* (groupe : départements intérieurs) : avec N = 2, le 31 compte 67 jours de renfort dont 2 avec feu (3 %), le groupe 254 dont 20 (8 %) : l'écart tombe à −5 points.

- **Ce qui change :** la valeur de l'écart, du simple au double selon le groupe, et donc la décision (seuil régional ou propre au 31) ; le nombre de jours de renfort (11 à 67 dans le 31) ; les cibles [b %] et [x points].
- **Ce qui ne change pas :** les sources, la jointure, la date d'un feu, le grain et le fait que la valeur du 31 repose sur 2 jours avec feu.
- Le groupe et N doivent donc être fixés **avant** de lire le résultat.

**Référence, bruit et seuil d'alerte (S3).**

- **Référence :** saisons 2024 et 2025 réunies, mêmes jours de saison pour le 31 et le groupe. Ce sont les seules saisons communes aux deux sources (D-011).
- **Historique retenu et bruit :** d'une saison à l'autre, la part varie de 59 % à 55 % pour l'Occitanie hors 31 (−5 points) et de 49 % à 49 % pour la France hors 31 (+1 point). Pour le 31 et les départements intérieurs, **le bruit n'est pas estimable** : en 2024, le 31 n'a qu'un jour de niveau 3 ou plus et le groupe un seul aussi. Une seule variation (2024 → 2025) ne suffit pas non plus à estimer un bruit : il faudrait plus de saisons (BDIFF plus ancienne et IFM Copernicus en proxy du niveau, D-004).
- **Seuil d'alerte :** **non estimable** pour l'écart du 31, faute d'historique. Proposition à valider : ne lire l'écart que si le 31 compte au moins [10, à valider] jours de renfort et [10, à valider] feux en saison, et alerter si l'écart dépasse [x points] deux saisons de suite.

**RACER (une phrase par critère) :**
- **Relevant :** il répond directement à la question de la direction (« comment nous nous situons ») et dit si le 31 peut reprendre un seuil calculé ailleurs.
- **Accepted :** à confirmer avec la direction, qui doit accepter le groupe de comparaison et la définition d'un jour de renfort (glossaire).
- **Credible :** oui si N et le groupe sont écrits avant la saison ; mais avec 11 jours et 2 jours avec feu dans le 31, deux lecteurs peuvent conclure différemment, d'où le seuil plancher.
- **Easy :** deux sources publiques déjà jointes par le groupe ; la BDIFF France entière demande seulement de ne pas filtrer sur l'Occitanie.
- **Robust :** fragile : on peut changer l'écart en choisissant le groupe après coup, et il varie beaucoup avec peu de jours (voir K4).

**Détournement (K4) :**
- **Par qui :** celui qui présente la comparaison à la direction (l'équipe d'analyse).
- **Comment :** il choisit le groupe après avoir vu les résultats, par exemple l'Occitanie entière pour montrer que le 31 « décroche », ou les départements intérieurs pour montrer qu'il « suit ».
- **Effet :** l'écart passe de −18 à −38 points sans que rien ne change dans le 31, et la décision (seuil propre ou régional) suit le choix du groupe.
- **Autre risque :** un classement des départements stigmatiserait le 31 ou ses voisins sur quelques feux.

**Garde-fous :**
- **Règle fixée à l'avance :** le groupe (avec la raison de chaque département), N, l'horizon et la date d'un feu sont versionnés dans le dépôt et inscrits au journal avant le 1er juin 2027.
- **Contrepoids :** la part des jours **sans** renfort (niveau inférieur à N) qui ont connu un feu, pour le 31 et le groupe. Elle mesure l'autre erreur du seuil : elle se dégrade si on relève N pour améliorer la part des jours de renfort avec feu.
- **Volume :** le nombre de jours de renfort et de feux du 31 affiché à côté de l'écart.
- **Seuil plancher :** sous [10, à valider] jours de renfort ou feux dans le 31, l'écart n'est pas lu.

**Risque résiduel :**
- **Un jour de renfort sans feu n'est pas forcément une erreur :** le dispositif a pu empêcher un départ. L'écart compare la justesse du seuil, pas l'efficacité du renfort.
- **Les départements du groupe ne recensent peut-être pas leurs feux comme le 31.** Aucun garde-fou ne le voit tant que la BDIFF n'est pas comparée à une autre source département par département.

**Second indicateur (garde-fou) : part des jours sans renfort avec au moins un départ de feu.**
- **Formule :** jours × département de niveau J+1 inférieur à N avec au moins un feu, divisés par les jours × département de niveau inférieur à N, pour le 31 et pour le groupe. Sources et champs identiques.
- **Valeur de référence (N = 3, 2024-2025) :** 31 : 2 sur 229 (0,9 %) ; départements intérieurs : 26 sur 1 652 (1,6 %) ; départements méditerranéens (11, 30, 34, 48, 66) : 202 sur 985 (20,5 %) ; Occitanie hors 31 : 228 sur 2 637 (8,6 %).
- **Lecture :** il ne mesure pas la même chose que l'indicateur (les jours sans renfort, pas les jours de renfort). Il montre aussi que l'Occitanie mélange deux comportements : c'est la raison du groupe « départements intérieurs ».

**Pre-mortem.** Dans un an, l'indicateur a échoué : le SDIS a pris une mauvaise décision à cause de lui.

| Rang | Raison d'échec | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Trop peu de jours de renfort et de feux dans le 31 : l'écart vaut presque n'importe quoi, et le SDIS adopte ou rejette le seuil du groupe sur du bruit. | élevée (11 jours, 2 avec feu en 2 saisons) | élevée | Seuil plancher, volume affiché, lecture de la part du groupe seule, demande des interventions du SDIS 31 |
| 2 | Le groupe est choisi ou modifié après coup, et la conclusion suit le groupe plutôt que les données. | moyenne | élevée | Groupe versionné et inscrit au journal avant la saison, avec la raison de chaque département |
| 3 | Les départements ne recensent pas leurs feux de la même façon : l'écart vient de la saisie, pas de l'indice. | moyenne | moyenne | (pas exigé) Comparer BDIFF et EFFIS par département avant de lire l'écart |

**Rôle de chaque indicateur :**

| Indicateur | Rôle | Raison |
|---|---|---|
| Écart du 31 au groupe sur la part des jours de renfort avec feu | KPI principal | Répond à G6 et à D2 : le 31 peut-il reprendre un seuil calé sur d'autres départements ? |
| Part des jours de renfort avec feu, par territoire | KPI secondaire | Prépare le principal : c'est la valeur de chaque territoire avant l'écart. |
| Part des jours sans renfort avec feu | Garde-fou | Contrepoids : se dégrade si N est relevé pour améliorer le principal. |
| Nombre de jours de renfort et de feux du 31 | Garde-fou | Volume et seuil plancher. |
| Part des feux hors saison de l'indice, par territoire | Contexte | 1 feu sur 5 dans le 31 ; on le note, on ne le pilote pas. |
| Classement des 13 départements d'Occitanie | Écarté | Si un rang double, aucune décision du SDIS 31 ne change ; il risque de stigmatiser des territoires sur quelques feux. |

## Samy Bouaouni

Objectif suivi : [01_objectif_samy-bouaouni.md](01_objectif_samy-bouaouni.md) (D2, question G3). Statut : à relire par le groupe.

### Fiche : nombre de jours déclenchés par saison, comparé au budget

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | **Question G3 :** combien de jours par été le niveau de la Météo des forêts dépasse-t-il le seuil de déclenchement en Haute-Garonne, par rapport au nombre de jours que le budget permet de renforcer ? **Objectif :** d'ici le 30 septembre 2027, ramener de [a] à au plus [budget] le nombre de jours de la saison où le niveau du 31 est supérieur ou égal à N, N étant fixé avant la saison, sans que la part des feux partis un jour de niveau inférieur à N dépasse [x %]. |
| 2. Formule : numérateur, dénominateur, unité | **Compte :** nombre de jours de la saison dont le niveau du 31 (`niveau_j1` de l'émission de la veille) est supérieur ou égal à N. **Comparaison :** ce nombre divisé par [budget] jours renforçables (taux d'usage du budget). **Unité :** jours, et % du budget. |
| 3. Paramètres | **N**, le niveau de déclenchement : 2, 3 ou 4 (valeur d'essai : 3). **L'horizon :** `niveau_j1` (lendemain) ou `niveau_j2` (surlendemain). **La période :** la saison de l'indice. **La maille :** le département, imposé par l'indice. **[budget] :** jours renforçables par été, à demander à la direction. |
| 4. Périmètre, période, granularité, fréquence | **Périmètre :** la Haute-Garonne ; l'Occitanie en lecture indicative. **Période :** saisons 2024, 2025 et 2026 pour les valeurs de départ, saison 2027 pour l'objectif. **Granularité :** un département pour un jour. **Fréquence :** un suivi possible chaque jour de saison, car l'archive est une émission quotidienne (le jeu n'est mis à jour qu'irrégulièrement). |
| 5. Source et champs | Archives de la Météo des forêts, voir la [fiche](../docs/sources/fiche-archives-meteo-des-forets.md). Champs : `date`, `num_dep` (= 31, sur 2 caractères), `niveau_j1` (ou `niveau_j2`). Le budget ne vient pas d'une source de données : c'est une information à obtenir du SDIS 31. |
| 6. Lignes utilisables | **100 %.** 35 616 lignes sur 35 616 ont `date`, `num_dep`, `niveau_j1` et `niveau_j2` renseignés. Dans le 31 : 371 jours (120 + 120 + 131), sans trou. |
| 7. Proxy et biais | **« Jour déclenché » → jour dont le niveau prévu la veille est supérieur ou égal à N.** Le niveau est une prévision à J+1, pas un danger observé, et il est départemental : le dispositif réel peut se déclencher sur des critères locaux que l'indice ne voit pas, donc le compte peut **sur- ou sous-estimer** les jours réellement renforcés. Les 3 saisons couvertes diffèrent beaucoup (1, 10, 35 jours à N = 3). |
| 8. Décision éclairée | **Jours déclenchés au-dessus du budget :** le SDIS relève N ou cible certaines zones. **Jours déclenchés sous le budget :** il garde N, ou l'abaisse tant que le compte reste sous le budget. À lire avec le taux de feux partis sous N (indicateur de Soukaina). |
| 9. Propriétaire | **Porte l'indicateur :** Samy Bouaouni. **Calcule :** Samy Bouaouni (pipeline). **Relit :** Hocine Ait Yakoub (qualité). Répartition reprise de la fiche de Maha, à valider en groupe. |
| 10. Référence (S3) | *Période équivalente :* du 3 juin au 30 septembre de chaque année (même saison, à cause de la saisonnalité), avec `niveau_j1` et N = 3. *Valeur de départ du 31 ([a], mesurée) : 35 jours* en 2026, contre 10 en 2025 et 1 en 2024. Le chiffre est le même sur la saison entière de 2026 (28 mai au 5 octobre) et sur la période équivalente. *Référence comparable :* l'Occitanie (13 départements, départements-jours de niveau 3 ou plus) : 77, 177 puis 518 en 2024, 2025 et 2026, soit 6, 14 et 40 jours par département. Le 31 est proche de cette moyenne en 2026 (35 contre 40). Le groupe de comparaison retenu en groupe (`03_attribution.md`) reste à appliquer à ces valeurs. |
| 11. Historique retenu et bruit (S3) | *Historique :* les 3 archives de la Météo des forêts, 2024, 2025 et 2026 ; le jeu ne contient pas de saison antérieure. L'indicateur compte une saison à la fois : 3 valeurs, donc 2 variations. *Tendance :* en hausse chaque année (31 : 1, 10, 35 jours ; Occitanie : 77, 177, 518), mais 3 saisons ne suffisent pas à séparer une tendance de la météo de chaque été. *Bruit : non estimable.* Raison : 2 variations seulement (+9 puis +25 jours), toutes deux énormes et de même sens (×10, puis ×3,5), et un point de départ à 1 jour en 2024 : on ne peut pas dire quelle part de l'écart est du bruit. |
| 12. Seuil d'alerte (S3) | *Seuil :* [budget], le nombre de jours renforçables par été, à demander à la direction du SDIS 31. Alerte si le compte de la saison, suivi jour après jour, dépasse [budget] ; ou, en cours de saison, si le rythme projeté le dépasse. Décision : relever N ou cibler certaines zones. *Pas de seuil en variation :* le bruit n'étant pas estimable, aucun écart d'une saison à l'autre ne peut être déclaré « normal » ou « anormal ». Les saisons passées montrent seulement que l'écart peut valoir 9 à 25 jours : une saison seule ne dit donc pas si N est bien placé. |

*Calcul commité.* Toutes les valeurs de cette section viennent de [kpi/calculs/resultats_s3_samy.md](calculs/resultats_s3_samy.md), produit par `kpi/calculs/s3_samy_jours.py`.

**Lien avec l'indicateur de Soukaina.** Le taux de feux partis un jour sous le seuil N (numérateur : feux un jour de niveau inférieur à N ; dénominateur : tous les feux de la période) est le même que celui que j'avais écrit au départ. Il est porté par Soukaina : il sera fusionné avec le sien en groupe, et je ne le redéfinis pas ici. Mon indicateur est l'autre moitié : le coût du seuil en jours.

**Faisabilité.** Faisable avec l'archive seule, vérifié dans les 3 fichiers. Le budget est la seule donnée qui manque, et elle ne peut venir que du SDIS 31.

**Changement de paramètre.** Calcul sur la Haute-Garonne, avec `niveau_j1` : jours déclenchés, c'est-à-dire de niveau supérieur ou égal à N.

| N | 2024 (sur 120 jours) | 2025 (sur 120 jours) | 2026 (sur 131 jours) |
|---|---|---|---|
| 2 | 16 | 51 | 105 |
| 3 | 1 | 10 | 35 |
| 4 | 0 | 0 | 4 |

- **Ce qui change** quand on passe de N = 3 à N = 2 :
  - les jours déclenchés passent de 10 à 51 en 2025 et de 35 à 105 en 2026 ;
  - le budget est dépassé bien plus souvent ;
  - la cible [budget] ne se lit plus de la même façon, et [a] est à recalculer.
- **Ce qui ne change pas :**
  - la formule, la source, le grain et l'archive utilisée.
- N doit donc être fixé **avant** la saison, pas choisi après coup.
- L'horizon change aussi le compte : en 2026 pour N = 3, 35 jours avec `niveau_j1` contre 23 avec `niveau_j2`. Il est fixé à l'avance.

**RACER (une phrase par critère) :**
- **Relevant :** il mesure directement ce que le budget limite, le nombre de jours de dispositif, ce qui est la question G3 et la décision D2.
- **Accepted :** à confirmer avec la direction, qui doit fournir [budget] et valider N, avec les définitions du glossaire (« dispositif renforcé »).
- **Credible :** oui si N, l'horizon et la période sont écrits avant la saison. Il se recalcule par n'importe qui avec les 3 fichiers.
- **Easy :** facile (3 fichiers à unifier, aucune autre source), et il se suit pendant la saison. Seul [budget] est à demander.
- **Robust :** fragile sur un point : il se tient en relevant N, sans que le dispositif protège mieux (voir K4). Il dépend aussi beaucoup de la saison (1, 10 puis 35 jours).

**Détournement (K4) :**
- **Par qui :** celui qui fixe N et qui est jugé sur le respect du budget (l'équipe d'analyse ou l'état-major du SDIS).
- **Comment :** il relève N à 4 pour que le compte reste sous le budget.
- **Effet :** le budget est tenu avec 0 à 4 jours déclenchés par saison, alors que des feux partent les jours non déclenchés.

**Garde-fous :**
- **Contrepoids :** le taux de feux partis un jour de niveau inférieur à N (indicateur de Soukaina) est affiché à côté du compte. Il se dégrade si N est relevé trop haut.
- **Règle fixée à l'avance :** N, l'horizon et la période sont versionnés dans le dépôt avant le début de la saison et ne sont plus modifiés.
- **Volume :** le nombre de départs de feu de la saison est affiché pour que le contrepoids soit lisible.
- **Seuil plancher :** sous [10, à valider] départs de feu dans la saison, le taux de feux sous N n'est pas lu ; on lit celui de l'Occitanie (règle du groupe, fiche de Maha).
- Seul le contrepoids mesure autre chose que l'indicateur (la protection) ; le volume et le seuil plancher disent seulement si le contrepoids est lisible.

**Risque résiduel :**
- **Un jour déclenché sans feu n'est pas forcément un jour pour rien :** le dispositif a pu dissuader.
- **Le compte et son contrepoids jugent le seuil, pas l'efficacité du dispositif.** Le niveau est départemental : des zones à risque local peuvent exister un jour non déclenché.

**Valeur indicative en Occitanie** (13 départements, départements-jours de niveau supérieur ou égal à N) :

| N | 2024 (sur 1 560) | 2025 (sur 1 560) | 2026 (sur 1 703) |
|---|---|---|---|
| 2 | 403 | 651 | 1 202 |
| 3 | 77 | 177 | 518 |
| 4 | 1 | 7 | 48 |

- **Lecture :** en 2026 pour N = 3, la Haute-Garonne (35 jours) est proche de la moyenne des 13 départements (518 ÷ 13 = 40), l'Aude est loin devant (107).
- **Lignes utilisables :** 371 sur 371 en Haute-Garonne, 4 823 sur 4 823 pour les 13 départements d'Occitanie.
- **Proxy :** aucun pour le compte, tous les termes ont un champ.

**Pre-mortem.** Dans un an, l'indicateur a échoué : le SDIS a pris une mauvaise décision à cause de lui.

| Rang | Raison d'échec | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | N est relevé pour tenir le budget : peu de jours déclenchés, mais des feux partent les jours non déclenchés. | moyenne | élevée | Le taux de feux partis sous N (Soukaina) affiché à côté du compte |
| 2 | 3 saisons seulement, très différentes (1, 10 puis 35 jours à N = 3) : N est fixé sur une saison qui ne ressemble pas à 2027. | élevée | élevée | Lecture sur les 3 saisons et à l'échelle de l'Occitanie, règle fixée avant la saison |
| 3 | Jours mal alignés : le niveau du jour D est lu dans la mauvaise émission, ou les 3 fichiers sont lus différemment (séparateur, code `1` au lieu de `01`, `dep_nom` et `nom_dep`). | moyenne | moyenne | (pas exigé) Contrôle par échantillon et test de 96 lignes par jour, sans jour manquant (vérifié sur les 3 fichiers) |

**Rôle de chaque indicateur :**

| Indicateur | Rôle | Raison |
|---|---|---|
| Nombre de jours déclenchés par saison, comparé au budget | KPI principal | Répond à G3 et D2 : le seuil est-il tenable avec le budget ? Calculable avec l'archive seule. |
| Taux de feux partis un jour sous le seuil N (Soukaina) | KPI du groupe, à fusionner | Même indicateur que celui de Soukaina. Il joue ici le rôle de contrepoids du compte. |
| Part des jours déclenchés sans départ de feu | KPI secondaire | Dit combien de jours déclenchés l'ont été pour rien. Demande le croisement avec la BDIFF. |
| Nombre de départs de feu de la saison | Garde-fou | Volume et seuil plancher : sous [10, à valider] feux, le taux de feux sous N n'est pas lu. |
| Moment de la saison (mois) | Contexte | Explique sans guider l'action : en 2025, 9 des 10 jours de niveau 3 ou plus du 31 sont en août. On le note, on ne le pilote pas. |
| Corrélation entre feux et température | Écarté | Si elle double, personne ne fait rien de différent : l'indice contient déjà la température, l'humidité, le vent et les précipitations (PDF de la Météo des forêts). |
| Niveau moyen de l'indice par saison | Écarté | Si la valeur double, personne ne fait rien de différent : la décision porte sur un seuil N, et une moyenne cache les jours de pointe (4 jours de niveau 4 en 2026 dans le 31). |


## Soukaina Goumih

Objectif suivi dans [01_objectif_soukaina-goumih.md](01_objectif_soukaina-goumih.md) (D2, question G4). Fiche proposée pour relecture.

### Fiche : part des départs de feu sous le seuil de renfort

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | **G4.** Quelle part des feux survient un jour de danger faible ? Pour D2, comparer la couverture des seuils de renfort. Au 30 septembre 2027, viser dans le 31 une réduction d'au moins [x points de pourcentage] par rapport à `N = 3` sur les mêmes jours et feux, sans que le nombre de jours de renfort dépasse le budget (KPI secondaire, fiche de Samy). Référence locale mesurée en rubrique 10 ; cible à fixer avec le SDIS. |
| 2. Formule : numérateur, dénominateur, unité | **Numérateur** — feux recensés en saison avec un niveau J+1 apparié strictement inférieur à `N`. **Dénominateur** — tous les feux recensés en saison avec un niveau J+1 apparié dans le même périmètre. **Unité** — %. Chaque incendie est compté une fois, même si plusieurs feux partagent un jour et un département. Avec zéro feu apparié, afficher « non calculable ». |
| 3. Paramètres | Seuil de référence `N = 3` et variantes `N = 2` ou `N = 4`. Un jour est classé en renfort simulé si son niveau prévu est supérieur ou égal à `N`. La prévision est le J+1 émis la veille. L'horodatage de première alerte est converti de l'UTC vers `Europe/Paris` avant d'en extraire la date. Fixer ces règles et la fenêtre saisonnière avant la comparaison. |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne pour D2, départements intérieurs d'Occitanie pour la référence (D-019, qui modifie D-004 : la moyenne de l'Occitanie décrit surtout le littoral). Saisons communes 2024 et 2025 pour le repère, saison 2027 avec bilan au 30 septembre pour l'objectif. Un feu est apparié à une seule prévision au grain département × jour. Suivi mensuel si le SDIS fournit un relevé d'intervention à jour, sinon bilan après publication des données annuelles. |
| 5. Source et champs | [BDIFF](../docs/sources/fiche-bdiff.md), couches Géorisques 2024 (`FeatureServer/16`) et 2025 (`FeatureServer/13`) : `Departement` et `Date_de_premiere_alerte`. [Archives de la Météo des forêts](../docs/sources/fiche-archives-meteo-des-forets.md), CSV 2024 et 2025 : `num_dep`, `date` d'émission et `niveau_j1`. Joindre sur le code département harmonisé et le jour prévu, soit le jour d'émission + 1. |
| 6. Lignes utilisables | La [section 2 du diagnostic](01_diagnostic_objectifs.md#2-hypothèse-stratégique-binôme-a) utilise **557/557 feux en saison (100 %)** en Occitanie et **4/4 (100 %)** dans le 31. Rapportés aux feux recensés toute l'année, ces effectifs représentent **557/885 (62,9 %)** et **4/5 (80 %)**. Les feux hors saison sont comptés à part (328 en Occitanie) et les échecs de jointure en saison sont à signaler séparément. |
| 7. Proxy et biais | Le jour local de première alerte approxime le jour de départ réel. Une alerte après minuit peut déplacer le feu vers un autre niveau, dans les deux sens. Le seuil simule le déclenchement. Si le SDIS active parfois le renfort sous le seuil, la part estimée de feux hors renfort est **surestimée**. S'il omet des activations au-dessus du seuil, elle est **sous-estimée**. Si des petits feux sont davantage omis sous le seuil, le taux est **sous-estimé**. |
| 8. Décision éclairée | Une part élevée justifie de tester un seuil plus bas et de chiffrer les jours supplémentaires. Si le nombre de jours de renfort dépasse le budget (KPI secondaire), soumettre le compromis au SDIS et examiner une surveillance ciblée. Si la part est faible et les volumes suffisants, le SDIS peut garder le seuil testé. |
| 9. Propriétaire | Soukaina Goumih porte l'indicateur. Samy Bouaouni vérifie le calcul et Hocine Ait Yakoub relit la qualité des données et le RACER. Répartition proposée pour validation en groupe. |
| 10. Référence (S3) | **Période équivalente :** la saison de la Météo des forêts de chaque année, avec `niveau_j1` et `N = 3` (D-015). Seules les saisons 2024 et 2025 sont communes à la BDIFF et à l'indice. **Valeur de départ du 31 ([a], mesurée) : 2 feux sur 4 en saison (50 %)**, 2024 et 2025 réunies. En 2024, aucun feu en saison : non calculable ; en 2025, 2 sur 4 (50 %). Sous le seuil plancher : non lisible seule. **Référence comparable : les départements intérieurs d'Occitanie** (D-016), **28 feux sur 39 (72 %)** : 7 sur 7 (100 %) en 2024 et 21 sur 32 (66 %) en 2025. Le résultat est le même avec ou sans les Hautes-Pyrénées, qui n'ont aucun feu en saison. L'Occitanie (315 sur 557, 57 %) n'est pas la bonne référence : elle est dominée par les départements méditerranéens. |
| 11. Historique retenu et bruit (S3) | **Historique :** saisons 2024 et 2025 (D-015), puis 2026 dès la publication de la BDIFF 2026. Deux valeurs, donc **une seule variation**. **Variation observée :** départements intérieurs −34 points (de 100 % à 66 %, sur 7 puis 32 feux) ; départements méditerranéens −17 points ; Occitanie −16 points (de 65 % à 49 %). **Bruit : non estimable.** Une seule variation ne permet pas de séparer le bruit de l'effet de la saison. Dans le 31, aucune variation n'est même calculable (aucun feu en saison en 2024). |
| 12. Seuil d'alerte (S3) | **Pas de seuil en variation :** le bruit n'étant pas estimable, aucun écart d'une saison à l'autre ne peut être déclaré anormal. L'Occitanie a varié de 16 points sans changement de seuil : la baisse visée de [x points] se lit donc **sur les mêmes jours et les mêmes feux**, en recalculant la saison avec `N = 3` (D-017), et non en comparant deux saisons. **Seuil de lecture :** la part du 31 n'est lue qu'au-dessus du seuil plancher, [10, à valider] feux en saison (D-014) ; un feu de plus ou de moins la fait varier de 25 points sur 4 feux. En dessous, on lit la référence des départements intérieurs. **Alerte :** si le nombre de jours de renfort du seuil retenu dépasse [budget] (KPI secondaire), le seuil est relevé ou le renfort ciblé. |

**Changement de paramètre.** En Occitanie, passer de `N = 3` à `N = 2` ramène le numérateur de **315 à 59** sur les mêmes **557** départs, soit de **57 % à 11 %**. À `N = 2`, seuls les feux des jours prévus au niveau 1 comptent au numérateur. Les sources, dates, clés de jointure et effectifs de référence restent identiques. Les jours de renfort simulé (KPI secondaire) passent de **254 à 1 054**, et 70 % d'entre eux (739) n'enregistrent aucun départ. Le seuil 2 couvre plus de feux sur ces saisons, mais demanderait de financer **800 jours-départements** supplémentaires à l'échelle régionale, à comparer au budget.

**RACER**

- **Relevant** — La part des départs sous le seuil renseigne directement le choix de seuil D2.
- **Accepted** — Faire valider par le SDIS la définition d'un feu recensé, l'usage du J+1 et la cible locale.
- **Credible** — La prévision et la date de première alerte sont définies et traçables, et le taux s'interprète avec le dénominateur et la part appariée.
- **Easy** — Le calcul utilise deux sources publiques, et un suivi en cours de saison dépend des données d'intervention du SDIS.
- **Robust** — Le taux est sensible au seuil, à la date retenue et aux petits effectifs, d'où les garde-fous et le contrôle de jointure.

**Détournement (K4).** L'équipe qui calibre le seuil pourrait l'abaisser pour couvrir beaucoup plus de feux sur le papier. Le taux de feux sous le seuil baisserait mécaniquement, tandis que la charge de renfort pourrait dépasser le budget.

**Garde-fou.** Afficher à côté du KPI la part des jours de renfort simulé sans feu recensé et le volume de jours à financer. Figer les dates et les règles de comptage avant le calcul. Pour le 31, afficher les effectifs et différer l'arbitrage local si le volume est inférieur au plancher à fixer avec le SDIS.

**Risque résiduel.** Une journée de renfort sans feu recensé peut correspondre à un départ évité ou à un feu absent de la BDIFF. Le croisement mesure la couverture théorique de la règle. Les activations réelles et l'effet des patrouilles nécessitent des données du SDIS.

**Second indicateur — part des jours de renfort simulé sans départ recensé.** Diviser le nombre de jours-départements au niveau J+1 supérieur ou égal à `N` sans départ recensé par le nombre total de jours-départements éligibles au même seuil, sur la même saison et le même périmètre, puis multiplier par 100. Sources : archives de la Météo des forêts et BDIFF. Partir des jours-départements météo en saison et y joindre le nombre de départs par jour-département. Si une rupture de couverture est identifiée, compter ces jours à part et les exclure des deux termes pour chaque scénario comparé. Avec zéro jour éligible, afficher « non calculable ». Repère régional à `N = 3` selon le diagnostic : **116/254 (46 %)**.

**Pre-mortem**

| Rang | Raison d'échec | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Dans le 31, un feu reclassé change le taux historique de 25 points sur quatre feux en saison. Un seuil est retenu sur un résultat instable. | Élevée | Élevée | Afficher les volumes, fixer un effectif minimal, lire le repère régional et demander les données d'intervention au SDIS. |
| 2 | L'équipe abaisse le seuil après avoir vu les résultats, puis recommande une règle qui mobilise trop souvent les équipes. | Moyenne | Élevée | Figer les règles avant le test, évaluer le taux sans départ recensé et la charge au regard du budget. |
| 3 | Des alertes proches de minuit sont appariées au mauvais jour à cause de l'heure UTC ou du décalage J+1. | Moyenne | Moyenne | Vérifier un échantillon d'alertes près de minuit et de feux aux limites de saison. |

**Rôle de chaque indicateur**

| Indicateur | Rôle | Raison |
|---|---|---|
| Part des départs de feu sous le seuil | KPI principal D2 | Mesure la couverture de la règle de renfort testée. |
| Nombre de jours de renfort simulé | KPI secondaire | Sert à chiffrer la charge et aide à éliminer les seuils incompatibles avec le budget. |
| Part des jours de renfort simulé sans départ recensé | Garde-fou | Rend visible la mobilisation supplémentaire les jours où aucun feu n'est recensé. |
| Nombre de feux appariés et part des feux hors saison | Contexte | Documente la solidité du taux et la limite calendaire de l'analyse. |
| Température maximale seule | Écarté | Sa valeur seule ne permet pas de choisir un seuil de la Météo des forêts pour le dispositif. |

## Jeu d'indicateurs v1 (groupe)

Rédigé par Maha Younsi le 9 décembre 2026, après la décision du groupe de ne garder qu'un objectif, **O2** ([section 5 du diagnostic](01_diagnostic_objectifs.md#5-objectif-retenu), [D-019](../docs/matrice/journal-des-decisions.md)). Remplace la v0 ci-dessous, conservée pour la trace.

| Indicateur | Rôle | Formule | Référence (N = 3) | Historique et bruit | Seuil d'alerte | Fiche |
|---|---|---|---|---|---|---|
| Part des départs de feu partis un jour de niveau J+1 inférieur à N | **KPI principal** | Feux en saison avec un niveau J+1 < N ÷ feux en saison avec un niveau J+1 apparié | **Groupe de comparaison (09, 12, 32, 46, 81, 82) : 72 %** (28 sur 39 ; 100 % en 2024, 66 % en 2025). 31 : 2 feux sur 4 (2025 ; aucun feu en saison en 2024), sous le seuil plancher. Occitanie, pour le contexte : 57 % (315 sur 557), dominée par les départements méditerranéens | BDIFF × Météo des forêts 2024-2025, les seules saisons communes aux deux sources. **Bruit non estimable** : une seule variation (−34 points dans le groupe, −16 en Occitanie) | **Non estimable** pour le suivi d'une année sur l'autre. La comparaison du seuil proposé au seuil 3 se fait **sur les mêmes jours et les mêmes feux** : l'écart est mécanique et ne dépend pas du bruit | [Soukaina](#soukaina-goumih) |
| Nombre de jours de renfort (niveau J+1 ≥ N), comparé au budget | **KPI secondaire** (contrepoids du KPI principal) | Jours de la saison où le niveau J+1 du 31 est ≥ N | 31 : 1, 10 et 35 jours (2024, 2025, 2026). Groupe de comparaison : 0,2, 4,5 et 22,2 jours par département | Météo des forêts 2024-2026. **Bruit non estimable** : 2 variations de même sens (×10 puis ×3,5 dans le 31) | **[budget]** de jours renforçables par été, à demander à la direction (D-006) | [Samy](#samy-bouaouni) |

**Pourquoi ces deux indicateurs ensemble.** Baisser N fait baisser le KPI principal mais augmente le KPI secondaire ; monter N fait l'inverse. Ils sont toujours lus ensemble : le KPI secondaire sert de garde-fou au KPI principal. Le seuil recommandé est celui qui couvre le plus de feux sans dépasser le budget.

**Ce qui n'est plus suivi dans la v1, et pourquoi**

| Indicateur de la v0 | Raison |
|---|---|
| Part des départs de feu dans les secteurs prioritaires, taux de répétition, surface médiane hors secteurs (O1) | O1 est écarté : non calculable à la maille communale, aucun feu du 31 ne revient dans la même commune ([D-018](../docs/matrice/journal-des-decisions.md)). |
| Écart du 31 au groupe sur la part des jours de renfort avec feu ; part des jours sans renfort avec feu (O3) | O3 n'est pas retenu comme objectif. Son groupe de comparaison est repris dans le [plan d'attribution](03_attribution.md). |
| Part des jours de renfort sans départ recensé (garde-fou) | Retiré par le groupe : le KPI secondaire joue déjà le rôle de contrepoids. La condition correspondante est retirée de l'objectif (D-019). |
| Nombre de départs de feu et de jours de renfort du 31 (volume) | Devient une **règle de lecture** et non un indicateur : sous [10, à valider] feux, la valeur du 31 ne se lit pas seule. |
| Part des feux hors saison, jours de niveau 3 ou plus, mois de la saison (contexte) | Affichés comme contexte dans l'application, sans rôle de KPI. |

**Règles de la v1**

- **Référence :** le groupe de comparaison des six départements intérieurs, et non l'Occitanie, dont la moyenne décrit surtout le littoral (5 départements font 92 % des feux en saison). Choisie avant de lire le résultat (D-019).
- **Seuil plancher :** sous [10, à valider] départs de feu dans la saison, aucune valeur du 31 n'est lue seule ; on lit le groupe de comparaison.
- **Règles communes fixées à l'avance :** J+1 publié la veille, date locale de première alerte, un département × un jour, seuil d'essai N = 3 (D-013).
- **Calcul :** couche nettoyée du pipeline (`data/clean/`), affichée dans l'application Streamlit (`app/`).

## Jeu d'indicateurs v0 (groupe, remplacé par la v1)

Proposé par Maha Younsi à partir des quatre fiches, à valider en réunion. Les objectifs O1 à O4 sont ceux de la [version précédente de la section 5 du diagnostic](01_diagnostic_objectifs.md#version-précédente-8-décembre-2026) et les fichiers individuels.

| Indicateur | Rôle | Objectif suivi | Garde-fou associé | Raison (si écarté) |
|---|---|---|---|---|
| Part des départs de feu dans les secteurs prioritaires (fiche Maha) | KPI principal | O1 | Surface médiane parcourue hors secteurs ; nombre de communes prioritaires et de feux affiché | |
| Part des départs de feu partis un jour de niveau inférieur au seuil N (fiche Soukaina) | KPI principal | O2 | Part des jours de renfort sans départ recensé ; nombre de jours déclenchés comparé au budget (KPI principal de O4) | |
| Écart du 31 au groupe de comparaison sur la part des jours de renfort avec feu (fiche Hocine) | KPI principal | O3 | Part des jours sans renfort avec feu, pour le 31 et le groupe | |
| Nombre de jours déclenchés par saison, comparé au budget (fiche Samy) | KPI principal | O4 | Part des départs de feu partis un jour sous N (KPI principal de O2) | |
| Taux de répétition : part des communes touchées une saison qui le sont à nouveau la suivante (fiche Maha) | KPI secondaire | O1 | | |
| Part des jours de renfort avec feu, par territoire (fiche Hocine) | KPI secondaire | O3 | | |
| Surface médiane parcourue par les feux hors secteurs prioritaires (fiche Maha) | Garde-fou | O1 | | |
| Part des jours de renfort sans départ recensé (fiches Soukaina et Samy) | Garde-fou | O2 | | |
| Part des jours sans renfort avec au moins un feu (fiche Hocine) | Garde-fou | O3 | | |
| Nombre de départs de feu et de jours de renfort du 31 dans la saison (toutes les fiches) | Garde-fou | O1 à O4 | | |
| Nombre de jours de niveau 3 ou plus dans le 31 | Contexte | | | |
| Part des départs de feu hors saison de la Météo des forêts (37 % en Occitanie, 1 sur 5 dans le 31) | Contexte | | | |
| Mois de la saison (en 2025, 9 des 10 jours de niveau 3 ou plus du 31 sont en août, fiche Samy) | Contexte | | | |
| Surface parcourue à l'arrivée des secours | Écarté | | | Champ `SurfaceFeuArriveeSecour` vide sur les 885 lignes : infaisable. |
| Nombre total de feux en Occitanie | Écarté | | | Si la valeur double, aucune décision du SDIS 31 ne change : métrique de vanité. |
| Classement des communes du 31 ou des 13 départements d'Occitanie | Écarté | | | Ne change aucune décision et stigmatiserait des territoires sur quelques feux. |
| Corrélation entre feux et température ; température maximale seule | Écarté | | | L'indice contient déjà la température : si la valeur double, personne ne fait rien de différent. |
| Niveau moyen de l'indice par saison | Écarté | | | La décision porte sur un seuil ; une moyenne cache les jours de pointe. |

**Règles du jeu**

- **Un KPI principal par objectif**, et chacun a au moins un garde-fou qui ne mesure pas la même chose.
- **Garde-fous croisés entre O2 et O4 :** le KPI principal de chacun est le contrepoids de l'autre. Baisser N améliore O2 et dégrade O4 ; le monter fait l'inverse. Les deux sont toujours affichés ensemble.
- **Un seul calcul, deux usages :** la part des jours de renfort sans départ recensé (garde-fou de O2) vaut 100 % moins la part des jours de renfort avec feu (secondaire de O3).
- **Seuil plancher commun :** sous [10, à valider] départs de feu ou jours de renfort dans la saison, aucune valeur du 31 n'est lue ; on lit l'Occitanie ou le groupe de comparaison (D-004).
- **Règles communes fixées à l'avance :** J+1, date locale de première alerte, un département × un jour, seuil d'essai N = 3 (section 4 du diagnostic, à inscrire au journal).

Test pour écarter un indicateur : si sa valeur double, qui fait quoi différemment ? Si personne, il est écarté.

Taille du jeu : 13 indicateurs suivis (4 KPI principaux, 2 secondaires, 4 garde-fous, 3 de contexte), soit 12 calculs distincts. À valider en réunion.

# Objectif de Samy Bouaouni

Projet feux-de-foret-occitanie · Auteur : Samy Bouaouni · Statut : à présenter au groupe

## Question de départ

**G3** (matrice du groupe, issue de ma Q4) : combien de jours par été le niveau de la Météo des forêts dépasse-t-il le seuil de déclenchement en Haute-Garonne, par rapport au nombre de jours que le budget permet de renforcer ?

## Décision que la réponse permet de prendre

**D2 :** à partir de quel niveau de la Météo des forêts le SDIS 31 déclenche le dispositif renforcé (patrouilles, guet) en 2027, avec un budget qui ne permet pas de renforcer tout l'été.

Si le nombre de jours au-dessus du seuil dépasse ce que le budget permet, le SDIS relève le seuil ou cible certaines zones. Sinon, il garde un seuil bas.

Le taux de feux partis un jour sous le seuil (indicateur de Soukaina) dit si le seuil est assez bas. Mon indicateur dit s'il reste tenable : les deux se lisent ensemble.

## Trois formulations (exercice 2)

1. **Une action, qui n'est pas un objectif :** compter les jours de la saison où le niveau de la Météo des forêts atteint le seuil.
2. **Un objectif, sans être SMART :** choisir un seuil de déclenchement que le budget peut tenir tout l'été.
3. **Un objectif SMART (un résultat, une échéance, une condition) :** d'ici le 30 septembre 2027, ramener de [a] à au plus [budget] le nombre de jours de la saison où le niveau du 31 est supérieur ou égal à N. N est fixé avant le début de la saison. Condition : la part des feux du 31 partis un jour de niveau inférieur à N ne dépasse pas [x %].

### Le même objectif, critère par critère

- **Spécifique :**
  - jours de la saison de l'indice 2027 (environ du 3 juin au 30 septembre) où le niveau du 31 est supérieur ou égal à N ;
  - N choisi avant la saison, à partir des saisons passées.
- **Mesurable :**
  - le nombre de jours passe de [a] à au plus [budget] ;
  - niveau du jour : `niveau_j1` de l'émission de la veille (archive Météo des forêts, champs `date`, `num_dep`) ;
  - la condition se lit avec l'indicateur de Soukaina (part des feux partis sous N), calculé avec la BDIFF ou les interventions du SDIS 31.
- **Atteignable :** [a] est connu avec l'archive (voir la situation de référence). [budget] est à demander à la direction, et l'objectif est fixé avec elle.
- **Réaliste :**
  - la condition sur la part des feux empêche de gagner en relevant N jusqu'à ne plus déclencher jamais ;
  - N est fixé à l'avance, il ne peut pas être ajusté après coup.
- **Temporel :**
  - le 30 septembre 2027 ;
  - la commande parle du « printemps et de l'été prochains », mais l'indice n'existe que de juin à septembre : le dispositif de mars à mai ne peut pas être piloté avec ce niveau.

## Situation de référence

**[a] = 35 jours, mesuré** : jours déclenchés en 2026 avec N = 3 (`niveau_j1`, du 3 juin au 30 septembre comme sur la saison entière). Il se calcule avec l'archive seule. Haute-Garonne, `niveau_j1`, jours où le niveau est supérieur ou égal à N :

| N | 2024 (sur 120 jours) | 2025 (sur 120 jours) | 2026 (sur 131 jours) |
|---|---|---|---|
| 2 | 16 | 51 | 105 |
| 3 | 1 | 10 | 35 |
| 4 | 0 | 0 | 4 |

Avec N = 3, [a] vaut 35 jours (saison 2026). Les saisons diffèrent beaucoup : 1, 10 puis 35 jours. Avec 3 saisons seulement, une seule saison ne suffit pas pour fixer [budget].

**[budget] : à demander à la direction du SDIS 31** (nombre de jours ou de zones que le budget permet de renforcer). C'est la donnée qui manque pour juger [a].

**Valeur indicative, à l'échelle de l'Occitanie** (13 départements, départements-jours de niveau supérieur ou égal à 3) : 77 en 2024, 177 en 2025, 518 en 2026, soit une moyenne de 40 jours par département en 2026. La Haute-Garonne (35) en est proche.

## Test de cohérence

Comment atteindre l'objectif sans faire avancer la stratégie (« lutter au mieux contre les départs de feu ») ?

1. **Relever N au maximum.** Avec N = 4, il y a 0 à 4 jours déclenchés par saison : le budget est tenu sans jamais renforcer. Parade : la condition sur la part des feux partis sous N.
2. **Choisir N après coup.** On prend le N qui donne le bon nombre de jours sur la saison écoulée. Parade : N est écrit dans le dépôt avant la saison et n'est plus modifié.
3. **Tenir le budget, sans mieux lutter.** Le nombre de jours baisse, mais rien ne dit que les jours déclenchés sont les bons. L'objectif mesure la charge du dispositif, pas son efficacité. Un jour déclenché sans feu n'est pas une fausse alerte : le dispositif peut avoir dissuadé. C'est le risque résiduel de la fiche d'indicateur.
4. **Profiter d'une saison calme.** En 2024, N = 3 ne déclenche qu'un jour : le budget est tenu par la météo, pas par le choix de N. Parade : juger sur plusieurs saisons et lire aussi l'Occitanie (D-004), avec le seuil plancher du groupe sur le nombre de feux.
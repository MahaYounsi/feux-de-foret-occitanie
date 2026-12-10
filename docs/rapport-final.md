# Rapport final — Feux de forêt en Occitanie

Projet de groupe HETIC MD5 · Maha Younsi, Soukaina Goumih, Hocine Ait Yakoub, Samy Bouaouni · 10 décembre 2026

## 1. La demande

La direction du SDIS 31 (Haute-Garonne) prépare la saison feux 2027. Elle nous pose deux questions : où concentrer ses moyens, et **à partir de quel niveau de la Météo des forêts déclencher le dispositif renforcé** (patrouilles, guet). Le seuil actuel divise les chefs de centre : certains voient des alertes sans feu, d'autres ont combattu des feux partis les jours où l'indice était au plus bas. Et le budget ne permet pas de renforcer tout le département pendant tout l'été.

## 2. Les mots du rapport

Ces définitions viennent de notre glossaire commun.

- **Départ de feu :** le début d'un incendie, quelle que soit la surface brûlée ensuite.
- **Seuil de déclenchement :** le niveau de la Météo des forêts (de 1, faible, à 4, très élevé) à partir duquel le SDIS active le dispositif renforcé.
- **Jour de renfort :** un jour où le niveau prévu la veille atteint ou dépasse le seuil.
- **Fausse alerte :** un jour de renfort sans aucun départ de feu.
- **Feu manqué :** un départ de feu survenu un jour sous le seuil, donc sans renfort.
- **Groupe de comparaison :** des départements qui ressemblent au 31, utilisés comme référence.
- **Seuil plancher :** le nombre minimal de feux sous lequel une valeur n'est pas lue, parce qu'un seul feu de plus ou de moins la change trop.

## 3. Ce que nous avons constaté

Nous avons croisé les incendies recensés (base BDIFF) avec les niveaux publiés par la Météo des forêts, sur les deux seules saisons communes aux deux sources : 2024 et 2025.

**Le seuil se trompe dans les deux sens.** En Occitanie, au seuil 3, près de la moitié des jours de renfort sont des fausses alertes (46 %), et plus de la moitié des feux sont des feux manqués (57 %). Baisser le seuil réduit les feux manqués mais multiplie les fausses alertes ; le monter fait l'inverse. Aucun seuil ne supprime les deux erreurs : il faut choisir un compromis.

**L'Occitanie n'est pas homogène.** Les départements méditerranéens (Aude, Gard, Hérault, Lozère, Pyrénées-Orientales) concentrent 92 % des feux de la région pendant la saison, et y connaissent des feux même les jours de danger faible. Les départements de l'intérieur en ont beaucoup moins. La Haute-Garonne ressemble à ces derniers.

**La Haute-Garonne a trop peu de feux pour être lue seule.** Elle ne compte que 4 départs de feu pendant les deux saisons étudiées. Nous la comparons donc à un groupe de six départements intérieurs qui lui ressemblent : Ariège, Aveyron, Gers, Lot, Tarn et Tarn-et-Garonne.

## 4. L'objectif retenu

Chaque membre a proposé un objectif. Le groupe n'en a gardé qu'un, parce qu'il répond à la question la plus précise de la direction et qu'il se comprend simplement (« sur 100 feux, combien sont partis sans renfort ? ») :

> D'ici le 30 septembre 2027, réduire d'au moins [x points] la part des feux manqués dans le 31 par rapport au seuil 3, sans que le nombre de jours de renfort dépasse le budget de la saison.

Il se suit avec **deux indicateurs, toujours lus ensemble** :

| Indicateur | Ce qu'il dit | Valeur de départ (seuil 3) |
|---|---|---|
| Part des feux manqués (indicateur principal) | Combien de feux partent sans renfort | 72 % dans le groupe de comparaison (28 feux sur 39) ; 2 feux sur 4 dans le 31 |
| Nombre de jours de renfort (indicateur secondaire) | Ce que le seuil coûte | 31 : 1 jour en 2024, 10 en 2025, 35 en 2026 |

Le second empêche de tricher avec le premier : baisser le seuil réduit les feux manqués, mais fait exploser les jours de renfort et sort du budget.

## 5. Ce que change le seuil

| Seuil | Feux manqués dans le groupe | Jours de renfort dans le 31 en 2026 |
|---|---|---|
| 2 | 41 % | 105 jours |
| 3 | 72 % | 35 jours |
| 4 | 100 % | 4 jours |

Passer du seuil 3 au seuil 2 couvrirait beaucoup plus de feux, mais triplerait les jours de renfort. Le seuil 4 coûte presque rien, mais ne couvre plus aucun feu.

## 6. Nos recommandations

1. **Retenir le seuil le plus bas que le budget permet.** Avec au moins 105 jours de renfort par saison, le seuil 2 ; entre 35 et 104 jours, le seuil 3 ; en dessous, le seuil 4, qui laisse presque tous les feux sans renfort.
2. **Graduer l'effort selon le risque, en deux paliers.** Au niveau 2, une veille légère (patrouille mobile, guet ciblé) ; à partir du niveau 3, le renfort complet. Un jour de niveau 2 connaît environ quatre fois plus de feux qu'un jour de niveau 1, et un jour de niveau 3 environ sept fois plus qu'un jour de niveau 2.
3. **Prévoir une veille hors saison.** 37 % des feux partent avant juin ou après septembre, quand la Météo des forêts n'est pas publiée.
4. **Fixer les règles avant le 1er juin 2027** (seuil, groupe de comparaison) et ne plus les changer, pour que le bilan de la saison soit honnête.

**Comment saura-t-on si ça a marché ?** Fin 2027, on comparera l'évolution du 31 à celle du groupe de comparaison. Si les deux bougent pareil, c'est la météo de l'année ; si le 31 fait mieux, c'est l'effet du nouveau seuil.

## 7. Limites

- **Deux saisons seulement** croisent les feux et les niveaux : on ne peut pas encore distinguer une vraie tendance d'une variation normale d'une année sur l'autre.
- **Le 31 reste sous le seuil plancher** : ses chiffres ne se lisent pas seuls, d'où le groupe de comparaison.
- **Les jours de renfort sont simulés** à partir des niveaux publiés : nous ne savons pas quand le SDIS a réellement renforcé.
- **Une fausse alerte n'est pas toujours une erreur** : la présence des patrouilles a pu empêcher un départ de feu.
- **La question « où concentrer les moyens »** n'a pas pu être chiffrée : dans le 31, les feux ne reviennent jamais dans la même commune d'une année sur l'autre.
- **La comparaison avec le reste de la France** n'est pas faite.

**À demander à la direction :** le budget de jours de renfort, le seuil actuel, le délai nécessaire pour déclencher le dispositif, et ses relevés d'intervention, plus nombreux que les feux recensés, qui permettraient de lire le 31 seul.

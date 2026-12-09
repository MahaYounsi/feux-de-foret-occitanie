# Journal des décisions — Occitanie

Une entrée numérotée par décision. On ne supprime jamais une entrée : une décision remplacée est marquée « remplacée par D-xxx ». Les questions G1 à G9 sont celles de la [matrice](matrice.md).

Statuts : **proposée** (en attente de validation par le groupe) · **validée** · **remplacée**.

---

## D-001 — Questions retenues par le groupe

- **Question :** quelles questions le groupe traite-t-il ?
- **Manque :** 21 questions dans les quatre analyses, avec de nombreux doublons.
- **Décision :** fusion en 9 questions (G1 à G9), avec la trace des questions d'origine dans la matrice. Priorité proposée : G3, G5, G6 (seuil) puis G1, G2 (moyens) puis G4, G7, G8, G9.
- **Raison :** les quatre analyses convergent sur les deux décisions de la direction (où placer les moyens, quel seuil) : G1, G5 et G6 ont été posées par les quatre membres, G3 par trois. La priorité suit la décision la plus précise de la commande (le seuil).
- **Ce qu'elle coûte :** G7, G8 et G9, posées par un seul membre, risquent de n'être traitées qu'en partie.
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi, à partir des analyses de Maha Younsi, Hocine Ait Yakoub, Samy Bouaouni et Soukaina Goumih
- **Statut :** proposée

## D-002 — G1 : localiser les départs de feu

- **Question :** G1 — où se concentrent les départs de feu dans le 31 ?
- **Manque :** historique des départs à la commune sur dix saisons ; secteurs du SDIS 31. La BDIFF ouverte ne couvre que 2024-2025 et ne compte que 5 incendies dans le 31.
- **Décision :** **collecter** et **approximer** en attendant :
  - collecter la BDIFF sur les années antérieures à 2024 (export du portail ou couches plus anciennes) ;
  - collecter auprès du SDIS 31 les secteurs d'intervention et, si possible, les interventions pour feux de végétation ;
  - en attendant, approximer avec EFFIS 2000-2026 (surfaces brûlées par commune) et la BDIFF 2024-2025.
- **Raison :** la BDIFF a le bon grain (`Code_INSEE`) mais pas assez d'années ; EFFIS est la seule source ouverte avec un historique long et localisé ; les secteurs n'existent que chez le SDIS.
- **Ce qu'elle coûte :** du temps de collecte, et une dépendance au portail BDIFF et à la réponse du SDIS 31. EFFIS ne voit pas les petits feux et compte des surfaces, pas des départs. Si rien n'est obtenu, la question se limite à 2024-2025 (Hocine) ou se reformule à l'échelle du département (Samy).
- **Divergence :** les quatre membres proposent de collecter, mais pas la même chose : l'historique BDIFF (Hocine, Samy), les secteurs et départs auprès du SDIS (Soukaina, Samy, Maha). Maha ajoute l'approximation par EFFIS. La décision regroupe les trois pistes.
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi, Hocine Ait Yakoub, Samy Bouaouni, Soukaina Goumih
- **Statut :** proposée

## D-003 — G2 : heure des départs de feu

- **Question :** G2 — à quelles heures partent les feux ?
- **Manque :** l'heure réelle du départ.
- **Décision :** **approximer** par l'heure de première alerte de la BDIFF, convertie de UTC en heure locale. EFFIS sert seulement pour les mois.
- **Raison :** c'est la seule heure disponible ; celle d'EFFIS n'est pas exploitable (26 % des dates à 00:00).
- **Ce qu'elle coûte :** l'alerte arrive après le départ, avec un délai inconnu ; très peu de feux dans le 31.
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi
- **Statut :** proposée

## D-004 — G3 : part des jours avec feu par niveau

- **Question :** G3 — pour chaque niveau, quelle part des jours a connu au moins un départ de feu ?
- **Manque :** assez de feux et de saisons dans le 31 : 5 incendies BDIFF sur 2024-2025 ; 1 seul jour au niveau 3 et aucun au niveau 4 en 2024.
- **Décision :** **renoncer** au grain « Haute-Garonne seule » et **reformuler** : croiser la BDIFF et la Météo des forêts sur les saisons 2024 et 2025, à l'échelle de l'Occitanie (885 incendies, 13 départements), puis regarder si le 31 s'écarte de la région. **Approximer** les saisons avant 2024 avec le FWI de Copernicus, à tester.
- **Raison :** un taux calculé sur 5 feux n'a pas de sens ; la région donne un échantillon exploitable. Le FWI suit de près les niveaux dans le 31 à l'été 2025 (valeur moyenne 4,8 au niveau 1, 15,5 au niveau 2, 31,5 au niveau 3).
- **Ce qu'elle coûte :** le résultat décrit l'Occitanie, pas exactement le 31 ; les feux hors saison sont exclus ; le FWI ne reprend pas la sécheresse de la végétation ni l'occupation des sols, que les prévisionnistes ajoutent, et demande un traitement en Python (NetCDF, jointure spatiale).
- **Divergence :** Hocine propose de renoncer en gardant le 31 sur 2024-2025 ; Samy propose de collecter les feux et de présenter le résultat comme indicatif ; Maha propose l'échelle de l'Occitanie. Le retour au fichier (5 incendies dans le 31) fait pencher vers l'Occitanie. L'approximation par le FWI rejoint la « piste à discuter » de Hocine. **À valider en groupe.**
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi, Hocine Ait Yakoub, Samy Bouaouni
- **Statut :** proposée
- **Modifiée par :** [D-019](#d-019--un-seul-objectif-o2-deux-kpi-et-la-référence-du-groupe-de-comparaison) : la référence de lecture du 31 devient le groupe de comparaison des départements intérieurs, la moyenne régionale décrivant surtout le littoral.

## D-005 — G4 : feux les jours de danger faible et hors saison

- **Question :** G4 — quelle part des feux part les jours de danger faible ?
- **Manque :** l'heure réelle du départ, les secteurs, et un niveau de danger hors de la saison de la Météo des forêts, alors que 85 % des surfaces brûlées d'Occitanie le sont hors juin-septembre (EFFIS).
- **Décision :** **approximer** pendant la saison : communes et heures d'alerte BDIFF 2024-2025, croisées avec le niveau J+1. **Renoncer** hors saison en reformulant : traiter à part les feux hors saison et les présenter à la direction comme un résultat.
- **Raison :** c'est ce que les fichiers permettent d'étudier en premier ; on ne peut pas juger un indice les jours où il n'est pas publié, mais ces feux expliquent peut-être les feux « des jours où l'indice était au plus bas » cités dans la commande.
- **Ce qu'elle coûte :** l'heure d'alerte peut être décalée par rapport au départ ; deux saisons seulement ; la commune ne représente pas toujours un secteur du SDIS ; les feux d'hiver sortent de l'analyse du seuil.
- **Date :** 2026-11-18
- **Auteurs :** Soukaina Goumih, Maha Younsi
- **Statut :** proposée

## D-006 — G5 : coûts, budget et seuil actuel

- **Question :** G5 — quel seuil est compatible avec le budget ?
- **Manque :** seuil actuel, jours d'activation, coût d'une journée de renfort, budget (nombre de jours ou de zones renforçables par été).
- **Décision :** **collecter** auprès de la direction du SDIS 31.
- **Raison :** aucune source publique ne contient ces informations ; les jours au-dessus de chaque seuil sont déjà comptés dans la Météo des forêts.
- **Ce qu'elle coûte :** dépendance à la réponse de la direction. En attendant, on présente pour chaque seuil le nombre de jours, les fausses alertes et les feux manqués, sans les chiffrer.
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi, Hocine Ait Yakoub, Samy Bouaouni, Soukaina Goumih (décision identique dans les quatre analyses)
- **Statut :** proposée

## D-007 — G6 : comparaison nationale

- **Question :** G6 — le lien niveau-feux est-il le même dans le 31, en Occitanie et en France ?
- **Manque :** les feux des départements hors Occitanie (extrait BDIFF filtré sur la région).
- **Décision :** **collecter** les couches BDIFF complètes 2024 et 2025 (1 367 et 2 539 incendies) et vérifier la couverture de chaque département avant de comparer ; en attendant, comparaison limitée à l'Occitanie et à la métropole.
- **Raison :** la Météo des forêts couvre déjà les 96 départements métropolitains ; il ne manque que les feux, et les couches complètes existent.
- **Ce qu'elle coûte :** un volume plus important à traiter et des contrôles supplémentaires ; pour l'IFM, une jointure spatiale (pas de code département).
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi, Hocine Ait Yakoub, Samy Bouaouni, Soukaina Goumih (décision identique dans les quatre analyses)
- **Statut :** proposée

## D-008 — G7 : surface boisée

- **Question :** G7 — le 31 est-il plus touché, rapporté à sa surface boisée ?
- **Manque :** la surface boisée par département.
- **Décision :** **collecter** : explorer la BD Forêt V2 (IGN) et en faire une fiche source.
- **Raison :** source présente dans la liste du défi, absente de l'inventaire.
- **Ce qu'elle coûte :** une source de plus à explorer ; membre à désigner.
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi
- **Statut :** proposée

## D-009 — G8 : causes des feux

- **Question :** G8 — quelles sont les causes principales des départs de feu ?
- **Manque :** vérification faite le 18/11 : la colonne `Nature` de la BDIFF est remplie pour 71 % (2024) et 84 % (2025) des incendies d'Occitanie, mais vide pour les 5 incendies du 31.
- **Décision :** **renoncer** au grain du 31 et **reformuler** à l'échelle de l'Occitanie (répartition des causes sur 2024-2025) ; demander au SDIS 31 s'il dispose des causes de ses feux.
- **Raison :** aucune cause n'est renseignée pour le 31 dans la source.
- **Ce qu'elle coûte :** les causes régionales, dominées par les départements méditerranéens (Aude, Hérault), ne décrivent peut-être pas le 31.
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi
- **Statut :** proposée

## D-010 — G9 : la saison 2026

- **Question :** G9 — l'été 2026 a-t-il été exceptionnel ?
- **Manque :** les feux 2026 recensés au sol (BDIFF 2026 non diffusée) ; présence de 2026 dans Copernicus non vérifiée.
- **Décision :** **vérifier** d'abord la présence de 2026 dans Copernicus (Hocine, qui a un compte) ; **approximer** ensuite avec EFFIS 2019-2026 et les niveaux de la Météo des forêts 2024-2026.
- **Raison :** EFFIS est la seule source qui couvre déjà 2026.
- **Ce qu'elle coûte :** EFFIS sous-estime les petits feux ; un danger élevé n'est pas forcément synonyme de plus de feux.
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi
- **Statut :** proposée

## D-011 — Période commune pour les croisements

- **Question :** sur quelle période croiser les feux et les niveaux de danger ?
- **Manque :** la BDIFF ouverte couvre 2024-2025, la Météo des forêts 2024-2026.
- **Décision :** commencer les croisements sur les **saisons 2024 et 2025**, aux dates où les deux sources existent.
- **Raison :** seules saisons communes ; proposée dans l'[inventaire](../sources/inventaire.md) et reprise dans les quatre confrontations.
- **Ce qu'elle coûte :** deux saisons seulement, avec des niveaux élevés rares.
- **Date :** 2026-11-18
- **Auteurs :** Soukaina Goumih (inventaire), Maha Younsi, Hocine Ait Yakoub, Samy Bouaouni
- **Statut :** proposée

## D-012 — Divergence G1 × IFM Copernicus

- **Question :** G1 — l'IFM Copernicus aide-t-il à localiser les départs de feu ?
- **Manque :** degrés divergents pour la même cellule : « absent » (Maha, Soukaina), « partiel » (Hocine, « donnée indirecte »).
- **Décision :** retour au fichier : les variables sont `fwinx`, `latitude`, `longitude` et `valid_time`, sans aucun feu ni surface. Degré retenu : **absent**. L'idée de Hocine devient une question nouvelle dans la matrice : dans quelles parties du 31 le danger météo est-il le plus souvent élevé ?
- **Raison :** la question porte sur les départs de feu ; un danger météo n'est pas un départ.
- **Ce qu'elle coûte :** rien pour G1 ; la question nouvelle demande la jointure spatiale des 13 points de grille du 31.
- **Date :** 2026-11-18
- **Auteurs :** Maha Younsi, Hocine Ait Yakoub, Soukaina Goumih
- **Statut :** proposée

## D-013 — Règles de calcul communes à tous les indicateurs

- **Question :** comment rattacher un feu à un jour et un niveau de danger, de la même façon pour tout le groupe ?
- **Manque :** deux décisions en attente (prévision J+1 ou J+2, « danger élevé » = niveau 3 seul ou 3 et 4) et aucune règle écrite pour la date d'un feu.
- **Décision :**
  - **prévision :** le niveau du jour D est le `niveau_j1` de l'émission du jour D-1 ;
  - **seuil d'essai :** N = 3 (niveaux 3 et 4), avec N = 2 et N = 4 calculés pour comparaison ;
  - **date d'un feu :** jour local (heure de Paris) de `Date_de_premiere_alerte`, convertie depuis l'UTC ;
  - **unité de comptage :** un département × un jour ;
  - **feux hors saison de la Météo des forêts :** comptés à part (D-005).
- **Raison :** règles utilisées pour tous les calculs du diagnostic et des fiches (section 4 de [01_diagnostic_objectifs.md](../../kpi/01_diagnostic_objectifs.md)) ; elles doivent être fixées avant de lire les résultats.
- **Ce qu'elle coûte :** J+1 est connu la veille seulement : si le SDIS a besoin de deux jours pour se préparer, il faudra refaire les calculs en J+2 (en 2026 dans le 31, au seuil 3 : 35 jours en J+1 contre 23 en J+2, fiche de Samy). L'heure d'alerte arrive après le départ réel.
- **Date :** 2026-12-08
- **Auteurs :** Maha Younsi, à partir des fiches de Hocine Ait Yakoub, Samy Bouaouni et Soukaina Goumih
- **Statut :** proposée

## D-014 — Objectifs retenus et jeu d'indicateurs v0

- **Question :** quels objectifs et quels indicateurs le groupe suit-il ?
- **Manque :** quatre objectifs individuels, dont deux suivaient au départ le même indicateur (Soukaina, Samy).
- **Décision :** quatre objectifs retenus, O1 (D1, Maha), O2 (D2, Soukaina), O3 (D2, Hocine) et O4 (D2, Samy), et un jeu de 13 indicateurs (4 KPI principaux, 2 secondaires, 4 garde-fous, 3 de contexte), avec un **seuil plancher** commun de [10, à valider] départs de feu ou jours de renfort sous lequel aucune valeur du 31 n'est lue. Détail : [section 5 du diagnostic](../../kpi/01_diagnostic_objectifs.md) et [jeu d'indicateurs v0](../../kpi/02_fiches_indicateurs.md).
- **Raison :** Samy a recentré son objectif le 8 décembre sur les jours déclenchés comparés au budget : il n'y a plus de doublon. O2 et O4 sont les deux faces du même arbitrage (couverture des feux contre coût en jours) et servent de garde-fou l'un à l'autre.
- **Ce qu'elle coûte :** 13 indicateurs à tenir ; avec la BDIFF seule, le 31 restera souvent sous le seuil plancher.
- **Date :** 2026-12-08
- **Auteurs :** Maha Younsi, à partir des objectifs et fiches des quatre membres
- **Statut :** proposée
- **Remplacée par :** [D-019](#d-019--un-seul-objectif-o2-deux-kpi-et-la-référence-du-groupe-de-comparaison) : un seul objectif (O2) et deux KPI (jeu d'indicateurs v1). Le seuil plancher est conservé.

## D-015 — Historique retenu pour la référence et le bruit

- **Question :** sur quelles années mesurer la situation de référence et le bruit de chaque indicateur ?
- **Manque :** la BDIFF ouverte ne couvrait que 2024-2025 (D-002) ; la Météo des forêts n'existe que de 2024 à 2026.
- **Décision :**
  - **indicateurs BDIFF seule (O1) :** BDIFF 2022-2025, en ajoutant les couches Géorisques 2022 et 2023 (787 et 601 incendies en Occitanie, dont 18 et 5 dans le 31) ;
  - **indicateurs BDIFF × Météo des forêts (O2, O3) :** saisons 2024 et 2025, puis 2026 dès la publication de la BDIFF 2026 ;
  - **indicateur Météo des forêts seule (O4) :** saisons 2024 à 2026 ;
  - **comparaison à période équivalente :** mêmes mois d'une année sur l'autre (1er mars - 30 septembre pour O1, saison de l'indice pour O2 à O4).
- **Raison :** ce sont toutes les années publiées par les sources ; les couches 2022 et 2023 avancent la collecte prévue par D-002.
- **Ce qu'elle coûte :** 2 à 3 valeurs par indicateur seulement. Le bruit est estimable à l'échelle de l'Occitanie, mais **non estimable pour le 31** (0 à 4 feux par saison depuis 2023). 2022 est une année exceptionnelle (17 feux de mars à septembre dans le 31, contre 0 à 4 ensuite).
- **Date :** 2026-12-08
- **Auteurs :** Maha Younsi (calcul : `kpi/calculs/s3_mesures.py`)
- **Statut :** proposée

## D-016 — Groupe de comparaison

- **Question :** à quels départements comparer le 31 pour attribuer un effet à la recommandation ?
- **Manque :** aucun département d'Occitanie n'a exactement le profil du 31.
- **Décision :** Ariège, Aveyron, Gers, Lot, Tarn et Tarn-et-Garonne (09, 12, 32, 46, 81, 82). Écartés : Hautes-Pyrénées (65), jamais au niveau 3 en trois saisons et un seul feu de juin à septembre en quatre ans ; départements méditerranéens (11, 30, 34, 48, 66), régime de feux différent.
- **Raison :** même région et même régime intérieur (jours de niveau 1 ou 2 avec feu : 1,6 % contre 20,5 % dans les départements méditerranéens, 0,9 % dans le 31 ; feux rarement répétés dans les mêmes communes) ; même profil dans le temps de 2022 à 2025 (été 2022 exceptionnel, chute en 2023, reprise en 2025). Comparabilité détaillée dans [03_attribution.md](../../kpi/03_attribution.md).
- **Ce qu'elle coûte :** le 31 a plus de jours de niveau 3 ou plus que le groupe (35 contre 22 en moyenne en 2026) : on compare des variations, pas des niveaux. Le groupe doit être figé avant le 1er mars 2027.
- **Divergence :** Hocine incluait les Hautes-Pyrénées dans les départements intérieurs (binôme B, fiche O3). **À valider avec lui.**
- **Date :** 2026-12-08
- **Auteurs :** Maha Younsi, à partir du groupe proposé par Hocine Ait Yakoub
- **Statut :** proposée

## D-017 — Période et règle de lecture de l'attribution

- **Question :** comment lire en 2027 l'effet de la recommandation ?
- **Manque :** la recommandation n'est pas déployée ; seules les données publiées sont disponibles.
- **Décision :** avant = 2024-2026 (2022-2025 pour O1) ; après = saison 2027 aux mêmes mois. **Effet attribuable = variation du 31 − variation du groupe de comparaison**, lu seulement au-dessus du seuil plancher et au-delà du bruit, à contexte et mesure contrôlés. Pour O2 et O4, l'effet mécanique du seuil se calcule sans groupe, en recalculant 2027 avec l'ancien seuil sur les mêmes jours et les mêmes feux.
- **Raison :** séparer l'effet de l'action de celui du contexte (météo) et de la mesure (source, définitions).
- **Ce qu'elle coûte :** avec la BDIFF seule, l'effet sera souvent « non concluant » dans le 31 ; il faut les interventions du SDIS 31 (D-002).
- **Date :** 2026-12-08
- **Auteurs :** Maha Younsi
- **Statut :** proposée

## D-018 — O1 : maille des secteurs prioritaires

- **Question :** la commune est-elle une bonne maille pour désigner des secteurs prioritaires dans le 31 ?
- **Manque :** les secteurs utilisés par le SDIS 31 (D-002).
- **Décision :** **reformuler** : sur 2022-2025, aucune commune du 31 touchée une année ne l'a été l'année suivante (0 sur 17, 0 sur 5, 0 sur 1). Tester une maille plus large (secteurs du SDIS 31, massifs ou bassins de risque) avant de fixer O1, ou orienter D1 vers des moyens mobiles déclenchés selon la Météo des forêts.
- **Raison :** avec la commune, une liste fixe ne capterait presque aucun feu du 31 ; les départements intérieurs ont le même comportement (taux de répétition de 6 %, 2 % puis 0 %), à l'inverse des départements méditerranéens (36 à 39 %).
- **Ce qu'elle coûte :** O1 n'est pas mesurable tant que la maille n'est pas choisie ; dépendance à la réponse du SDIS 31.
- **Date :** 2026-12-08
- **Auteurs :** Maha Younsi
- **Statut :** proposée

## D-019 — Un seul objectif (O2), deux KPI et la référence du groupe de comparaison

- **Question :** quel objectif calculer et présenter à la direction, avec quels indicateurs et quelle référence ?
- **Manque :** des feux pour quatre objectifs dans le 31 (4 feux en saison sur 2024-2025) ; une maille pour O1 (D-018).
- **Décision :** **garder un seul objectif, O2** (part des départs de feu partis un jour de niveau J+1 inférieur au seuil, objectif de Soukaina Goumih), avec **deux KPI** : le KPI principal de O2 et, comme KPI secondaire, le nombre de jours de renfort comparé au budget (ancien O4). O1 est écarté, O3 fournit le groupe de comparaison du plan d'attribution. Le garde-fou « part des jours de renfort sans départ recensé » et la condition correspondante de l'objectif sont retirés. **La référence de lecture est le groupe de comparaison** des six départements intérieurs (09, 12, 32, 46, 81, 82, D-016), et non l'Occitanie : **modifie D-004**.
- **Raison :** O2 répond à la question la plus précise de la commande et se lit simplement ; ses champs sont remplis à 100 %. Le KPI secondaire est son contrepoids : baisser N améliore O2 et augmente les jours de renfort. La moyenne régionale décrit surtout le littoral : 5 départements (11, 30, 34, 48, 66) font 92 % des feux en saison (514 sur 557) ; un jour de danger faible connaît un feu dans 20,5 % des cas chez eux, contre 1,6 % dans les départements intérieurs et 0,9 % dans le 31. Selon la référence, la part des feux partis sans renfort au seuil 3 vaut 57 % (Occitanie) ou 72 % (groupe de comparaison, 28 sur 39) ; le 31 est à 2 sur 4.
- **Cas particuliers :** le **65** reste hors du groupe (aucun feu en saison ni jour de niveau 3 en 2024-2025 ; il ne change pas les 72 %). La **Lozère (48)** reste dans les départements méditerranéens : sans côte, mais un jour de danger faible y connaît un feu dans 15 % des cas (22,3 % sur le littoral, 1,6 % dans les départements intérieurs) ; l'ajouter au groupe ferait passer la référence de 72 % à 86 % avec 40 feux sur 79. « Méditerranéen » désigne le régime de feux, pas la côte.
- **Ce qu'elle coûte :** D1 (où concentrer les moyens) n'a plus d'objectif chiffré ; sans garde-fou sur les jours sans feu, une hausse des fausses alertes ne se voit qu'à travers le nombre de jours de renfort ; la référence repose sur 39 feux et 2 saisons.
- **Date :** 2026-12-09
- **Auteurs :** Maha Younsi (rédaction), à partir de la proposition du groupe
- **Statut :** proposée

---

## Décisions en attente (à trancher en groupe)

| Sujet | Options | Ce qui permettra de trancher |
|---|---|---|
| Prévision retenue pour un jour donné | J+1 (la plus récente) ou J+2 (connue plus tôt) | Le délai dont le SDIS 31 a besoin pour déclencher le dispositif (à demander). **J+1 retenu provisoirement par D-013.** |
| « Danger élevé » | Niveau 3 seul ou niveaux 3 et 4 | Ce que les chefs de centre entendent par « danger élevé » (à demander). **Niveaux 3 et 4 retenus provisoirement par D-013.** |
| Fiche de référence Météo des forêts | Fiche de Hocine ou de Samy | Fusion en une fiche, en gardant les contributions des deux |
| Territoire national | France métropolitaine ou avec l'outre-mer | Couverture de la Météo des forêts : métropole seulement |
| Unité des surfaces BDIFF | Hectares ou mètres carrés | Documentation de l'export BDIFF (valeurs comme 40 000 pour un feu du 31) |
| Écart BDIFF / EFFIS dans le 31 | 5 incendies BDIFF contre 12 surfaces EFFIS sur 2024-2025 | Comparer feu par feu (date, commune) pour comprendre ce que chaque source retient |
| Critère de réussite du dispositif | Moins de feux ou moins de surface brûlée (question de Samy) | À demander à la direction |

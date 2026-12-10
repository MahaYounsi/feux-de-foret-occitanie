

import pandas as pd

from pipeline import config


def verifier(feux, jours, rapport, journal=print):
    controles = []

    def noter(nom, ok, detail):
        controles.append({"controle": nom, "ok": bool(ok), "detail": detail})

    # --- Niveaux (Météo des forêts)
    noter("Les 13 départements d'Occitanie sont présents",
          set(jours["departement"]) == set(config.DEPARTEMENTS),
          f"{jours['departement'].nunique()} départements")
    noter("Niveaux compris entre 1 et 4", bool(jours["niveau"].between(1, 4).all()),
          f"valeurs : {sorted(jours['niveau'].unique().tolist())}")
    noter("Un seul niveau par département et par jour", not jours.duplicated(["departement", "jour"]).any(),
          f"{int(jours.duplicated(['departement', 'jour']).sum())} doublon(s)")
    manquants = 0
    for (_, _), g in jours.groupby(["departement", "annee"]):
        manquants += int((g["jour"].max() - g["jour"].min()).days + 1 - len(g))
    noter("Aucun jour manquant dans les saisons", manquants == 0, f"{manquants} jour(s) manquant(s)")

    # --- Incendies (BDIFF)
    noter("Code INSEE renseigné pour tous les incendies", bool(feux["code_insee"].notna().all()),
          f"{int(feux['code_insee'].isna().sum())} manquant(s) sur {len(feux)}")
    noter("Surfaces parcourues positives ou nulles", bool((feux["surface_ha"].dropna() >= 0).all()),
          f"{int((feux['surface_ha'] < 0).sum())} négative(s)")
    noter("Un incendie par identifiant", not feux["id"].duplicated().any(),
          f"{int(feux['id'].duplicated().sum())} doublon(s)")

    # --- Fusion
    couverts = feux[feux["annee"].isin(config.ANNEES_MDF)]
    # Contrôle indépendant de la jointure : un feu est « hors saison » si et seulement si son jour n'est pas couvert.
    couverts_cles = set(zip(jours["departement"], jours["jour"].dt.strftime("%Y-%m-%d")))
    attendu = pd.Series([(d, j) in couverts_cles for d, j in zip(couverts["departement"], couverts["date"])],
                        index=couverts.index)
    noter("Un feu est en saison si et seulement si son jour est couvert par la Météo des forêts",
          bool((attendu == couverts["en_saison"]).all()),
          f"{int((attendu != couverts['en_saison']).sum())} écart(s) sur {len(couverts)} feux")
    publie = jours[jours["bdiff_publiee"]]
    en_saison = int(feux[feux["annee"].isin(config.COUCHES_BDIFF) & feux["en_saison"]].shape[0])
    noter("Les feux en saison se retrouvent tous dans les jours × départements",
          int(publie["nb_feux"].sum()) == en_saison, f"{int(publie['nb_feux'].sum())} feux contre {en_saison}")

    rapport["controles"] = controles
    echecs = [c for c in controles if not c["ok"]]
    journal(f"  {len(controles) - len(echecs)}/{len(controles)} contrôles réussis")
    for c in echecs:
        journal(f"  ÉCHEC : {c['controle']} ({c['detail']})")
    return controles

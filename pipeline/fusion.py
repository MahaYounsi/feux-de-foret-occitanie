
import pandas as pd

from pipeline import config


def fusionner(feux, jours, rapport):
    jours = jours.copy()
    feux = feux.copy()
    feux["jour"] = pd.to_datetime(feux["date"])

    # Chaque feu reçoit le niveau J+1 publié la veille de son jour local de première alerte.
    feux = feux.merge(jours[["departement", "jour", "niveau"]], on=["departement", "jour"], how="left")
    feux["en_saison"] = feux["niveau"].notna()

    # Chaque jour-département reçoit son nombre de feux et la surface parcourue.
    par_jour = feux.groupby(["departement", "jour"]).agg(nb_feux=("id", "size"), surface_ha=("surface_ha", "sum"))
    jours = jours.merge(par_jour.reset_index(), on=["departement", "jour"], how="left")
    annees_bdiff = list(config.COUCHES_BDIFF)
    publie = jours["annee"].isin(annees_bdiff)
    # Saison sans BDIFF publiée (2026) : le nombre de feux est inconnu, pas nul.
    jours.loc[publie, "nb_feux"] = jours.loc[publie, "nb_feux"].fillna(0)
    jours.loc[publie, "surface_ha"] = jours.loc[publie, "surface_ha"].fillna(0)
    jours["bdiff_publiee"] = publie

    saison = feux[feux["annee"].isin(config.ANNEES_MDF)]
    rapport["fusion"] = {
        "feux_des_annees_couvertes": int(len(saison)),
        "feux_apparies_a_un_niveau": int(saison["en_saison"].sum()),
        "feux_hors_saison": int((~saison["en_saison"]).sum()),
        "feux_hors_saison_par_mois": saison.loc[~saison["en_saison"], "mois"].value_counts().sort_index().to_dict(),
        "jours_departements": int(len(jours)),
        "jours_departements_avec_bdiff": int(publie.sum()),
    }
    feux["jour"] = feux["jour"].dt.strftime("%Y-%m-%d")
    return feux.drop(columns="jour"), jours

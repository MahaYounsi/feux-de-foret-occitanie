
import pathlib

RACINE = pathlib.Path(__file__).resolve().parents[1]
DOSSIER_BRUT = RACINE / "data" / "raw"      # sources telles que téléchargées (non versionnées)
DOSSIER_PROPRE = RACINE / "data" / "clean"  # couche nettoyée et fusionnée, lue par l'application

# BDIFF : couches Géorisques publiées sur ArcGIS Online, une par année.
ARCGIS = "https://services.arcgis.com/d3voDfTFbHOCRwVR/ArcGIS/rest/services"
COUCHES_BDIFF = {
    2022: "G%C3%A9orisques___Les_feux_de_For%C3%AAt__2022_/FeatureServer/9",
    2023: "G%C3%A9orisques___Les_feux_de_For%C3%AAt__2023_/FeatureServer/17",
    2024: "G%C3%A9orisques___Les_feux_de_For%C3%AAt__2024_/FeatureServer/16",
    2025: "G%C3%A9orisques___Les_feux_de_For%C3%AAt__2025_/FeatureServer/13",
}
CHAMPS_BDIFF = ["OBJECTID", "Annee", "Numero", "Departement", "Code_INSEE", "Nom_de_la_commune",
                "Date_de_premiere_alerte", "Surface_parcourue", "Surface_foret", "Nature",
                "SurfaceFeuArriveeSecour"]

# Météo des forêts : archives des bulletins quotidiens, un fichier par année.
MDF = "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/BULLETIN/MDF/mdf_{annee}.csv.gz"
ANNEES_MDF = [2024, 2025, 2026]

DEPARTEMENTS = {
    "09": "Ariège", "11": "Aude", "12": "Aveyron", "30": "Gard", "31": "Haute-Garonne",
    "32": "Gers", "34": "Hérault", "46": "Lot", "48": "Lozère", "65": "Hautes-Pyrénées",
    "66": "Pyrénées-Orientales", "81": "Tarn", "82": "Tarn-et-Garonne",
}
GROUPE_COMPARAISON = ["09", "12", "32", "46", "81", "82"]   # D-016 : départements intérieurs, sans le 65
MEDITERRANEENS = ["11", "30", "34", "48", "66"]              # régime de feux méditerranéen (pas la côte)


def groupe(departement):
    if departement == "31":
        return "Haute-Garonne"
    if departement in GROUPE_COMPARAISON:
        return "Groupe de comparaison"
    if departement in MEDITERRANEENS:
        return "Méditerranéen"
    return "Écarté (65)"


USER_AGENT = "projet-etudiant-feux-de-foret"

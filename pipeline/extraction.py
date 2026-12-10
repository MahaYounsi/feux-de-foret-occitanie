
import json
import urllib.parse
import urllib.request

from pipeline import config


def lire_url(url):
    requete = urllib.request.Request(url, headers={"User-Agent": config.USER_AGENT})
    with urllib.request.urlopen(requete, timeout=120) as reponse:
        return reponse.read()


def extraire_bdiff(annee, couche):
    """Tous les incendies d'Occitanie d'une année BDIFF, page par page (1 000 lignes par requête)."""
    liste = ",".join(f"'{d}'" for d in config.DEPARTEMENTS)
    lignes, decalage = [], 0
    while True:
        parametres = urllib.parse.urlencode({
            "where": f"Departement IN ({liste})", "outFields": ",".join(config.CHAMPS_BDIFF),
            "returnGeometry": "false", "orderByFields": "OBJECTID",
            "resultOffset": decalage, "resultRecordCount": 1000, "f": "json",
        })
        reponse = json.loads(lire_url(f"{config.ARCGIS}/{couche}/query?{parametres}"))
        if "error" in reponse:
            raise RuntimeError(f"BDIFF {annee} : {reponse['error']}")
        lot = [f["attributes"] for f in reponse.get("features", [])]
        lignes.extend(lot)
        if not reponse.get("exceededTransferLimit") or not lot:
            return lignes
        decalage += len(lot)


def extraire(forcer=False, journal=print):
    """Télécharge ce qui manque dans data/raw/ (tout, si forcer=True). Renvoie la liste des fichiers."""
    config.DOSSIER_BRUT.mkdir(parents=True, exist_ok=True)
    fichiers = []
    for annee, couche in config.COUCHES_BDIFF.items():
        chemin = config.DOSSIER_BRUT / f"bdiff_{annee}.json"
        if forcer or not chemin.exists():
            lignes = extraire_bdiff(annee, couche)
            chemin.write_text(json.dumps(lignes, ensure_ascii=False), encoding="utf-8")
            journal(f"  BDIFF {annee} : {len(lignes)} incendies téléchargés")
        else:
            journal(f"  BDIFF {annee} : déjà présent")
        fichiers.append(chemin)
    for annee in config.ANNEES_MDF:
        chemin = config.DOSSIER_BRUT / f"mdf_{annee}.csv.gz"
        if forcer or not chemin.exists():
            chemin.write_bytes(lire_url(config.MDF.format(annee=annee)))
            journal(f"  Météo des forêts {annee} : téléchargé")
        else:
            journal(f"  Météo des forêts {annee} : déjà présent")
        fichiers.append(chemin)
    return fichiers

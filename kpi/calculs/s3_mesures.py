"""Calculs de la séance 3 (référence, bruit, seuil d'alerte, comparabilité).

Lit directement les sources publiques (BDIFF, couches Géorisques 2022 à 2025 ;
archives de la Météo des forêts 2024 à 2026) et écrit les résultats dans
kpi/calculs/resultats_s3.md. Règles de la section 4 de kpi/01_diagnostic_objectifs.md :
date d'un feu = jour local de Date_de_premiere_alerte ; niveau d'un jour D =
niveau_j1 de l'émission du jour D-1 ; un département × un jour.

Lancement, depuis la racine du dépôt (bibliothèque standard uniquement) :
    python kpi/calculs/s3_mesures.py

Contenu :
1. O1 (fiche Maha) : part des départs de feu partis dans une commune déjà
   touchée l'année précédente, par année ; bruit d'une année sur l'autre.
2. O1, garde-fou : surface médiane parcourue hors de ces communes.
3. O1, KPI secondaire : taux de répétition des communes.
4. Comparabilité pour le plan d'attribution : 31, départements intérieurs,
   départements méditerranéens, sur la BDIFF 2022-2025 et la Météo des forêts
   2024-2026.
"""

import csv
import datetime as dt
import gzip
import io
import json
import pathlib
import statistics
import urllib.parse
import urllib.request
from collections import Counter

RACINE = pathlib.Path(__file__).resolve().parents[2]
SORTIE = pathlib.Path(__file__).resolve().parent / "resultats_s3.md"

ARCGIS = "https://services.arcgis.com/d3voDfTFbHOCRwVR/ArcGIS/rest/services"
COUCHES_BDIFF = {
    2022: "G%C3%A9orisques___Les_feux_de_For%C3%AAt__2022_/FeatureServer/9",
    2023: "G%C3%A9orisques___Les_feux_de_For%C3%AAt__2023_/FeatureServer/17",
    2024: "G%C3%A9orisques___Les_feux_de_For%C3%AAt__2024_/FeatureServer/16",
    2025: "G%C3%A9orisques___Les_feux_de_For%C3%AAt__2025_/FeatureServer/13",
}
MDF = "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/BULLETIN/MDF/mdf_{annee}.csv.gz"

INTERIEURS = ["09", "12", "32", "46", "65", "81", "82"]
MEDITERRANEENS = ["11", "30", "34", "48", "66"]
GROUPES = {"Haute-Garonne (31)": ["31"], "Départements intérieurs": INTERIEURS,
           "Départements méditerranéens": MEDITERRANEENS,
           "Occitanie": ["31"] + INTERIEURS + MEDITERRANEENS}
ANNEES = [2022, 2023, 2024, 2025]
MARS_SEPT = range(3, 10)   # période de l'objectif O1 (1er mars - 30 septembre)
JUIN_SEPT = range(6, 10)   # saison de la Météo des forêts, à mois équivalents


def lire_url(url):
    requete = urllib.request.Request(url, headers={"User-Agent": "projet-etudiant-feux"})
    with urllib.request.urlopen(requete, timeout=120) as reponse:
        return reponse.read()


def dernier_dimanche(annee, mois):
    jour = dt.date(annee, mois + 1, 1) - dt.timedelta(days=1)
    return jour - dt.timedelta(days=(jour.weekday() + 1) % 7)


def heure_locale(utc):
    """Heure de Paris : UTC+2 du dernier dimanche de mars au dernier dimanche d'octobre (1 h UTC), sinon UTC+1."""
    debut = dt.datetime.combine(dernier_dimanche(utc.year, 3), dt.time(1))
    fin = dt.datetime.combine(dernier_dimanche(utc.year, 10), dt.time(1))
    return utc + dt.timedelta(hours=2 if debut <= utc < fin else 1)


def lire_feux():
    """Incendies BDIFF d'Occitanie, 2022 à 2025 : année, département, commune, date locale, mois, surface."""
    occitanie = ",".join(f"'{d}'" for d in GROUPES["Occitanie"])
    feux = []
    for annee, couche in COUCHES_BDIFF.items():
        decalage = 0
        while True:
            parametres = urllib.parse.urlencode({
                "where": f"Departement IN ({occitanie})",
                "outFields": "Departement,Code_INSEE,Date_de_premiere_alerte,Surface_parcourue",
                "returnGeometry": "false", "orderByFields": "OBJECTID",
                "resultOffset": decalage, "resultRecordCount": 1000, "f": "json",
            })
            reponse = json.loads(lire_url(f"{ARCGIS}/{couche}/query?{parametres}"))
            lot = [f["attributes"] for f in reponse.get("features", [])]
            for a in lot:
                if a["Date_de_premiere_alerte"] is None:
                    continue
                local = heure_locale(dt.datetime(1970, 1, 1) + dt.timedelta(milliseconds=a["Date_de_premiere_alerte"]))
                feux.append({"annee": annee, "departement": a["Departement"], "code_insee": a["Code_INSEE"],
                             "date_locale": local.date().isoformat(), "mois": local.month,
                             "surface_parcourue": a["Surface_parcourue"]})
            if not reponse.get("exceededTransferLimit") or not lot:
                break
            decalage += len(lot)
    return feux


def lire_niveaux():
    """Niveau J+1 de la Météo des forêts par (département, jour prévu), Occitanie, 2024 à 2026."""
    niveaux = {}
    for annee in (2024, 2025, 2026):
        texte = gzip.decompress(lire_url(MDF.format(annee=annee))).decode("utf-8")
        entete = texte.splitlines()[0]
        separateur = ";" if entete.count(";") > entete.count(",") else ","
        for ligne in csv.DictReader(io.StringIO(texte), delimiter=separateur):
            departement = ligne["num_dep"].strip().zfill(2)
            if departement in GROUPES["Occitanie"]:
                jour = dt.date.fromisoformat(ligne["date"][:10]) + dt.timedelta(days=1)
                niveaux[(departement, jour.isoformat())] = int(ligne["niveau_j1"])
    return niveaux


def pct(a, b):
    return f"{100 * a / b:.0f} %" if b else "non calculable"


def part(a, b):
    return 100 * a / b if b else None


def o1_par_annee(feux, departements, regle_min=1, mois=MARS_SEPT):
    """Pour chaque année Y : feux de Y (mois retenus) dans les communes touchées au moins regle_min fois en Y-1."""
    resultats = {}
    for annee in ANNEES[1:]:
        touchees = Counter(x["code_insee"] for x in feux if x["annee"] == annee - 1 and x["departement"] in departements)
        secteurs = {c for c, n in touchees.items() if n >= regle_min}
        cible = [x for x in feux if x["annee"] == annee and x["departement"] in departements and x["mois"] in mois]
        dans = [x for x in cible if x["code_insee"] in secteurs]
        hors = [x for x in cible if x["code_insee"] not in secteurs]
        resultats[annee] = {"secteurs": len(secteurs), "feux": len(cible), "dans": len(dans), "hors": hors, "dans_l": dans}
    return resultats


def mediane_surface(liste):
    valeurs = [x["surface_parcourue"] for x in liste if x["surface_parcourue"] is not None]
    return statistics.median(valeurs) if valeurs else None


def main():
    feux = lire_feux()
    niveaux = lire_niveaux()
    L = []
    L.append("# Résultats des calculs de la séance 3\n")
    L.append(f"Généré par `kpi/calculs/s3_mesures.py` le {dt.date.today().isoformat()}, à partir des sources publiques "
             f"(BDIFF 2022-2025 : {len(feux)} incendies ; Météo des forêts 2024-2026 : {len(niveaux)} jours × département ; "
             "13 départements d'Occitanie). Ne pas modifier à la main : relancer le script.\n")

    # Volume
    L.append("## 0. Volume : départs de feu par année\n")
    L.append("| Territoire | " + " | ".join(f"{a} (année)" for a in ANNEES) + " | " + " | ".join(f"{a} (mars-sept.)" for a in ANNEES) + " |")
    L.append("|---" * (1 + 2 * len(ANNEES)) + "|")
    for nom, deps in GROUPES.items():
        an = [sum(1 for x in feux if x["annee"] == a and x["departement"] in deps) for a in ANNEES]
        ms = [sum(1 for x in feux if x["annee"] == a and x["departement"] in deps and x["mois"] in MARS_SEPT) for a in ANNEES]
        L.append(f"| {nom} | " + " | ".join(map(str, an)) + " | " + " | ".join(map(str, ms)) + " |")
    L.append("")

    # 1. O1
    L.append("## 1. O1 : part des départs de feu (mars-sept.) partis dans une commune touchée l'année précédente\n")
    for regle in (1, 2):
        L.append(f"**Règle R : commune touchée au moins {regle} fois l'année précédente.**\n")
        L.append("| Territoire | " + " | ".join(str(a) for a in ANNEES[1:]) + " | Variations d'une année sur l'autre | Plus forte variation |")
        L.append("|---" * (len(ANNEES) + 2) + "|")
        for nom, deps in GROUPES.items():
            r = o1_par_annee(feux, deps, regle)
            valeurs = [part(r[a]["dans"], r[a]["feux"]) for a in ANNEES[1:]]
            cellules = [f"{pct(r[a]['dans'], r[a]['feux'])} ({r[a]['dans']}/{r[a]['feux']}, {r[a]['secteurs']} communes)" for a in ANNEES[1:]]
            if all(v is not None for v in valeurs):
                diffs = [valeurs[i + 1] - valeurs[i] for i in range(len(valeurs) - 1)]
                var = ", ".join(f"{d:+.0f} pts" for d in diffs)
                maxi = f"{max(abs(d) for d in diffs):.0f} pts"
            else:
                var, maxi = "non calculable", "non calculable"
            L.append(f"| {nom} | " + " | ".join(cellules) + f" | {var} | {maxi} |")
        L.append("")

    # 2. Garde-fou
    L.append("## 2. O1, garde-fou : surface médiane parcourue (mars-sept.), hors et dans les communes touchées l'année précédente\n")
    L.append("Unité : celle du champ `Surface_parcourue` (m², à confirmer dans la documentation BDIFF).\n")
    L.append("| Territoire | " + " | ".join(f"{a} hors / dans" for a in ANNEES[1:]) + " |")
    L.append("|---" * len(ANNEES) + "|")
    for nom, deps in GROUPES.items():
        r = o1_par_annee(feux, deps, 1)
        cellules = []
        for a in ANNEES[1:]:
            h, d = mediane_surface(r[a]["hors"]), mediane_surface(r[a]["dans_l"])
            cellules.append(f"{h:.0f} ({len(r[a]['hors'])} feux) / {d:.0f} ({r[a]['dans']} feux)" if h is not None and d is not None
                            else f"{'—' if h is None else f'{h:.0f}'} / {'—' if d is None else f'{d:.0f}'}")
        L.append(f"| {nom} | " + " | ".join(cellules) + " |")
    L.append("")

    # 3. Taux de répétition
    L.append("## 3. O1, KPI secondaire : taux de répétition des communes (toute l'année)\n")
    L.append("| Territoire | " + " | ".join(f"{a - 1} → {a}" for a in ANNEES[1:]) + " |")
    L.append("|---" * len(ANNEES) + "|")
    for nom, deps in GROUPES.items():
        cellules = []
        for a in ANNEES[1:]:
            avant = {x["code_insee"] for x in feux if x["annee"] == a - 1 and x["departement"] in deps}
            apres = {x["code_insee"] for x in feux if x["annee"] == a and x["departement"] in deps}
            cellules.append(f"{pct(len(avant & apres), len(avant))} ({len(avant & apres)}/{len(avant)})")
        L.append(f"| {nom} | " + " | ".join(cellules) + " |")
    L.append("")

    # 4. Comparabilité
    L.append("## 4. Comparabilité pour le plan d'attribution\n")
    L.append("### 4.1 Départs de feu de juin à septembre (mois équivalents), BDIFF\n")
    L.append("| Territoire | " + " | ".join(map(str, ANNEES)) + " | Variations d'une année sur l'autre |")
    L.append("|---" * (len(ANNEES) + 2) + "|")
    for nom, deps in GROUPES.items():
        n = [sum(1 for x in feux if x["annee"] == a and x["departement"] in deps and x["mois"] in JUIN_SEPT) for a in ANNEES]
        var = ", ".join(f"{100 * (n[i + 1] - n[i]) / n[i]:+.0f} %" if n[i] else "n.c." for i in range(len(n) - 1))
        L.append(f"| {nom} | " + " | ".join(map(str, n)) + f" | {var} |")
    L.append("")

    L.append("### 4.2 Jours de niveau 3 ou plus (J+1), moyenne par département et par saison, Météo des forêts\n")
    L.append("| Territoire | 2024 | 2025 | 2026 |")
    L.append("|---|---|---|---|")
    for nom, deps in GROUPES.items():
        cellules = []
        for a in (2024, 2025, 2026):
            n = sum(1 for (d, j), v in niveaux.items() if d in deps and j.startswith(str(a)) and v >= 3)
            cellules.append(f"{n / len(deps):.1f}")
        L.append(f"| {nom} | " + " | ".join(cellules) + " |")
    L.append("")

    L.append("### 4.3 Part des départs de feu en saison partis un jour de niveau inférieur à 3 (indicateur de O2)\n")
    L.append("| Territoire | 2024 | 2025 | Variation |")
    L.append("|---|---|---|---|")
    for nom, deps in GROUPES.items():
        vals, cellules = [], []
        for a in (2024, 2025):
            apparies = [niveaux[(x["departement"], x["date_locale"])] for x in feux
                        if x["annee"] == a and x["departement"] in deps and (x["departement"], x["date_locale"]) in niveaux]
            sous = sum(1 for v in apparies if v < 3)
            vals.append(part(sous, len(apparies)))
            cellules.append(f"{pct(sous, len(apparies))} ({sous}/{len(apparies)})")
        var = f"{vals[1] - vals[0]:+.0f} pts" if None not in vals else "non calculable"
        L.append(f"| {nom} | " + " | ".join(cellules) + f" | {var} |")
    L.append("")

    L.append("### 4.4 Détail par département (choix du groupe de comparaison)\n")
    L.append("| Département | Feux juin-sept. 2022 / 2023 / 2024 / 2025 | Jours de niveau ≥ 3 (J+1) 2024 / 2025 / 2026 | Jours de niveau ≥ 2 (J+1) 2024 / 2025 / 2026 |")
    L.append("|---|---|---|---|")
    for d in ["31"] + INTERIEURS + MEDITERRANEENS:
        f = [sum(1 for x in feux if x["departement"] == d and x["annee"] == a and x["mois"] in JUIN_SEPT) for a in ANNEES]
        j3 = [sum(1 for (dd, j), v in niveaux.items() if dd == d and j.startswith(str(a)) and v >= 3) for a in (2024, 2025, 2026)]
        j2 = [sum(1 for (dd, j), v in niveaux.items() if dd == d and j.startswith(str(a)) and v >= 2) for a in (2024, 2025, 2026)]
        L.append(f"| {d} | " + " / ".join(map(str, f)) + " | " + " / ".join(map(str, j3)) + " | " + " / ".join(map(str, j2)) + " |")
    L.append("")

    SORTIE.write_text("\n".join(L), encoding="utf-8")
    print(f"-> {SORTIE.relative_to(RACINE)}")


if __name__ == "__main__":
    main()

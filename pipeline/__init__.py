
import datetime as dt
import json

from pipeline import config


def executer(forcer=False, journal=print):
    from pipeline import controles, extraction, fusion, nettoyage

    rapport = {"genere_le": dt.datetime.now().strftime("%Y-%m-%d %H:%M")}
    journal("1/4 Extraction des sources")
    extraction.extraire(forcer=forcer, journal=journal)
    journal("2/4 Nettoyage")
    feux = nettoyage.nettoyer_feux(rapport)
    jours = nettoyage.nettoyer_niveaux(rapport)
    journal(f"  {len(feux)} incendies, {len(jours)} jours-départements")
    journal("3/4 Fusion")
    feux, jours = fusion.fusionner(feux, jours, rapport)
    journal("4/4 Contrôles qualité")
    controles.verifier(feux, jours, rapport, journal=journal)

    config.DOSSIER_PROPRE.mkdir(parents=True, exist_ok=True)
    feux.to_csv(config.DOSSIER_PROPRE / "feux.csv", index=False)
    jours.assign(jour=jours["jour"].dt.strftime("%Y-%m-%d")).to_csv(config.DOSSIER_PROPRE / "jours.csv", index=False)
    (config.DOSSIER_PROPRE / "qualite.json").write_text(
        json.dumps(rapport, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    journal(f"  -> {config.DOSSIER_PROPRE.relative_to(config.RACINE)} : feux.csv, jours.csv, qualite.json")
    return rapport

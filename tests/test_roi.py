
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from app import kpi, roi  # noqa: E402

P = {"jours_an": 10, "feux_par_jour": 0.1, "surface_ha": 2.0, "valeur_ha": 1_000, "efficacite": 0.5,
     "cout_jour": 100, "cout_initial": 500, "cout_recurrent": 100}


def test_formules_a_la_main():
    # feux évités = 10 × 0,1 × 0,5 = 0,5 par an ; bénéfice = 0,5 × 2 ha × 1 000 = 1 000 € ; coût annuel = 10 × 100 + 100 = 1 100 €
    assert roi.feux_evites_par_an(P) == pytest.approx(0.5)
    assert roi.benefice_annuel(P) == pytest.approx(1_000)
    assert roi.cout_annuel(P) == pytest.approx(1_100)
    r = roi.calculer(P, horizon=3)
    assert r["couts"] == pytest.approx(500 + 3 * 1_100) and r["benefices"] == pytest.approx(3_000)
    assert r["roi"] == pytest.approx((3_000 - 3_800) / 3_800)
    assert list(r["echeancier"]["cumul"].round(0)) == [-500, -600, -700, -800]
    assert r["delai_retour"] is None


def test_delai_de_retour_et_facteur_de_bascule():
    riche = {**P, "valeur_ha": 10_000}                         # bénéfice annuel 10 000 € pour 1 100 € de coût
    assert roi.calculer(riche)["delai_retour"] == 1
    k = roi.facteur_de_bascule(P, "efficacite")                # ROI nul quand le bénéfice égale le coût total
    assert roi.roi({**P, "efficacite": P["efficacite"] * k}) == pytest.approx(0, abs=1e-6)
    assert roi.facteur_de_bascule(P, "jours_an") is None or roi.facteur_de_bascule(P, "jours_an") > 0


def test_hypothese_critique_est_une_hypothese():
    table = roi.sensibilite(P)
    crit = roi.hypothese_critique(table)
    assert crit["statut"] == roi.HYPOTHESE


def test_roi_sur_la_couche_nettoyee():
    feux, jours, _ = kpi.charger()
    d = roi.donnees(feux, jours)
    assert d["jours_par_saison"] == {2024: 15, 2025: 41, 2026: 70}
    assert (d["feux_niveau_2"], d["jours_dep_niveau_2"]) == (12, 218)
    sc = roi.scenarios_parametres(d)
    res = {n: roi.calculer(p) for n, p in sc.items()}
    assert res["Prudent"]["roi"] < res["Central"]["roi"] < res["Optimiste"]["roi"]
    assert res["Central"]["roi"] < 0 < res["Optimiste"]["roi"]
    assert roi.plafond_benefice_annuel(d) > res["Central"]["couts"] / roi.HORIZON       # le plafond dépasse le coût annuel
    assert "ne se rentabilise que si" in roi.phrase_de_synthese(sc["Central"])

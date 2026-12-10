

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from app import kpi  # noqa: E402

HG, GROUPE, OCC = kpi.HG, kpi.GROUPE, kpi.OCCITANIE


@pytest.fixture(scope="module")
def data():
    return kpi.charger()


def test_effectifs_de_depart(data):
    feux, jours, qualite = data
    assert len(jours) == 4823                                   # 13 départements, 3 saisons
    assert len(kpi.feux_en_saison(feux, OCC)) == 557            # feux en saison, 2024-2025
    assert kpi.part_hors_saison(feux) == (328, 885)
    assert all(c["ok"] for c in qualite["controles"])           # contrôles qualité de la pipeline


def test_kpi_principal_references_du_groupe(data):
    feux, _, _ = data
    g = kpi.part_feux_sous_seuil(feux, GROUPE, 3)
    assert (g["sous"], g["total"]) == (28, 39)                  # 72 % : référence de lecture (D-019)
    assert round(100 * g["part"]) == 72
    hg = kpi.part_feux_sous_seuil(feux, HG, 3)
    assert (hg["sous"], hg["total"], hg["lisible"]) == (2, 4, False)   # sous le seuil plancher
    o = kpi.part_feux_sous_seuil(feux, OCC, 3)
    assert (o["sous"], o["total"]) == (315, 557)                # 57 % : contexte
    assert kpi.part_feux_sous_seuil(feux, OCC, 2)["sous"] == 59


def test_ecart_au_seuil_3_sur_les_memes_feux(data):
    feux, _, _ = data
    assert kpi.ecart_au_seuil_reference(feux, GROUPE, 3) == 0
    assert kpi.ecart_au_seuil_reference(feux, OCC, 2) == pytest.approx(100 * (59 - 315) / 557)
    assert kpi.ecart_au_seuil_reference(feux, GROUPE, 4) > 0    # relever le seuil laisse partir plus de feux


def test_kpi_secondaire_jours_de_renfort(data):
    _, jours, _ = data
    assert kpi.jours_renfort_par_saison(jours, HG, 3).to_dict() == {2024: 1, 2025: 10, 2026: 35}
    assert kpi.jours_renfort_par_saison(jours, HG, 2).to_dict() == {2024: 16, 2025: 51, 2026: 105}
    assert kpi.jours_renfort_par_saison(jours, HG, 4).to_dict() == {2024: 0, 2025: 0, 2026: 4}
    par_dep = kpi.jours_renfort_par_departement(jours, GROUPE, 3).round(1).to_dict()
    assert par_dep == {2024: 0.2, 2025: 4.5, 2026: 22.2}        # fiche de Samy, D-016
    occ = kpi.jours_renfort_par_saison(jours, OCC, 3)
    assert int(occ.loc[[2024, 2025]].sum()) == 254              # objectif de Soukaina


def test_groupe_de_comparaison_sans_le_65(data):
    _, jours, _ = data
    assert set(kpi.filtrer(jours, GROUPE)["departement"]) == {"09", "12", "32", "46", "81", "82"}
    assert kpi.nb_departements(jours, OCC) == 13


def test_recommandation_selon_le_budget(data):
    _, jours, _ = data
    assert kpi.budget_necessaire(jours, 3) == (35, 2026)
    assert kpi.recommander(jours, None) is None
    assert kpi.recommander(jours, 110) == 2                     # 105 jours au seuil 2 en 2026
    assert kpi.recommander(jours, 40) == 3
    assert kpi.recommander(jours, 5) == 4
    assert kpi.recommander(jours, 2) is None                    # même le seuil 4 coûte 4 jours en 2026

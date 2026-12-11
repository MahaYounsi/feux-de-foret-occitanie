"""Application Streamlit : à partir de quel niveau de la Météo des forêts renforcer le dispositif en 2027 ?

Lancement, depuis la racine du dépôt :
    python -m pipeline            (prépare data/clean, une seule fois)
    streamlit run app/app.py
"""

import pathlib
import sys

import altair as alt
import pandas as pd
import streamlit as st

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from app import kpi, roi  # noqa: E402

st.set_page_config(page_title="Feux de forêt · SDIS 31", page_icon="🔥", layout="wide")

# Palette validée : bleu, orange, aqua. Saisons : rampe bleue ordinale.
BLEU, ORANGE, AQUA, ROUGE = "#257de0", "#f47230", "#00b894", "#c0392b"
COULEUR = {kpi.HG: BLEU, kpi.GROUPE: ORANGE, kpi.OCCITANIE: AQUA}
COURT = {kpi.HG: "Haute-Garonne", kpi.GROUPE: "Groupe de comparaison", kpi.OCCITANIE: "Occitanie"}
SAISONS = {"2024": "#84b9f3", "2025": "#257de0", "2026": "#0e3d7e"}
MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
NIVEAUX = {1: "1 faible", 2: "2 modéré", 3: "3 élevé", 4: "4 très élevé"}


@st.cache_data
def donnees():
    return kpi.charger()


try:
    feux, jours, qualite = donnees()
except FileNotFoundError:
    st.error("Données introuvables. Lancez d'abord : `python -m pipeline`")
    st.stop()


try:
    TEXTE = "#e6e6e6" if st.context.theme.type == "dark" else "#444"
except Exception:  # anciennes versions de Streamlit
    TEXTE = "#444"
NB_HG = kpi.part_feux_sous_seuil(feux, kpi.HG, kpi.SEUIL_REFERENCE)["total"]
NB_GROUPE = kpi.part_feux_sous_seuil(feux, kpi.GROUPE, kpi.SEUIL_REFERENCE)["total"]


def pct(x, d=0):
    return "n.c." if x is None else f"{100 * x:.{d}f} %".replace(".", ",")


def pts(x):
    if x is None:
        return "n.c."
    if round(x) == 0:
        return "0 point"
    return f"{x:+.0f} points".replace("-", "−")


def dec(x):
    return f"{x:.1f}".replace(".", ",")


def jr(serie, annee):
    return int(serie.get(annee, 0))


# ------------------------------------------------------------------ barre latérale
st.sidebar.header("Réglages")
seuil = st.sidebar.selectbox("Seuil de renfort (niveau ≥)", kpi.SEUILS, index=1,
                             help="Un jour est « de renfort » si le niveau prévu la veille est ≥ au seuil. Seuil d'essai du groupe : 3.")
territoire = st.sidebar.radio("Territoire du KPI principal", list(kpi.TERRITOIRES), index=1, format_func=lambda t: COURT[t],
                              help="Groupe de comparaison : 09, 12, 32, 46, 81, 82. "
                                   f"La Haute-Garonne n'a que {NB_HG} feux en saison : sa valeur seule n'est pas lisible.")
budget = st.sidebar.number_input("Budget : jours de renfort par saison (31)", min_value=0, value=None, step=1,
                                 placeholder="à demander au SDIS 31",
                                 help="Absent de nos sources (D-006).")

# ------------------------------------------------------------------ en-tête
st.title("Feux de forêt · SDIS 31")
st.markdown("**À partir de quel niveau de la Météo des forêts renforcer le dispositif en 2027, sans pouvoir renforcer tout l'été ?**")

onglets = st.tabs(["Objectif", "Les 2 KPI", "Résultats", "Recommandation", "Données"])

# valeurs partagées
ref = kpi.part_feux_sous_seuil(feux, kpi.GROUPE, seuil)
hg = kpi.part_feux_sous_seuil(feux, kpi.HG, seuil)
sel = kpi.part_feux_sous_seuil(feux, territoire, seuil)
j_hg = kpi.jours_renfort_par_saison(jours, kpi.HG, seuil)
hors, total_hs = kpi.part_hors_saison(feux)
scen = kpi.scenarios(feux, jours)


def courbe_compromis():
    d = pd.DataFrame([{"seuil": n, "jours": kpi.budget_necessaire(jours, n)[0],
                       "part": kpi.part_feux_sous_seuil(feux, kpi.GROUPE, n)["part"], "etiquette": f"Seuil {n}"}
                      for n in kpi.SEUILS])
    base = alt.Chart(d).encode(
        x=alt.X("jours:Q", title="Jours de renfort dans le 31 (saison 2026)"),
        y=alt.Y("part:Q", title="Feux du groupe sans renfort", axis=alt.Axis(format="%"), scale=alt.Scale(domain=[0, 1.05])),
        tooltip=["etiquette", alt.Tooltip("jours:Q", title="Jours de renfort"), alt.Tooltip("part:Q", format=".0%", title="Feux sans renfort")])
    c = (base.mark_line(color=ORANGE).encode(order="seuil:Q") + base.mark_point(color=ORANGE, size=130, filled=True)
         + base.mark_text(align="left", dx=12, dy=-6, fontSize=12).encode(text="etiquette:N"))
    if budget:
        c += alt.Chart(pd.DataFrame({"x": [budget]})).mark_rule(strokeDash=[6, 4], color=ROUGE, size=2).encode(x="x:Q")
    return c.properties(height=300)


# ================================================================== 1. OBJECTIF
with onglets[0]:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Décision D2.** Fixer le niveau à partir duquel le SDIS 31 déclenche le renfort (patrouilles, guet) en 2027.")
        st.markdown("**Question G4.** Quelle part des départs de feu survient un jour où la règle ne prévoit aucun renfort ?")
    with c2:
        cible_budget = f"{budget} jours de renfort" if budget else "le budget de jours de renfort du SDIS"
        st.info("**Objectif.** D'ici le 30 septembre 2027, réduire la part des feux du 31 partis sous le seuil de renfort, "
                f"par rapport au seuil 3 (mêmes jours, mêmes feux), sans dépasser {cible_budget}.")
        st.caption("Cible chiffrée et budget : à fixer avec le SDIS.")
    k1, k2 = st.columns(2)
    with k1:
        with st.container(border=True):
            st.markdown("**KPI principal**  \nPart des feux partis un jour sous le seuil.  \n*Plus c'est bas, mieux c'est couvert.*")
    with k2:
        with st.container(border=True):
            st.markdown("**KPI secondaire**  \nJours de renfort, comparés au budget.  \n*Plus c'est bas, moins ça coûte.*")
    st.markdown("**Les deux vont en sens contraire :** baisser le seuil couvre plus de feux mais coûte plus de jours.")
    st.altair_chart(courbe_compromis(), width="stretch")
    st.caption("Chaque point est un seuil. Aucun n'est à la fois peu coûteux et bien couvrant : il faut arbitrer.")

# ================================================================== 2. KPI
with onglets[1]:
    st.caption(f"Exemples calculés pour le seuil {seuil} (barre latérale).")

    with st.container(border=True):
        st.markdown("### KPI principal · Part des feux partis sous le seuil")
        a, b = st.columns([3, 2])
        with a:
            st.markdown(f"**En clair.** Sur 100 feux, combien sont partis un jour où le niveau de la veille était inférieur à {seuil} ?")
            st.markdown(f"- **Numérateur :** feux en saison dont le niveau du jour est < {seuil}\n"
                        "- **Dénominateur :** feux en saison avec un niveau connu\n"
                        "- **Lecture :** plus c'est bas, mieux c'est couvert")
            st.markdown("**Précautions.** Compare toujours au seuil 3 sur les mêmes feux (le KPI baisse mécaniquement avec le seuil). "
                        f"Se lit sur le groupe de comparaison : le 31 n'a que {NB_HG} feux.")
        with b:
            st.metric(f"Groupe · seuil {seuil}", pct(ref["part"]), f"{ref['sous']} feux sur {ref['total']}", delta_color="off", delta_arrow="off")
            st.metric(f"Haute-Garonne · seuil {seuil}", pct(hg["part"]), f"{hg['sous']} feux sur {hg['total']} · non lisible", delta_color="off", delta_arrow="off")
        dg = scen[scen["territoire"] == kpi.GROUPE].copy()
        dg["etiquette"] = dg.apply(lambda r: f"{pct(r.part_sous_seuil)} ({r.feux_sous_seuil}/{r.feux})", axis=1)
        dg["choisi"] = dg["seuil"].map(lambda n: "seuil choisi" if n == seuil else "autres seuils")
        base = alt.Chart(dg).encode(x=alt.X("seuil:O", title="Seuil (niveau ≥)", axis=alt.Axis(labelAngle=0)),
                                    y=alt.Y("part_sous_seuil:Q", title="Feux sans renfort", axis=alt.Axis(format="%"), scale=alt.Scale(domain=[0, 1.15])),
                                    color=alt.Color("choisi:N", scale=alt.Scale(domain=["seuil choisi", "autres seuils"], range=[ORANGE, "#f9c0a0"]), legend=None),
                                    tooltip=["seuil", alt.Tooltip("part_sous_seuil:Q", format=".0%", title="Feux sans renfort")])
        st.altair_chart((base.mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4) + base.mark_text(dy=-6, fontSize=11).encode(text="etiquette:N", color=alt.value(TEXTE)))
                        .properties(title="Groupe de comparaison selon le seuil", height=240), width="stretch")

    with st.container(border=True):
        st.markdown("### KPI secondaire · Jours de renfort")
        a, b = st.columns([3, 2])
        with a:
            st.markdown(f"**En clair.** Combien de jours par saison le niveau atteint-il {seuil} ? C'est le coût du seuil, en jours.")
            st.markdown(f"- **Compte :** jours du 31 où le niveau est ≥ {seuil}\n"
                        "- **Comparaison :** au budget du SDIS (à demander)\n"
                        "- **Lecture :** plus c'est bas, moins ça coûte")
            st.markdown("**Précautions.** Trois saisons très différentes ; le bruit n'est pas estimable.")
        with b:
            st.metric(f"Haute-Garonne · seuil {seuil} · 2026", jr(j_hg, 2026), f"{jr(j_hg, 2024)} en 2024 · {jr(j_hg, 2025)} en 2025", delta_color="off", delta_arrow="off")
            if budget:
                e = jr(j_hg, 2026) - budget
                st.metric("Écart au budget · 2026", f"{e:+d} jours".replace("-", "−"), "dépasse" if e > 0 else "tient dans le budget",
                          delta_color="inverse" if e > 0 else "normal")
            else:
                st.caption("Budget non renseigné.")
        ds = j_hg.rename_axis("saison").reset_index()
        ds["Saison"] = ds["saison"].astype(str)
        base = alt.Chart(ds).encode(x=alt.X("Saison:N", title=None, axis=alt.Axis(labelAngle=0)), y=alt.Y("jours_renfort:Q", title="Jours de renfort"),
                                    color=alt.Color("Saison:N", scale=alt.Scale(domain=list(SAISONS), range=list(SAISONS.values())), legend=None),
                                    tooltip=["Saison", alt.Tooltip("jours_renfort:Q", title="Jours de renfort")])
        c = base.mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4) + base.mark_text(dy=-6, fontSize=11).encode(text="jours_renfort:Q", color=alt.value(TEXTE))
        if budget:
            c += alt.Chart(pd.DataFrame({"y": [budget]})).mark_rule(strokeDash=[6, 4], color=ROUGE, size=2).encode(y="y:Q")
        st.altair_chart(c.properties(title=f"Jours de renfort du 31 au seuil {seuil}", height=240), width="stretch")

    with st.expander("Glossaire"):
        st.markdown(
            "- **Niveau** : danger de la Météo des forêts, de 1 (faible) à 4 (très élevé), par département et par jour.\n"
            "- **J+1** : prévision publiée la veille. Le niveau du jour D est celui publié en D−1.\n"
            "- **Jour de renfort** : jour où le niveau est ≥ au seuil.\n"
            "- **Groupe de comparaison** : Ariège, Aveyron, Gers, Lot, Tarn, Tarn-et-Garonne.\n"
            "- **Seuil plancher** : nombre de feux sous lequel la valeur du 31 ne se lit pas seule.")

# ================================================================== 3. RÉSULTATS
with onglets[2]:
    ecart = kpi.ecart_au_seuil_reference(feux, territoire, seuil)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric(f"KPI principal · {COURT[territoire]}", pct(sel["part"]), f"{sel['sous']} feux sur {sel['total']}", delta_color="off", delta_arrow="off")
    m2.metric("Écart au seuil 3", pts(ecart), "mêmes feux", delta_color="off", delta_arrow="off")
    m3.metric("Jours de renfort · 31 · 2026", jr(j_hg, 2026), f"{jr(j_hg, 2025)} en 2025", delta_color="off", delta_arrow="off")
    if budget:
        e = jr(j_hg, 2026) - budget
        m4.metric("Budget (jours)", budget, f"{e:+d} jours vs 2026".replace("-", "−"), delta_color="inverse")
    else:
        m4.metric("Budget (jours)", "à demander", delta_color="off", delta_arrow="off")
    if not sel["lisible"]:
        st.warning(f"Seulement {sel['total']} feux : sous le seuil plancher de {kpi.SEUIL_PLANCHER}. Lisez le groupe de comparaison.")
    st.caption(f"Feux : {kpi.PERIODE} (BDIFF 2026 pas encore publiée). Jours de renfort : 2024-2026.")

    gauche, droite = st.columns(2)
    with gauche:
        d = scen.copy()
        d["Territoire"] = d["territoire"].map(COURT)
        d["etiquette"] = d.apply(lambda r: f"{pct(r.part_sous_seuil)} ({r.feux_sous_seuil}/{r.feux})", axis=1)
        d["Lisible"] = d["lisible"].map({True: "lisible", False: "sous le seuil plancher"})
        ordre = [COURT[t] for t in kpi.TERRITOIRES]
        base = alt.Chart(d).encode(
            x=alt.X("seuil:O", title="Seuil (niveau ≥)", axis=alt.Axis(labelAngle=0)),
            xOffset=alt.XOffset("Territoire:N", sort=ordre),
            y=alt.Y("part_sous_seuil:Q", title="Feux partis sans renfort", axis=alt.Axis(format="%"), scale=alt.Scale(domain=[0, 1.35])),
            color=alt.Color("Territoire:N", scale=alt.Scale(domain=ordre, range=[COULEUR[t] for t in kpi.TERRITOIRES]), sort=ordre,
                            legend=alt.Legend(orient="bottom", title=None)),
            opacity=alt.Opacity("Lisible:N", scale=alt.Scale(domain=["lisible", "sous le seuil plancher"], range=[1, 0.4]), legend=None),
            tooltip=["Territoire", "seuil", alt.Tooltip("part_sous_seuil:Q", format=".0%", title="Part sans renfort"),
                     alt.Tooltip("feux_sous_seuil:Q", title="Feux sans renfort"), alt.Tooltip("feux:Q", title="Feux"), "Lisible"])
        st.altair_chart((base.mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
                         + base.mark_text(dx=6, fontSize=10, angle=270, align="left", baseline="middle").encode(text="etiquette:N", opacity=alt.value(1)))
                        .properties(title="KPI principal : feux partis sans renfort", height=340), width="stretch")
        st.caption(f"Barre pâle : Haute-Garonne, {NB_HG} feux seulement.")
    with droite:
        sai = pd.concat([kpi.jours_renfort_par_saison(jours, kpi.HG, n).rename_axis("saison").reset_index().assign(seuil=n) for n in kpi.SEUILS])
        sai["Saison"] = sai["saison"].astype(str)
        base = alt.Chart(sai).encode(
            x=alt.X("seuil:O", title="Seuil (niveau ≥)", axis=alt.Axis(labelAngle=0)), xOffset=alt.XOffset("Saison:N"),
            y=alt.Y("jours_renfort:Q", title="Jours de renfort"),
            color=alt.Color("Saison:N", scale=alt.Scale(domain=list(SAISONS), range=list(SAISONS.values())), legend=alt.Legend(orient="bottom", title=None)),
            tooltip=["Saison", "seuil", alt.Tooltip("jours_renfort:Q", title="Jours de renfort")])
        c = base.mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4) + base.mark_text(dy=-6, fontSize=11).encode(text="jours_renfort:Q")
        if budget:
            c += alt.Chart(pd.DataFrame({"y": [budget]})).mark_rule(strokeDash=[6, 4], color=ROUGE, size=2).encode(y="y:Q")
        st.altair_chart(c.properties(title="KPI secondaire : jours de renfort du 31", height=340), width="stretch")
        st.caption("Budget en rouge." if budget else "Saisissez le budget pour le tracer.")

    with st.expander("Voir les valeurs"):
        t = scen.copy()
        t["Territoire"] = t["territoire"].map(COURT)
        t["KPI principal"] = t["part_sous_seuil"].map(pct)
        t["Écart au seuil 3"] = t["ecart_seuil_3_points"].map(pts)
        st.dataframe(t[["Territoire", "seuil", "feux_sous_seuil", "feux", "KPI principal", "Écart au seuil 3", "jours_renfort_2024_2025"]]
                     .rename(columns={"seuil": "Seuil", "feux_sous_seuil": "Feux sans renfort", "feux": "Feux",
                                      "jours_renfort_2024_2025": "Jours de renfort 2024-2025"}), hide_index=True, width="stretch")

    st.markdown(f"##### Le 31 face à ses voisins · jours de renfort par département (seuil {seuil})")
    comp = pd.concat([kpi.jours_renfort_par_departement(jours, t, seuil).rename_axis("saison").reset_index().assign(Territoire=COURT[t])
                      for t in (kpi.HG, kpi.GROUPE)])
    comp["Saison"] = comp["saison"].astype(str)
    ordre2 = [COURT[kpi.HG], COURT[kpi.GROUPE]]
    base = alt.Chart(comp).encode(
        x=alt.X("Saison:N", title=None, axis=alt.Axis(labelAngle=0)), xOffset=alt.XOffset("Territoire:N", sort=ordre2),
        y=alt.Y("jours_par_dep:Q", title="Jours par département"),
        color=alt.Color("Territoire:N", sort=ordre2, scale=alt.Scale(domain=ordre2, range=[BLEU, ORANGE]), legend=alt.Legend(orient="bottom", title=None)),
        tooltip=["Territoire", "Saison", alt.Tooltip("jours_par_dep:Q", format=".1f", title="Jours par département")])
    st.altair_chart((base.mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
                     + base.mark_text(dy=-6, fontSize=11).encode(text=alt.Text("jours_par_dep:Q", format=".1f"))).properties(height=280), width="stretch")

    st.markdown(f"##### Les feux sont-ils plus fréquents quand le niveau monte ? ({COURT[territoire]})")
    fn = kpi.feux_par_niveau(feux, jours, territoire)
    fn["Niveau"] = fn["niveau"].map(NIVEAUX)
    fn["etiquette"] = fn.apply(lambda r: "aucun jour" if r["jours"] == 0 else f'{r["feux_pour_100_jours"]:.1f} ({r["feux"]} feux, {r["jours"]} j)', axis=1)
    base = alt.Chart(fn).encode(x=alt.X("Niveau:N", sort=list(NIVEAUX.values()), title="Niveau prévu la veille", axis=alt.Axis(labelAngle=0)),
                                y=alt.Y("feux_pour_100_jours:Q", title="Feux pour 100 jours"),
                                tooltip=["Niveau", alt.Tooltip("feux:Q", title="Feux"), alt.Tooltip("jours:Q", title="Jours × département")])
    st.altair_chart((base.mark_bar(color=COULEUR[territoire], cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
                     + base.mark_text(dy=-6, fontSize=11).encode(text="etiquette:N")).properties(height=280), width="stretch")
    st.caption(f"{kpi.PERIODE}. Étiquette : feux pour 100 jours, puis nombre de feux et de jours.")

    st.markdown(f"##### Contexte · feux hors de la période de l'indice (Occitanie, {kpi.PERIODE})")
    hs = kpi.feux_hors_saison(feux)
    hs["Mois"] = hs["mois"].map(lambda m: MOIS[m - 1])
    ordre_p = ["Période de l'indice", "Hors période de l'indice"]
    base = alt.Chart(hs).encode(x=alt.X("Mois:N", sort=MOIS, title=None, axis=alt.Axis(labelAngle=0)), y=alt.Y("feux:Q", title="Feux"),
                                color=alt.Color("periode:N", title=None, sort=ordre_p, scale=alt.Scale(domain=ordre_p, range=[BLEU, ORANGE]),
                                                legend=alt.Legend(orient="bottom")), tooltip=["Mois", "periode", "feux"])
    st.altair_chart(base.mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4).properties(height=250), width="stretch")
    st.caption(f"{hors} feux sur {total_hs} ({pct(hors / total_hs)}) partent hors période : aucun seuil ne les déclenche.")

# ================================================================== 4. RECOMMANDATION
with onglets[3]:
    st.caption("Tirée de nos chiffres. À valider avec le SDIS 31.")

    # --- seuil
    reco = kpi.recommander(jours, budget)
    if reco is None and budget:
        mini = kpi.budget_necessaire(jours, max(kpi.SEUILS))[0]
        st.error(f"Aucun seuil ne tient dans {budget} jours : le seuil 4 a coûté {mini} jours en 2026.")
    elif reco is not None:
        cout, saison = kpi.budget_necessaire(jours, reco)
        p = kpi.part_feux_sous_seuil(feux, kpi.GROUPE, reco)
        st.success(f"**Seuil retenu : {reco}.** Le plus bas qui tient dans {budget} jours ({cout} jours en {saison}). "
                   f"{pct(p['part'])} des feux du groupe seraient partis sans renfort.")
    else:
        st.info("Saisissez le budget (barre latérale) pour obtenir le seuil le plus bas tenable.")

    cout_tab = pd.DataFrame([{"Seuil": n,
                              "Feux du groupe sans renfort": pct(kpi.part_feux_sous_seuil(feux, kpi.GROUPE, n)["part"]),
                              "Écart au seuil 3": pts(kpi.ecart_au_seuil_reference(feux, kpi.GROUPE, n)),
                              "Jours 31 · 2024": jr(kpi.jours_renfort_par_saison(jours, kpi.HG, n), 2024),
                              "Jours 31 · 2025": jr(kpi.jours_renfort_par_saison(jours, kpi.HG, n), 2025),
                              "Jours 31 · 2026": jr(kpi.jours_renfort_par_saison(jours, kpi.HG, n), 2026),
                              "Dans le budget": ("oui" if kpi.budget_necessaire(jours, n)[0] <= budget else "non") if budget else "—"}
                             for n in kpi.SEUILS])
    st.dataframe(cout_tab, hide_index=True, width="stretch")

    # --- dispositif gradué
    st.markdown("#### Proposition : un dispositif en deux paliers")
    cout2 = jr(kpi.jours_renfort_par_saison(jours, kpi.HG, 2), 2026)
    st.markdown(f"Tout renforcer dès le niveau 2 aurait coûté {cout2} jours en 2026 ; ne renforcer qu'à partir de 3 laisse des feux sans rien. "
                "On adapte donc l'effort au risque.")
    fg = kpi.feux_par_niveau(feux, jours, kpi.GROUPE).set_index("niveau")
    hg_n2 = jr(kpi.jours_renfort_par_saison(jours, kpi.HG, 2), 2026) - jr(kpi.jours_renfort_par_saison(jours, kpi.HG, 3), 2026)
    hg_n3 = jr(kpi.jours_renfort_par_saison(jours, kpi.HG, 3), 2026)
    n1, n2 = fg.loc[1, "feux_pour_100_jours"], fg.loc[2, "feux_pour_100_jours"]
    haut = fg.loc[[3, 4]]
    n3 = 100 * haut["feux"].sum() / haut["jours"].sum() if haut["jours"].sum() else float("nan")
    st.dataframe(pd.DataFrame([
        {"Niveau": "1 · faible", "Dispositif": "Normal", "Feux pour 100 jours (groupe)": dec(n1), "Jours 31 · 2026": "—"},
        {"Niveau": "2 · modéré", "Dispositif": "Palier 1 : veille légère (patrouille mobile, guet ciblé)",
         "Feux pour 100 jours (groupe)": dec(n2), "Jours 31 · 2026": str(hg_n2)},
        {"Niveau": "3 et plus", "Dispositif": "Palier 2 : renfort complet",
         "Feux pour 100 jours (groupe)": dec(n3), "Jours 31 · 2026": str(hg_n3)},
    ]), hide_index=True, width="stretch")
    if n1 and n2 and n1 == n1 and n2 == n2 and n3 == n3:
        st.caption(f"Un jour de niveau 2 compte {dec(n2 / n1)} fois plus de feux qu'un jour de niveau 1, et un jour de niveau 3 ou plus "
                   f"{dec(n3 / n2)} fois plus qu'un jour de niveau 2 : l'effort suit le risque.")

    st.markdown("**Le palier 1 ne se justifie que si la veille coûte peu** (patrouilles déjà en service, réorientées) : voir le ROI.")

    # --- ROI prévisionnel
    st.markdown("#### ROI prévisionnel du palier 1 (veille légère au niveau 2)")
    d_roi = roi.donnees(feux, jours)
    sc = roi.scenarios_parametres(d_roi)
    with st.expander("Hypothèses modifiables (scénario central)"):
        h1, h2 = st.columns(2)
        sc["Central"]["efficacite"] = h1.slider("Part des feux évités ou stoppés tôt", 0, 100, int(100 * sc["Central"]["efficacite"]),
                                                 format="%d %%", help="Hypothèse sans source : à mesurer en 2027.") / 100
        sc["Central"]["cout_jour"] = h2.number_input("Coût d'un jour de veille légère (€)", min_value=0, step=50,
                                                     value=int(sc["Central"]["cout_jour"]), help="4 agents × 8 h × 30 €/h. À demander au SDIS.")
    res = {n: roi.calculer(p) for n, p in sc.items()}
    st.info(roi.phrase_de_synthese(sc["Central"]))
    cols = st.columns(3)
    for col, (n, r) in zip(cols, res.items()):
        retour = f"retour en année {r['delai_retour']}" if r["delai_retour"] is not None else "pas de retour en 3 ans"
        col.metric(f"ROI {n.lower()} · 3 ans", f"{100 * r['roi']:+.0f} %".replace("-", "−"), retour, delta_color="off", delta_arrow="off")
    ech = pd.concat([r["echeancier"].assign(Scénario=n) for n, r in res.items()])
    ech["Année"] = ech["annee"]
    couleur_sc = alt.Scale(domain=list(res), range=[ORANGE, BLEU, AQUA])
    ligne = alt.Chart(ech).encode(x=alt.X("Année:O", title="Année (0 = mise en place, 1 = 2027)", axis=alt.Axis(labelAngle=0)),
                                  y=alt.Y("cumul:Q", title="Flux net cumulé (€)"),
                                  color=alt.Color("Scénario:N", scale=couleur_sc, legend=alt.Legend(orient="bottom", title=None)),
                                  tooltip=["Scénario", "Année", alt.Tooltip("cumul:Q", format=",.0f", title="Cumul net (€)")])
    zero = alt.Chart(pd.DataFrame({"y": [0]})).mark_rule(color="#888", strokeDash=[4, 4]).encode(y="y:Q")
    st.altair_chart((ligne.mark_line(point=True) + zero).properties(title="Échéancier : le cumul net passe-t-il au-dessus de 0 ?", height=280), width="stretch")
    st.caption(f"Plafond du bénéfice : si la veille évitait tous les feux des jours de niveau 2, "
               f"{roi.euros(roi.plafond_benefice_annuel(d_roi))} par an ({d_roi['jours_an']:.0f} jours × {dec(100 * d_roi['feux_par_jour'])} feux pour 100 jours × "
               f"{dec(d_roi['surface_moyenne'])} ha × {roi.euros(roi.VALEUR_HA_SDIS)}/ha). Horizon 3 ans, sans actualisation.")

    with st.expander("Hypothèses, statuts et sources"):
        def fmt(cle, v):
            return {"efficacite": f"{100 * v:.0f} %", "feux_par_jour": f"{100 * v:.1f} pour 100 j".replace(".", ","),
                    "surface_ha": f"{dec(v)} ha", "jours_an": f"{v:.0f} j"}.get(cle, roi.euros(v))
        st.dataframe(pd.DataFrame([{"Paramètre": lib, **{n: fmt(cle, sc[n][cle]) for n in sc}, "Statut": roi.STATUTS[cle], "Origine": roi.ORIGINES[cle]}
                                   for cle, lib, _ in roi.PARAMETRES]), hide_index=True, width="stretch")
    sens = roi.sensibilite(sc["Central"])
    crit = roi.hypothese_critique(sens)
    with st.expander("Sensibilité : un paramètre à la fois"):
        st.dataframe(pd.DataFrame({"Paramètre": sens["parametre"], "Statut": sens["statut"],
                                   "ROI à −50 %": sens["roi_bas"].map(lambda x: f"{100 * x:.0f} %"),
                                   "ROI à +50 %": sens["roi_haut"].map(lambda x: f"{100 * x:.0f} %"),
                                   "Facteur qui annule le ROI": sens["facteur_bascule"].map(lambda k: "—" if pd.isna(k) else f"× {dec(k)}")}),
                     hide_index=True, width="stretch")
    if crit is not None:
        st.warning(f"**Hypothèse critique : {crit['parametre'].lower()}.** Sans source, c'est elle qui fait basculer la décision "
                   f"(il faudrait la multiplier par {dec(crit['facteur_bascule'])}).")
    st.markdown("**Ce qu'il faudrait observer en 2027 pour confirmer :** les feux et les hectares des jours de niveau 2 dans le 31 "
                "comparés au groupe (KPI principal, avec le palier 1) ; le nombre de jours de veille (KPI secondaire) ; "
                "le coût réel d'un jour de veille, donné par le SDIS.")
    st.caption("Hors ROI : vies et biens protégés, grands feux évités (un seul feu de plusieurs milliers d'hectares changerait le bilan). "
               "Aucun indicateur du jeu ne mesure encore les hectares : à ajouter.")

    # --- autres pistes
    st.markdown("#### Autres pistes")
    st.markdown(f"- **Veille hors période de l'indice.** {pct(hors / total_hs)} des feux ({hors} sur {total_hs}) partent hors de la période : à couvrir par le calendrier.\n"
                "- **Règles écrites avant le 1er juin 2027.** Seuil, prévision, groupe de comparaison : les changer après coup fausserait la comparaison.\n"
                "- **Plus tard : détection automatique** (caméras, capteurs). Hors de nos KPI et de nos données, à étudier avec le SDIS.")

    st.markdown("#### À demander au SDIS 31")
    st.markdown("- Le **budget** : jours de renfort par saison\n"
                "- Le **seuil actuel** et ce qu'il coûte\n"
                "- Le **coût d'une veille légère** par rapport à un renfort complet\n"
                "- Le **délai** pour déclencher (J+1 ou J+2)")

# ================================================================== 5. DONNÉES
with onglets[4]:
    st.markdown("**Chaîne :** sources publiques → extraction → nettoyage → fusion → contrôles → couche propre lue par cette application.")
    st.caption("Règles communes (D-013) : niveau du jour D = prévision J+1 publiée en D−1 ; date d'un feu = jour local de la première alerte.")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("##### Incendies (BDIFF 2022-2025)")
        st.table(pd.DataFrame(qualite["feux"]["etapes"], columns=["Étape", "Lignes"]).set_index("Étape"))
    with c2:
        st.markdown("##### Météo des forêts (2024-2026)")
        st.table(pd.DataFrame(qualite["meteo"]["etapes"], columns=["Étape", "Lignes"]).set_index("Étape"))
    if "controles" in qualite:
        ctl = pd.DataFrame(qualite["controles"])
        ok = int(ctl["ok"].sum())
        st.markdown(f"##### Contrôles qualité : {ok} sur {len(ctl)} réussis")
        ctl["Résultat"] = ctl["ok"].map({True: "✓ réussi", False: "✗ échec"})
        with st.expander("Détail des contrôles"):
            st.table(ctl[["controle", "Résultat", "detail"]].rename(columns={"controle": "Contrôle", "detail": "Détail"}).set_index("Contrôle"))
    f = qualite["fusion"]
    st.markdown(f"**Fusion :** {f['feux_apparies_a_un_niveau']} feux sur {f['feux_des_annees_couvertes']} (2024-2025) ont un niveau ; "
                f"{f['feux_hors_saison']} sont hors période. Généré le {qualite['genere_le']}.")
    st.markdown("##### Limites")
    st.markdown("- **Deux saisons de feux seulement** : le bruit n'est pas estimable.\n"
                f"- **Le 31 n'a que {NB_HG} feux en saison** : la référence est le groupe de comparaison ({NB_GROUPE} feux).\n"
                "- **Le niveau est une prévision départementale**, pas un danger observé.\n"
                "- **Les jours de renfort sont simulés** : on ignore ce que le SDIS a déclenché.\n"
                "- **La recommandation aide à décider, elle ne prouve rien** : l'effet réel se lira en 2027.")

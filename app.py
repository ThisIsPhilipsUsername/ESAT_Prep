import streamlit as st
import pandas as pd

st.set_page_config(page_title="ESAT Prep Dashboard", layout="wide")
st.title("ESAT Preparation Dashboard")
st.caption("Maths 1 · Maths 2 · Physics — Oxbridge / Imperial target")

tab1, tab2, tab3 = st.tabs(["📅 12-Week Schedule", "📚 Papers Timetable", "📊 Paper Comparison"])

with tab1:
    phases = {
        "Phase 1 — Fluency Foundation": {
            "dates": "Weeks 1–3 · 19 May – 8 Jun",
            "goals": "Rebuild fluency · diagnose weak topics · 15-Q timed sets · begin error logging",
            "color": "#1a3a5c",
            "weeks": {
                "Week 1 — 19–25 May": [
                    ("Mon","Algebra/trig/log drill","TMUA Specimen P1","15 Q","25 min"),
                    ("Tue","Mechanics timed set","Mechanics2 Q1–15","15 Q","20 min"),
                    ("Wed","Waves timed set","Waves1 Q1–15","15 Q","20 min"),
                    ("Thu","Electronics timed set","Electronics2 Q1–15","15 Q","20 min"),
                    ("Fri","Mixed timed set","Mechanics2+Waves1+Electronics2 mixed","15 Q","20 min"),
                    ("Sat","Physics MCQ block","NSAA 2016 S1","~20 Q","30 min"),
                    ("Sun","Mistake review","Error log + 10 TMUA Q untimed","—","open"),
                ],
                "Week 2 — 26 May–1 Jun": [
                    ("Mon","Algebra/functions drill","TMUA 2016 P1","15 Q","25 min"),
                    ("Tue","Mechanics timed set","Mechanics2 Q21–30 + Mechanics1 Q1–5","15 Q","20 min"),
                    ("Wed","Waves timed set","Waves1 Q21–30 + Waves2 Q1–5","15 Q","20 min"),
                    ("Thu","Electronics timed set","Electronics2 Q21–30 + Electronics1 Q1–5","15 Q","20 min"),
                    ("Fri","Mixed timed set","Mechanics/Waves/Electronics mixed","15 Q","20 min"),
                    ("Sat","Maths MCQ block","NSAA 2017 S1","~20 Q","30 min"),
                    ("Sun","Mistake review","Error log — note top 3 recurring errors","—","open"),
                ],
                "Week 3 — 2–8 Jun": [
                    ("Mon","TMUA drill","TMUA 2017 P1","15 Q","25 min"),
                    ("Tue","Mechanics challenge","Mechanics2 — weakest topic remix","15 Q","25 min"),
                    ("Wed","Waves challenge","Waves1 + Waves2 mixed","15 Q","20 min"),
                    ("Thu","Electronics challenge","Electronics2 + Electronics1 mixed","15 Q","20 min"),
                    ("Fri","First 40-min block","NSAA 2018 S1","~20 Q","40 min"),
                    ("Sat","Maths 40-min block","NSAA 2018 S1 (Maths section)","~20 Q","40 min"),
                    ("Sun","Phase 1 review","Error log — identify top weak topics","—","open"),
                ],
            },
        },
        "Phase 2 — Admissions Pacing": {
            "dates": "Weeks 4–6 · 9–29 Jun",
            "goals": "NSAA/ENGAA at full speed · 40-min modules · skipping discipline · PAT concept sessions",
            "color": "#1a4a3a",
            "weeks": {
                "Week 4 — 9–15 Jun": [
                    ("Mon","ENGAA algebra block","ENGAA 2016 S1","20 Q","30 min"),
                    ("Tue","NSAA Physics block","NSAA 2019 S1","20 Q","30 min"),
                    ("Wed","TMUA drill","TMUA 2018 P1","20 Q","30 min"),
                    ("Thu","PAT concept — mechanics","PAT 2017 Specimen (selected Q)","10 Q","untimed"),
                    ("Fri","Mixed admissions drill","ENGAA 2016 + NSAA 2019 mixed","20 Q","30 min"),
                    ("Sat","40-min module sim","NSAA 2019 S1 (full)","~25 Q","40 min"),
                    ("Sun","Mistake review","Error log","—","open"),
                ],
                "Week 5 — 16–22 Jun": [
                    ("Mon","ENGAA Section A","ENGAA 2017 S1","20 Q","30 min"),
                    ("Tue","NSAA Section 1","NSAA 2020 S1","20 Q","30 min"),
                    ("Wed","TMUA drill","TMUA 2019 P1","20 Q","30 min"),
                    ("Thu","PAT concept — circuits","PAT 2017 (selected Q)","10 Q","untimed"),
                    ("Fri","Mixed admissions drill","ENGAA 2017 + NSAA 2020 mixed","20 Q","30 min"),
                    ("Sat","40-min module sim","ENGAA 2017 S1 (full)","20 Q","40 min"),
                    ("Sun","Mistake review","Error log","—","open"),
                ],
                "Week 6 — 23–29 Jun": [
                    ("Mon","ENGAA Section A","ENGAA 2018 S1","20 Q","30 min"),
                    ("Tue","NSAA Physics","NSAA 2021 S1","20 Q","30 min"),
                    ("Wed","ESAT Maths 1 Specimen","Pearson VUE — ESAT Maths 1 Specimen","27 Q","40 min"),
                    ("Thu","PAT concept — waves","PAT 2018 (selected Q)","10 Q","untimed"),
                    ("Fri","Mixed admissions drill","NSAA 2021 + ENGAA 2018 mixed","20 Q","30 min"),
                    ("Sat","Double 40-min sim","NSAA 2021 + ENGAA 2018 back-to-back","2×20 Q","80 min"),
                    ("Sun","Phase 2 review","Error log + update weak topic list","—","open"),
                ],
            },
        },
        "Phase 3 — Full Simulation": {
            "dates": "Weeks 7–9 · 30 Jun–20 Jul",
            "goals": "Triple-module sims every Saturday · fatigue resistance · PAT repair only",
            "color": "#4a2a1a",
            "weeks": {
                "Week 7 — 30 Jun–6 Jul": [
                    ("Mon","ENGAA full section","ENGAA 2019 S1","20 Q","40 min"),
                    ("Tue","NSAA full section","NSAA 2022 S1","~25 Q","40 min"),
                    ("Wed","ESAT Maths 2 Specimen","Pearson VUE — ESAT Maths 2 Specimen","27 Q","40 min"),
                    ("Thu","PAT weak repair","PAT 2019 — weakest topic","10 Q","untimed"),
                    ("Fri","Mixed timed block","ENGAA 2019 + NSAA 2022 mix","25 Q","40 min"),
                    ("Sat","TRIPLE SIM","ENGAA 2019 + NSAA 2022 + ESAT Maths 2 Specimen","3×27 Q","3×40 min"),
                    ("Sun","Post-sim review","Error log update","—","open"),
                ],
                "Week 8 — 7–13 Jul": [
                    ("Mon","ENGAA full section","ENGAA 2020 S1","20 Q","40 min"),
                    ("Tue","NSAA full section","NSAA 2023 S1","~25 Q","40 min"),
                    ("Wed","ESAT Physics Specimen","Pearson VUE — ESAT Physics Specimen","27 Q","40 min"),
                    ("Thu","PAT weak repair","PAT 2020 — weakest topic","10 Q","untimed"),
                    ("Fri","Fastest-pace drill","Mixed — strict 1 min/Q target","25 Q","25 min"),
                    ("Sat","TRIPLE SIM","ENGAA 2020 + NSAA 2023 + ESAT Physics Specimen","3×27 Q","3×40 min"),
                    ("Sun","Post-sim review","Error log update","—","open"),
                ],
                "Week 9 — 14–20 Jul": [
                    ("Mon","ENGAA full section","ENGAA 2021 S1","20 Q","40 min"),
                    ("Tue","NSAA repeat weakest","Lowest-scoring NSAA from log","~25 Q","40 min"),
                    ("Wed","ESAT Maths 1 Sample","Pearson VUE — ESAT Maths 1 Sample","27 Q","40 min"),
                    ("Thu","Weak topic repair","Error log top 3 topics","—","30 min"),
                    ("Fri","Mixed precision drill","ENGAA 2021 + NSAA mixed","25 Q","40 min"),
                    ("Sat","TRIPLE SIM","ENGAA 2021 + NSAA repeat + ESAT Maths 1 Sample","3×27 Q","3×40 min"),
                    ("Sun","Phase 3 review","Score table + error log summary","—","open"),
                ],
            },
        },
        "Phase 4 — Optimisation": {
            "dates": "Weeks 10–12 · 21 Jul–10 Aug",
            "goals": "Reduce volume · reattempt hardest mistakes · stabilise scores · no new PAT",
            "color": "#3a1a4a",
            "weeks": {
                "Week 10 — 21–27 Jul": [
                    ("Mon","Weakest paper reattempt","Lowest-scoring ENGAA from log","20 Q","40 min"),
                    ("Tue","Error log drill","All algebra slip entries","15 Q","25 min"),
                    ("Wed","ESAT Maths 2 Sample","Pearson VUE — ESAT Maths 2 Sample","27 Q","40 min"),
                    ("Thu","Concept repair","Weakest topic from log","—","30 min"),
                    ("Fri","Mixed precision drill","ENGAA 2022 + NSAA hard Q only","20 Q","35 min"),
                    ("Sat","TRIPLE SIM","ENGAA 2022 + NSAA repeat + ESAT Maths 2 Sample","3×27 Q","3×40 min"),
                    ("Sun","Score analysis","Weekly summary table","—","open"),
                ],
                "Week 11 — 28 Jul–3 Aug": [
                    ("Mon","Weakest paper reattempt","Second-lowest ENGAA from log","20 Q","40 min"),
                    ("Tue","Error log drill","All trap/misread entries","15 Q","25 min"),
                    ("Wed","ESAT Physics Sample","Pearson VUE — ESAT Physics Sample","27 Q","40 min"),
                    ("Thu","Concept repair","Second weakest topic from log","—","30 min"),
                    ("Fri","Full-speed drill","ENGAA 2023 + NSAA — strict 1.5 min/Q","25 Q","37 min"),
                    ("Sat","TRIPLE SIM","ENGAA 2023 + NSAA repeat + ESAT Physics Sample","3×27 Q","3×40 min"),
                    ("Sun","Score analysis","Weekly summary + comparison table","—","open"),
                ],
                "Week 12 — 4–10 Aug": [
                    ("Mon","Final reattempt","Top 15 hardest Q from entire log","15 Q","untimed"),
                    ("Tue","ESAT Maths 1 re-run","Re-run weakest ESAT Maths 1 from log","27 Q","40 min"),
                    ("Wed","ESAT Maths 2 re-run","Re-run weakest ESAT Maths 2 from log","27 Q","40 min"),
                    ("Thu","ESAT Physics re-run","Re-run weakest ESAT Physics from log","27 Q","40 min"),
                    ("Fri","Light confidence drill","Best-performing topic areas","15 Q","20 min"),
                    ("Sat","FINAL TRIPLE SIM","ENGAA repeat + NSAA repeat + ESAT weakest module","3×27 Q","3×40 min"),
                    ("Sun","Final review","Score table + strategy notes only","—","open"),
                ],
            },
        },
    }

    cols = st.columns(4)
    for i, (phase, data) in enumerate(phases.items()):
        with cols[i]:
            st.markdown(
                f"<div style='background:{data['color']};padding:10px;border-radius:8px;text-align:center'>"
                f"<b style='color:white;font-size:12px'>{phase}</b><br>"
                f"<span style='color:#ccc;font-size:11px'>{data['dates']}</span></div>",
                unsafe_allow_html=True)
    st.markdown("---")

    for phase, data in phases.items():
        st.markdown(
            f"<h3 style='background:{data['color']};color:white;padding:10px 16px;border-radius:8px'>"
            f"{phase} · {data['dates']}</h3>", unsafe_allow_html=True)
        st.caption(f"**Goals:** {data['goals']}")
        for week, sessions in data["weeks"].items():
            st.markdown(f"**{week}**")
            df = pd.DataFrame(sessions, columns=["Day","Session","Source","Volume","Time"])
            st.dataframe(df, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Papers Per Week")
    rows = [
        (1,"19–25 May","Phase 1","Mechanics2 · Waves1 · Electronics2","—","2016","Specimen","—","—"),
        (2,"26 May–1 Jun","Phase 1","Mechanics1 · Waves2 · Electronics1","—","2017","2016","—","—"),
        (3,"2–8 Jun","Phase 1","Mixed — weak topics","—","2018","2017","—","—"),
        (4,"9–15 Jun","Phase 2","—","2016","2019","2018","2017 Specimen — mechanics","—"),
        (5,"16–22 Jun","Phase 2","—","2017","2020","2019","2017 — circuits","—"),
        (6,"23–29 Jun","Phase 2","—","2018","2021","2020","2018 — waves","Maths 1 Specimen"),
        (7,"30 Jun–6 Jul","Phase 3","—","2019","2022","2021","2019 — weakest topic","Maths 2 Specimen"),
        (8,"7–13 Jul","Phase 3","—","2020","2023","2022","2020 — weakest topic","Physics Specimen"),
        (9,"14–20 Jul","Phase 3","—","2021","repeat weakest","2023","2021 — weakest topic","Maths 1 Sample"),
        (10,"21–27 Jul","Phase 4","—","2022","repeat weakest","—","—","Maths 2 Sample"),
        (11,"28 Jul–3 Aug","Phase 4","—","2023","repeat weakest","—","—","Physics Sample"),
        (12,"4–10 Aug","Phase 4","—","repeat weakest","repeat weakest","—","—","re-run weakest"),
    ]
    df_tt = pd.DataFrame(rows, columns=["Week","Dates","Phase","Uploaded Docs","ENGAA S1","NSAA S1","TMUA P1","PAT (selected Q)","ESAT Online"])
    icons = {"Phase 1":"🔵","Phase 2":"🟢","Phase 3":"🟠","Phase 4":"🟣"}
    df_tt["Phase"] = df_tt["Phase"].map(lambda p: f"{icons.get(p,'')} {p}")
    st.dataframe(df_tt, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("Timing Rules by Source")
    timing = [
        ("Uploaded docs","15-Q sets","Yes — 20–25 min","Never sit full doc end to end"),
        ("TMUA Paper 1","15–20 Q drill","Yes — 25–30 min","Extract questions only; full paper pace too slow"),
        ("NSAA S1 Weeks 1–3","Partial section ~20 Q","Yes — 30 min","Saturday block only"),
        ("NSAA S1 Weeks 4–6","Full section ~25 Q","Yes — 40 min","Single module sim"),
        ("NSAA S1 Weeks 7–9","Full section","Yes — 40 min","Part of triple sim"),
        ("ENGAA S1 Weeks 4–6","Full section ~20 Q","Yes — 30–40 min","Single module sim"),
        ("ENGAA S1 Weeks 7–12","Full section","Yes — 40 min","Part of triple sim"),
        ("PAT","Selected Q by topic","No — untimed","Concept depth only; never a full paper"),
        ("ESAT Specimen (online)","Full module 27 Q","Yes — 40 min","Explained answers — review carefully after"),
        ("ESAT Sample (online)","Full module 27 Q","Yes — 40 min","Correct/incorrect only — full pressure"),
    ]
    st.dataframe(pd.DataFrame(timing, columns=["Source","Format","Timed?","Notes"]), use_container_width=True, hide_index=True)

with tab3:
    st.subheader("How Each Source Compares to ESAT")

    st.markdown("#### Format and Pacing")
    fmt = [
        ("ESAT","MCQ","27/module","40 min","1.5 min","No","—"),
        ("NSAA S1","MCQ","~20–25","30 min","1.2–1.5 min","No","★★★★★"),
        ("ENGAA S1","MCQ","~20","30 min","1.5 min","No","★★★★★"),
        ("TMUA P1","MCQ","20","75 min","3.75 min","No","★★☆☆☆"),
        ("PAT","Written","~25","2 hours","~5 min","No (pre-2018)","★☆☆☆☆"),
        ("Uploaded docs","MCQ","varies","self-set","self-set","No","★★★☆☆"),
    ]
    st.dataframe(pd.DataFrame(fmt, columns=["Source","Type","Questions","Time","Time/Q","Calculator","Pacing match"]), use_container_width=True, hide_index=True)

    st.markdown("#### Content Overlap with ESAT")
    content = [
        ("NSAA S1","★★★★☆","★★★☆☆","★★★★★"),
        ("ENGAA S1","★★★★☆","★★★☆☆","★★★★☆"),
        ("TMUA P1","★★★★★","★★★★☆","☆☆☆☆☆"),
        ("PAT","★★☆☆☆","★★☆☆☆","★★★★☆"),
        ("Uploaded docs","★★★☆☆","★★☆☆☆","★★★★☆"),
    ]
    st.dataframe(pd.DataFrame(content, columns=["Source","ESAT Maths 1","ESAT Maths 2","ESAT Physics"]), use_container_width=True, hide_index=True)

    st.markdown("#### Overall Training Value")
    value = [
        ("NSAA S1","★★★★★","Closest proxy — same pace, format, physics directly relevant"),
        ("ENGAA S1","★★★★★","Closest proxy — identical time/Q ratio, maths + physics"),
        ("Uploaded docs","★★★★☆","Best starting point — builds fluency before NSAA/ENGAA"),
        ("TMUA P1","★★★☆☆","Strong maths content, wrong pace — drill only not timed sim"),
        ("PAT","★★☆☆☆","Good physics depth, wrong format — concept repair only"),
    ]
    df_val = pd.DataFrame(value, columns=["Source","Value","Primary Use"])
    def colour(val):
        n = val.count("★")
        colours = {5:"#1a4a1a",4:"#1a3a1a",3:"#3a3a1a"}
        c = colours.get(n,"#3a1a1a")
        return f"background-color:{c};color:white"
    st.dataframe(df_val.style.applymap(colour, subset=["Value"]), use_container_width=True, hide_index=True)
    st.info("**Bottom line:** NSAA and ENGAA are the best ESAT simulators. TMUA useful for maths content but wrong pace. PAT for concept gaps only.")

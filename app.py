"""
  ScholarSafe Nigeria — Student Dropout Risk Predictor
  3MTT NextGen Cohort 4 | Education Pillar
  Author  : My Name and Fellow ID
  State   :
"""
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import pickle
import io
import os
from datetime import datetime

# ── Page config ───────────────────────────────────────────────────
st.set_page_config(
    page_title="ScholarSafe Nigeria",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── GLOBAL STYLES ─────────────────────────────────────────────────
st.markdown("""
<style>
 

  /* ── Root palette ─────────────────────────────────────────── */
  :root {
    --green-deep:   #0a3d2e;
    --green-mid:    #1a6b4a;
    --green-bright: #26a96c;
    --green-light:  #d4f5e4;
    --gold:         #f4c430;
    --gold-light:   #fff8dc;
    --white:        #fafaf8;
    --ink:          #111810;
    --ink-soft:     #3d4a3e;
    --surface:      #f0f4f1;
    --border:       #c8dace;
    --red:          #e53e3e;
    --amber:        #dd6b20;
    --blue:         #2b6cb0;
    --card-shadow:  0 2px 16px rgba(10,61,46,0.10);
    --fs-base:      1.18rem;
  }

  /* ── Global base — forces everything up ───────────────────── */
  html, body, [class*="css"] {
    font-size: 18px !important;
    font-family: 'DM Sans', sans-serif !important;
  }

  /* App shell */
  .stApp {
    background: var(--surface);
    font-family: 'DM Sans', sans-serif;
    color: var(--ink);
    font-size: 18px;
  }

  /* ── Streamlit's own text elements ────────────────────────── */
  .stMarkdown, .stMarkdown p, .stMarkdown li,
  .stMarkdown span, .stText, p, li, span {
    font-size: 1.15rem !important;
    line-height: 1.7 !important;
  }

  /* ── All widget labels ─────────────────────────────────────── */
  .stTextInput label, .stNumberInput label,
  .stSelectbox label, .stSlider label,
  .stRadio label, .stCheckbox label,
  .stFileUploader label, .stMultiSelect label,
  div[data-testid="stWidgetLabel"] p,
  div[data-testid="stWidgetLabel"] {
    font-size: 1.15rem !important;
    font-weight: 600 !important;
    color: var(--ink) !important;
  }

  /* ── All input fields ──────────────────────────────────────── */
  .stTextInput input, .stNumberInput input,
  input[type="number"], input[type="text"] {
    font-size: 1.15rem !important;
    padding: 0.6rem 0.8rem !important;
    border-radius: 8px !important;
    border: 1px solid var(--border) !important;
    font-family: 'DM Sans', sans-serif !important;
  }

  /* ── Selectbox ─────────────────────────────────────────────── */
  .stSelectbox div[data-baseweb="select"] span,
  .stSelectbox div[data-baseweb="select"] div,
  div[data-baseweb="select"] span {
    font-size: 1.15rem !important;
    font-family: 'DM Sans', sans-serif !important;
  }

  /* ── Slider ────────────────────────────────────────────────── */
  .stSlider div[data-testid="stTickBar"] div,
  .stSlider [data-testid="stSlider"] div {
    font-size: 1.1rem !important;
  }

  /* ── Radio buttons ─────────────────────────────────────────── */
  .stRadio div[role="radiogroup"] label p,
  .stRadio label p {
    font-size: 1.15rem !important;
    color: #000000;
  }

  /* ── Buttons ───────────────────────────────────────────────── */
  .stButton > button, .stFormSubmitButton > button {
    background: var(--green-mid) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 1.15rem !important;
    padding: 0.75rem 2rem !important;
    letter-spacing: 0.03em !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 2px 8px rgba(26,107,74,0.25) !important;
  }
  .stButton > button:hover, .stFormSubmitButton > button:hover {
    background: var(--green-deep) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 14px rgba(10,61,46,0.30) !important;
  }

  /* ── Download button ───────────────────────────────────────── */
  .stDownloadButton > button {
    background: var(--gold) !important;
    color: var(--ink) !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1.15rem !important;
    padding: 0.75rem 2rem !important;
  }
  .stDownloadButton > button:hover {
    background: #d4a820 !important;
  }

  /* ── Dataframe / table ─────────────────────────────────────── */
  .dataframe, .stDataFrame, [data-testid="stDataFrame"] * {
    font-size: 1.05rem !important;
  }

  /* ── Expander ──────────────────────────────────────────────── */
  .streamlit-expanderHeader, .streamlit-expanderHeader p {
    font-size: 1.15rem !important;
    font-weight: 600 !important;
  }

  /* ── File uploader ─────────────────────────────────────────── */
  [data-testid="stFileUploader"] label,
  [data-testid="stFileUploader"] p,
  [data-testid="stFileUploader"] span {
    font-size: 1.15rem !important;
  }

  /* ── Sidebar ───────────────────────────────────────────────── */
  [data-testid="stSidebar"] {
    background: var(--green-deep) !important;
    border-right: 3px solid var(--green-bright);
  }
  [data-testid="stSidebar"] * {
    color: var(--white) !important;
    font-size: 1.1rem !important;
  }
  [data-testid="stSidebar"] .stRadio label p,
  [data-testid="stSidebar"] .stRadio label {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1.2rem !important;
    font-weight: 600 !important;
  }
  [data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.15) !important;
  }

  /* ── Sidebar collapse toggle — always visible ──────────────── */
  [data-testid="collapsedControl"] {
    display: block !important;
    visibility: visible !important;
    background-color: #1a6b4a !important;
    border-radius: 0 8px 8px 0 !important;
    border: 2px solid #26a96c !important;
    box-shadow: 2px 2px 8px rgba(10,61,46,0.25) !important;
  }
  [data-testid="collapsedControl"] svg {
    fill: #ffffff !important;
    color: #ffffff !important;
  }
  [data-testid="collapsedControl"]:hover {
    background-color: #26a96c !important;
    cursor: pointer !important;
  }


  /* ── Hero banner ───────────────────────────────────────────── */
  .hero {
    background: linear-gradient(135deg, var(--green-deep) 0%, var(--green-mid) 60%, #1d8a5a 100%);
    border-radius: 16px;
    padding: 2.4rem 2.8rem;
    margin-bottom: 1.8rem;
    position: relative;
    overflow: hidden;
    border: 1px solid var(--green-bright);
  }
  .hero::before {
    content: '';
    position: absolute;
    top: -40px; right: -40px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(38,169,108,0.25) 0%, transparent 70%);
    border-radius: 50%;
  }
  .hero::after {
    content: '🎓';
    position: absolute;
    right: 2.5rem; top: 50%;
    transform: translateY(-50%);
    font-size: 5rem;
    opacity: 0.18;
  }
  .hero-name {
    font-family: 'Syne', sans-serif;
    font-weight: 600;
    font-size: 1.3rem;
    color: var(--white);
    margin: 0 0 0.3rem 0;
    letter-spacing: -0.02em;
    line-height: 1.15;
  }
            
  .hero-id {
    font-family: 'Syne', sans-serif;
    font-weight: 600;
    font-size: 1rem;
    color: var(--white);
    margin: 0 0 0.3rem 0;
    letter-spacing: -0.02em;
    line-height: 1.15;
  }
  .hero-title {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 2.6rem;
    color: var(--white);
    margin: 0 0 0.3rem 0;
    letter-spacing: -0.02em;
    line-height: 1.15;
  }
  .hero-subtitle {
    font-family: 'DM Sans', sans-serif;
    font-size: 1.25rem;
    color: rgba(255,255,255,0.78);
    font-weight: 300;
    margin: 0;
    letter-spacing: 0.02em;
  }
  .hero-badge {
    display: inline-block;
    background: var(--gold);
    color: var(--ink);
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.95rem;
    padding: 0.28rem 0.9rem;
    border-radius: 20px;
    margin-bottom: 0.8rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }

  /* ── Section headings ──────────────────────────────────────── */
  .section-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.55rem;
    color: var(--green-deep);
    border-left: 4px solid var(--green-bright);
    padding-left: 0.75rem;
    margin: 1.5rem 0 1rem 0;
    letter-spacing: -0.01em;
  }

  /* ── Metric cards ──────────────────────────────────────────── */
  .metric-card {
    background: var(--white);
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    border: 1px solid var(--border);
    box-shadow: var(--card-shadow);
    text-align: center;
  }
  .metric-value {
    font-family: 'Syne', sans-serif;
    font-size: 2.3rem;
    font-weight: 800;
    line-height: 1;
    margin-bottom: 0.3rem;
  }
  .metric-label {
    font-size: 1.0rem;
    color: var(--ink-soft);
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.06em;
  }

  /* ── Risk badges ───────────────────────────────────────────── */
  .risk-high   { color: var(--red);          font-weight: 700; }
  .risk-medium { color: var(--amber);        font-weight: 700; }
  .risk-low    { color: var(--green-bright); font-weight: 700; }
  .badge-high {
    background: #fff5f5; color: var(--red);
    border: 1px solid #fed7d7; border-radius: 8px;
    padding: 0.4rem 1rem; font-weight: 600; font-size: 1.1rem;
  }
  .badge-medium {
    background: #fffaf0; color: var(--amber);
    border: 1px solid #fbd38d; border-radius: 8px;
    padding: 0.4rem 1rem; font-weight: 600; font-size: 1.1rem;
  }
  .badge-low {
    background: #f0fff4; color: #276749;
    border: 1px solid #9ae6b4; border-radius: 8px;
    padding: 0.4rem 1rem; font-weight: 600; font-size: 1.1rem;
  }

  /* ── Cards ─────────────────────────────────────────────────── */
  .result-card {
    background: var(--white);
    border-radius: 14px;
    padding: 1.6rem 1.8rem;
    border: 1px solid var(--border);
    box-shadow: var(--card-shadow);
    margin-bottom: 1rem;
  }
  .result-card h3 {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.3rem;
    color: var(--green-deep);
    margin: 0 0 0.8rem 0;
  }
  .result-card p {
    font-size: 1.15rem !important;
    line-height: 1.7 !important;
  }

  /* ── Info boxes ────────────────────────────────────────────── */
  .info-box {
    background: var(--gold-light);
    border-left: 4px solid var(--gold);
    border-radius: 0 10px 10px 0;
    padding: 1rem 1.2rem;
    margin: 1rem 0;
    font-size: 1.12rem;
    line-height: 1.7;
  }
  .alert-box {
    background: #fff5f5;
    border-left: 4px solid var(--red);
    border-radius: 0 10px 10px 0;
    padding: 1rem 1.2rem;
    margin: 1rem 0;
    font-size: 1.12rem;
    line-height: 1.7;
  }
  .success-box {
    background: #f0fff4;
    border-left: 4px solid var(--green-bright);
    border-radius: 0 10px 10px 0;
    padding: 1rem 1.2rem;
    margin: 1rem 0;
    font-size: 1.12rem;
    line-height: 1.7;
  }

  /* ── Divider ───────────────────────────────────────────────── */
  .styled-divider {
    height: 2px;
    background: linear-gradient(90deg, var(--green-bright), transparent);
    border: none;
    margin: 1.5rem 0;
    border-radius: 2px;
  }

  /* ── Sidebar logo area ─────────────────────────────────────── */
  .sidebar-logo {
    text-align: center;
    padding: 1rem 0 1.5rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.12);
    margin-bottom: 1rem;
  }
  .sidebar-logo-icon { font-size: 3.2rem; }
  .sidebar-logo-name {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 1.5rem;
    color: white;
    letter-spacing: -0.01em;
  }
  .sidebar-logo-sub {
    font-size: 0.95rem;
    color: rgba(255,255,255,0.55);
    letter-spacing: 0.05em;
    text-transform: uppercase;
  }

  /* ── About page cards ──────────────────────────────────────── */
  .about-card {
    background: white;
    border-radius: 14px;
    padding: 1.5rem 1.8rem;
    border: 1px solid var(--border);
    box-shadow: var(--card-shadow);
    margin-bottom: 1rem;
    height: 100%;
  }
  .about-icon { font-size: 2.6rem; margin-bottom: 0.6rem; }
  .about-card h4 {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.2rem;
    color: var(--green-deep);
    margin: 0 0 0.5rem 0;
  }
  .about-card p {
    font-size: 1.1rem !important;
    line-height: 1.65 !important;
  }

  /* ── Step indicator ────────────────────────────────────────── */
  .step-num {
    display: inline-block;
    background: var(--green-mid);
    color: white;
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    width: 34px; height: 34px;
    border-radius: 50%;
    text-align: center;
    line-height: 34px;
    font-size: 1.05rem;
    margin-right: 0.5rem;
  }
</style>
""", unsafe_allow_html=True)


# ── MODEL LOADER ──────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def load_model(path: str = "nigeria_dropout_model.pkl"):
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return pickle.load(f)


# ── FEATURE ENGINEERING ───────────────────────────────────────────
CATEGORICAL_FEATURES = [
    "geopolitical_zone", "location_type", "gender", "school_level",
    "school_type", "parental_education_level", "score_trend",
    "student_teacher_ratio",
]
NUMERIC_FEATURES = [
    "age", "household_income_quintile", "fee_payment_pct",
    "distance_to_school_km", "two_parent_household",
    "child_labour_involved", "early_marriage_risk",
    "attendance_rate_pct", "avg_term_test_score",
    "consecutive_absences_days", "repeated_a_class",
    "school_has_wash", "school_has_feeding_program",
    "disruption_event_last_year",
    "vulnerability_index", "academic_distress", "access_difficulty",
]
SCORE_TREND_MAP = {"Declining": 2, "Stable": 1, "Improving": 0}


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["vulnerability_index"] = (
        (df["household_income_quintile"] <= 2).astype(int)
        + df["child_labour_involved"].fillna(0).astype(int)
        + df["early_marriage_risk"].fillna(0).astype(int)
    )
    df["academic_distress"] = (
        (df["attendance_rate_pct"] < 60).astype(int)
        + (df["avg_term_test_score"] < 40).astype(int)
        + df["score_trend"].map(SCORE_TREND_MAP).fillna(1)
    )
    df["access_difficulty"] = (
        (df["distance_to_school_km"] > 5).astype(int)
        + (df["location_type"] == "Rural").astype(int)
        + df["disruption_event_last_year"].fillna(0).astype(int)
    )
    return df


def get_risk_factors(row: dict) -> list[str]:
    factors = []
    if row.get("attendance_rate_pct", 100) < 60:
        factors.append("Very low attendance rate")
    if row.get("fee_payment_pct", 100) < 30:
        factors.append("School fees largely unpaid")
    if row.get("child_labour_involved", 0):
        factors.append("Involved in child labour")
    if row.get("early_marriage_risk", 0):
        factors.append("Early marriage risk identified")
    if row.get("score_trend") == "Declining":
        factors.append("Academic performance declining")
    if row.get("household_income_quintile", 3) <= 2:
        factors.append("Very low household income")
    if row.get("distance_to_school_km", 0) > 5:
        factors.append(f"Far from school ({row.get('distance_to_school_km', 0)} km)")
    if row.get("disruption_event_last_year", 0):
        factors.append("School disrupted by conflict/flood")
    if row.get("consecutive_absences_days", 0) >= 8:
        factors.append(f"{int(row.get('consecutive_absences_days', 0))} consecutive days absent")
    if row.get("repeated_a_class", 0):
        factors.append("Has repeated a class previously")
    return factors if factors else ["No major risk factors identified"]


def recommended_action(prob: float) -> str:
    if prob >= 0.65:
        return "URGENT: Immediate counsellor visit + parent contact required today"
    elif prob >= 0.50:
        return "HIGH: Schedule parent-teacher meeting within 48 hours"
    elif prob >= 0.30:
        return "MODERATE: Monitor closely — schedule check-in next week"
    else:
        return "LOW: Continue regular monitoring"


def risk_tier(prob: float) -> tuple[str, str]:
    if prob >= 0.50:
        return "HIGH RISK", "risk-high"
    elif prob >= 0.30:
        return "MEDIUM RISK", "risk-medium"
    else:
        return "LOW RISK", "risk-low"


def predict_batch(df: pd.DataFrame, pipeline) -> pd.DataFrame:
    df_feat = engineer_features(df)
    X = df_feat.reindex(columns=CATEGORICAL_FEATURES + NUMERIC_FEATURES)
    probs = pipeline.predict_proba(X)[:, 1]
    results = df.copy()
    results["dropout_probability"] = probs.round(3)
    results["risk_tier"] = [risk_tier(p)[0] for p in probs]
    results["recommended_action"] = [recommended_action(p) for p in probs]
    results = results.sort_values("dropout_probability", ascending=False)
    return results


# ── MATPLOTLIB THEME ──────────────────────────────────────────────
def set_plot_theme():
    plt.rcParams.update({
        "figure.facecolor": "#fafaf8",
        "axes.facecolor":   "#fafaf8",
        "axes.edgecolor":   "#c8dace",
        "axes.labelcolor":  "#3d4a3e",
        "axes.titlesize":   13,
        "axes.titleweight": "bold",
        "axes.titlecolor":  "#0a3d2e",
        "axes.spines.top":  False,
        "axes.spines.right":False,
        "xtick.color":      "#3d4a3e",
        "ytick.color":      "#3d4a3e",
        "xtick.labelsize":  11,
        "ytick.labelsize":  11,
        "axes.labelsize":   12,
        "text.color":       "#111810",
        "font.family":      "sans-serif",
        "grid.color":       "#e2ebe4",
        "grid.linewidth":   0.7,
    })

set_plot_theme()
PALETTE = ["#26a96c", "#f4c430", "#e53e3e", "#2b6cb0", "#dd6b20",
           "#805ad5", "#0a3d2e", "#9ae6b4", "#fed7d7", "#bee3f8"]


# ── SIDEBAR NAVIGATION ────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class='sidebar-logo'>
      <div class='sidebar-logo-icon'>🎓</div>
      <div class='sidebar-logo-name'>ScholarSafe</div>
      <div class='sidebar-logo-sub'>Nigeria · Dropout Predictor</div>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigate",
        options=["Home & Predict", "Data Explorer", "About & Guide"],
        label_visibility="collapsed",
    )

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("""
    <div style='font-size:0.95rem; color:rgba(255,255,255,0.45);
                text-align:center; padding-top:0.5rem;'>
      3MTT NextGen Cohort 4<br>Education Pillar · v1.0.0<br><br>
      Built for Nigerian Teachers
    </div>
    """, unsafe_allow_html=True)


# ── LOAD MODEL ────────────────────────────────────────────────────
artifact = load_model("nigeria_dropout_model.pkl")
pipeline = artifact["pipeline"] if artifact else None


# ═════════════════════════════════════════════════════════════════
#  PAGE 1 — HOME & PREDICT
# ═════════════════════════════════════════════════════════════════
if "Home & Predict" in page:

    st.markdown("""
    <div class='hero'>
      <div class='hero-badge'>3MTT NextGen Cohort 4 · Education Pillar</div>
      <div class='hero-name'>Jolayemi Nurudeen</div>
      <div class='hero-id'>FE/23/1367021</div>
      <div class='hero-title'>ScholarSafe Nigeria</div>
      <div class='hero-subtitle'>
        AI-powered student dropout risk prediction for Nigerian schools.<br>
        Identify at-risk students before it's too late.
      </div>
    </div>
    """, unsafe_allow_html=True)

    
    st.markdown("<div class='section-title'>Prediction Mode</div>",
                unsafe_allow_html=True)
    mode = st.radio(
        "Choose prediction mode",
        [" Bulk Prediction (CSV Upload)", "Single Student (Manual Input)"],
        horizontal=True,
        label_visibility="collapsed",
    )
    st.markdown("<br>", unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════
    #  MODE A — BULK PREDICTION
    # ══════════════════════════════════════════════════════
    if "Bulk Prediction" in mode:

        st.markdown("<div class='section-title'>Bulk CSV Prediction</div>",
                    unsafe_allow_html=True)
        st.markdown("""<div class='info-box'>
          Upload a CSV file containing student records. The file must include
          the required feature columns (see <strong>About &amp; Guide</strong>
          page for the full column list and a downloadable template).
        </div>""", unsafe_allow_html=True)

        # Template download
        template_cols = (
            ["student_id", "student_name"] +
            [c for c in CATEGORICAL_FEATURES + NUMERIC_FEATURES
             if c not in ("vulnerability_index", "academic_distress",
                          "access_difficulty")]
        )
        example_row = {
            "student_id": "NG-STU-0001", "student_name": "Amina Ibrahim",
            "geopolitical_zone": "North-West", "location_type": "Rural",
            "age": 14, "gender": "Female", "school_level": "JSS",
            "school_type": "Public", "household_income_quintile": 1,
            "fee_payment_pct": 20, "distance_to_school_km": 7.0,
            "two_parent_household": 0, "parental_education_level": "None",
            "child_labour_involved": 1, "early_marriage_risk": 1,
            "attendance_rate_pct": 45.0, "avg_term_test_score": 32.0,
            "score_trend": "Declining", "consecutive_absences_days": 10,
            "repeated_a_class": 1, "student_teacher_ratio": "> 60:1",
            "school_has_wash": 0, "school_has_feeding_program": 0,
            "disruption_event_last_year": 1,
        }
        template_df = pd.concat(
            [pd.DataFrame(columns=template_cols),
             pd.DataFrame([example_row])], ignore_index=True
        )
        st.download_button(
            "Download CSV Template",
            data=template_df.to_csv(index=False).encode("utf-8"),
            file_name="scholarsafe_template.csv",
            mime="text/csv",
        )

        uploaded = st.file_uploader(
            "Upload student CSV file", type=["csv"],
            help="CSV with student features — no response column needed",
        )

        if uploaded:
            try:
                df_upload = pd.read_csv(uploaded)
                st.markdown(
                    f"<div class='success-box'><strong>{len(df_upload):,} student records</strong> loaded successfully.</div>",
                    unsafe_allow_html=True,
                )
                st.dataframe(df_upload.head(5), use_container_width=True, hide_index=True)

                if not pipeline:
                    st.error("Model not loaded. Check that nigeria_dropout_model.pkl is present.")
                else:
                    if st.button("Run Bulk Prediction", use_container_width=False):
                        with st.spinner("Analysing students..."):
                            results_df = predict_batch(df_upload, pipeline)

                        st.markdown("<div class='section-title'>Prediction Results</div>",
                                    unsafe_allow_html=True)

                        n_total  = len(results_df)
                        n_high   = (results_df["dropout_probability"] >= 0.50).sum()
                        n_medium = ((results_df["dropout_probability"] >= 0.30) &
                                    (results_df["dropout_probability"] < 0.50)).sum()
                        n_low    = (results_df["dropout_probability"] < 0.30).sum()
                        avg_prob = results_df["dropout_probability"].mean()

                        c1, c2, c3, c4, c5 = st.columns(5)
                        for col, (val, color, label) in zip(
                            [c1, c2, c3, c4, c5],
                            [
                                (n_total,              "#0a3d2e", "Total Students"),
                                (n_high,               "#e53e3e", "High Risk"),
                                (n_medium,             "#dd6b20", "Medium Risk"),
                                (n_low,                "#26a96c", "Low Risk"),
                                (f"{avg_prob*100:.1f}%","#2b6cb0", "Avg Risk Score"),
                            ]
                        ):
                            with col:
                                col.markdown(f"""<div class='metric-card'>
                                  <div class='metric-value' style='color:{color}'>{val}</div>
                                  <div class='metric-label'>{label}</div>
                                </div>""", unsafe_allow_html=True)

                        st.markdown("<br>", unsafe_allow_html=True)

                        def colour_risk(val):
                            if "HIGH" in str(val):   return "color:#e53e3e;font-weight:700"
                            elif "MEDIUM" in str(val): return "color:#dd6b20;font-weight:700"
                            return "color:#276749;font-weight:700"

                        def colour_prob(val):
                            try:
                                v = float(val)
                                if v >= 0.50: return "background-color:#fff5f5"
                                elif v >= 0.30: return "background-color:#fffaf0"
                                return "background-color:#f0fff4"
                            except:
                                return ""

                        styled = (
                            results_df.style
                            .applymap(colour_risk, subset=["risk_tier"])
                            .applymap(colour_prob, subset=["dropout_probability"])
                        )
                        st.dataframe(styled, use_container_width=True,
                                     hide_index=True, height=420)

                        st.markdown("<div class='section-title'>Result Summary Charts</div>",
                                    unsafe_allow_html=True)
                        ch1, ch2 = st.columns(2)

                        with ch1:
                            fig, ax = plt.subplots(figsize=(5, 4))
                            wedges, texts, autotexts = ax.pie(
                                [n_high, n_medium, n_low],
                                labels=["High", "Medium", "Low"],
                                colors=["#e53e3e", "#dd6b20", "#26a96c"],
                                autopct="%1.1f%%", explode=(0.06, 0, 0),
                                startangle=90,
                                wedgeprops=dict(edgecolor="white", linewidth=2),
                                textprops=dict(fontsize=11),
                            )
                            for at in autotexts:
                                at.set_fontsize(11)
                                at.set_fontweight("bold")
                            ax.set_title("Risk Tier Distribution")
                            st.pyplot(fig, use_container_width=True)
                            plt.close()

                        with ch2:
                            fig, ax = plt.subplots(figsize=(5, 4))
                            ax.hist(results_df["dropout_probability"], bins=20,
                                    color="#26a96c", edgecolor="white",
                                    linewidth=0.8, alpha=0.85)
                            ax.axvline(0.30, color="#dd6b20", linestyle="--",
                                       lw=1.5, label="Medium (0.30)")
                            ax.axvline(0.50, color="#e53e3e", linestyle="--",
                                       lw=1.5, label="High (0.50)")
                            ax.set_xlabel("Dropout Probability")
                            ax.set_ylabel("Number of Students")
                            ax.set_title("Dropout Probability Distribution")
                            ax.legend(fontsize=10)
                            ax.grid(axis="y", alpha=0.5)
                            st.pyplot(fig, use_container_width=True)
                            plt.close()

                        st.markdown("<br>", unsafe_allow_html=True)
                        st.download_button(
                            "⬇ Download Full Results as CSV",
                            data=results_df.to_csv(index=False).encode("utf-8"),
                            file_name=f"scholarsafe_results_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                            mime="text/csv",
                        )

            except Exception as e:
                st.error(f"Error reading file: {e}")

    # ══════════════════════════════════════════════════════
    #  MODE B — SINGLE PREDICTION
    # ══════════════════════════════════════════════════════
    else:
        st.markdown("<div class='section-title'>Student Information Form</div>",
                    unsafe_allow_html=True)
        st.markdown("""<div class='info-box'>
          Fill in the student's details below. All fields marked with
          <strong>*</strong> are required for accurate prediction.
        </div>""", unsafe_allow_html=True)

        with st.form("single_student_form", clear_on_submit=False):

            st.markdown("**Demographics**")
            col1, col2, col3 = st.columns(3)
            with col1:
                student_name = st.text_input("Student Name (optional)",
                                             placeholder="e.g. Amina Ibrahim")
                age = st.number_input("Age *", min_value=5, max_value=20, value=13)
            with col2:
                gender = st.selectbox("Gender *", ["Female", "Male"])
                school_level = st.selectbox("School Level *", ["Primary", "JSS", "SSS"])
            with col3:
                geopolitical_zone = st.selectbox("Geopolitical Zone *", [
                    "North-West", "North-East", "North-Central",
                    "South-West", "South-East", "South-South"])
                location_type = st.selectbox("Location Type *", ["Rural", "Urban"])

            col4, col5 = st.columns(2)
            with col4:
                school_type = st.selectbox("School Type *",
                    ["Public", "Private", "Mission/Community"])
            with col5:
                parental_education = st.selectbox("Parent's Highest Education *",
                    ["None", "Primary", "Secondary", "Tertiary"])

            st.markdown("<hr style='margin:0.8rem 0; border-color:#e2ebe4'>",
                        unsafe_allow_html=True)
            st.markdown("**Socioeconomic Indicators**")
            col6, col7, col8 = st.columns(3)
            with col6:
                income_q = st.selectbox("Household Income Quintile *", [1, 2, 3, 4, 5],
                    help="1 = Poorest, 5 = Richest")
                fee_pct = st.slider("School Fee Paid (%) *", 0, 100, 60,
                    help="Percentage of annual fee paid")
            with col7:
                distance = st.number_input("Distance to School (km) *",
                    min_value=0.0, max_value=50.0, value=2.5, step=0.1)
                two_parent = st.selectbox("Two-Parent Household *", [1, 0],
                    format_func=lambda x: "Yes" if x else "No")
            with col8:
                child_labour = st.selectbox("Child Labour Involved *", [0, 1],
                    format_func=lambda x: "Yes" if x else "No")
                early_marriage = st.selectbox("Early Marriage Risk *", [0, 1],
                    format_func=lambda x: "Yes" if x else "No")

            st.markdown("<hr style='margin:0.8rem 0; border-color:#e2ebe4'>",
                        unsafe_allow_html=True)
            st.markdown("**Academic Performance**")
            col9, col10, col11 = st.columns(3)
            with col9:
                attendance = st.slider("Attendance Rate (%) *", 0, 100, 75)
                test_score = st.slider("Average Term Test Score *", 0, 100, 55)
            with col10:
                score_trend = st.selectbox("Score Trend *",
                    ["Stable", "Improving", "Declining"])
                consec_absent = st.number_input("Consecutive Absences (days) *",
                    min_value=0, max_value=30, value=2)
            with col11:
                repeated = st.selectbox("Repeated a Class *", [0, 1],
                    format_func=lambda x: "Yes" if x else "No")
                str_ratio = st.selectbox("Student-Teacher Ratio *",
                    ["< 40:1", "40–60:1", "> 60:1"])

            st.markdown("<hr style='margin:0.8rem 0; border-color:#e2ebe4'>",
                        unsafe_allow_html=True)
            st.markdown("**School & Community Conditions**")
            col12, col13, col14 = st.columns(3)
            with col12:
                has_wash = st.selectbox("School Has WASH Facilities *", [1, 0],
                    format_func=lambda x: "Yes" if x else "No")
            with col13:
                has_feeding = st.selectbox("School Feeding Program *", [0, 1],
                    format_func=lambda x: "Yes" if x else "No")
            with col14:
                disruption = st.selectbox("Disruption Event Last Year *", [0, 1],
                    format_func=lambda x: "Yes" if x else "No")

            submitted = st.form_submit_button("🔍 Predict Dropout Risk",
                                              use_container_width=True)

        if submitted:
            if not pipeline:
                st.error("Model not loaded. Check that nigeria_dropout_model.pkl is present.")
            else:
                student_dict = {
                    "geopolitical_zone":         geopolitical_zone,
                    "location_type":             location_type,
                    "age":                       age,
                    "gender":                    gender,
                    "school_level":              school_level,
                    "school_type":               school_type,
                    "household_income_quintile": income_q,
                    "fee_payment_pct":           fee_pct,
                    "distance_to_school_km":     distance,
                    "two_parent_household":      two_parent,
                    "parental_education_level":  parental_education,
                    "child_labour_involved":     child_labour,
                    "early_marriage_risk":       early_marriage,
                    "attendance_rate_pct":       attendance,
                    "avg_term_test_score":       test_score,
                    "score_trend":               score_trend,
                    "consecutive_absences_days": consec_absent,
                    "repeated_a_class":          repeated,
                    "student_teacher_ratio":     str_ratio,
                    "school_has_wash":           has_wash,
                    "school_has_feeding_program": has_feeding,
                    "disruption_event_last_year": disruption,
                }

                df_result  = predict_batch(pd.DataFrame([student_dict]), pipeline)
                prob       = df_result["dropout_probability"].iloc[0]
                tier_label, tier_css = risk_tier(prob)
                factors    = get_risk_factors(student_dict)
                action     = recommended_action(prob)
                name_label = student_name if student_name else "Student"

                st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)
                st.markdown(f"<div class='section-title'>Prediction Result — {name_label}</div>",
                            unsafe_allow_html=True)

                r1, r2, r3 = st.columns([1, 1, 2])
                with r1:
                    st.markdown(f"""<div class='metric-card'>
                      <div class='metric-value {tier_css}'>{prob*100:.1f}%</div>
                      <div class='metric-label'>Dropout Probability</div>
                    </div>""", unsafe_allow_html=True)
                with r2:
                    badge_cls = ("badge-high" if prob >= 0.50 else
                                 "badge-medium" if prob >= 0.30 else "badge-low")
                    st.markdown(f"""<div class='metric-card'>
                      <div style='margin:0.5rem 0'>
                        <span class='{badge_cls}'>{tier_label}</span>
                      </div>
                      <div class='metric-label'>Risk Classification</div>
                    </div>""", unsafe_allow_html=True)
                with r3:
                    st.markdown(f"""<div class='result-card'>
                      <h3>Recommended Action</h3>
                      <p style='margin:0'>{action}</p>
                    </div>""", unsafe_allow_html=True)

                f_col, g_col = st.columns([3, 2])
                with f_col:
                    st.markdown("<div class='result-card'><h3>Risk Factors Detected</h3>",
                                unsafe_allow_html=True)
                    for f in factors:
                        st.markdown(f"- {f}")
                    st.markdown("</div>", unsafe_allow_html=True)

                with g_col:
                    fig, ax = plt.subplots(figsize=(4, 3),
                                           subplot_kw=dict(aspect="equal"))
                    fig.patch.set_facecolor("#fafaf8")
                    for i, (t1, t2) in enumerate(zip([0,60,120], [60,120,180])):
                        ax.add_patch(mpatches.Wedge(
                            (0.5, 0), 0.42, t1, t2, width=0.12,
                            transform=ax.transAxes,
                            facecolor=["#e53e3e","#dd6b20","#26a96c"][i],
                            alpha=0.85,
                        ))
                    angle_rad = np.radians(180 - prob * 180)
                    ax.annotate("",
                        xy=(0.5 + 0.30*np.cos(angle_rad), 0.0 + 0.30*np.sin(angle_rad)),
                        xytext=(0.5, 0.0),
                        xycoords="axes fraction", textcoords="axes fraction",
                        arrowprops=dict(arrowstyle="-|>", color="#0a3d2e", lw=2))
                    ax.text(0.5, 0.28, f"{prob*100:.1f}%", ha="center", va="center",
                            transform=ax.transAxes, fontsize=18,
                            fontweight="bold", color="#0a3d2e")
                    ax.text(0.5, 0.12, "Dropout Risk", ha="center", va="center",
                            transform=ax.transAxes, fontsize=11, color="#3d4a3e")
                    ax.text(0.08, -0.04, "Low", transform=ax.transAxes,
                            fontsize=10, color="#26a96c", fontweight="bold")
                    ax.text(0.88, -0.04, "High", transform=ax.transAxes,
                            fontsize=10, color="#e53e3e", fontweight="bold", ha="right")
                    ax.axis("off")
                    ax.set_xlim(0, 1); ax.set_ylim(-0.1, 0.55)
                    plt.tight_layout(pad=0.3)
                    st.pyplot(fig, use_container_width=True)
                    plt.close()

                st.download_button(
                    "⬇ Download Result as CSV",
                    data=df_result.to_csv(index=False).encode("utf-8"),
                    file_name=f"dropout_risk_{name_label.replace(' ','_')}_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                )


# ═════════════════════════════════════════════════════════════════
#  PAGE 2 — DATA EXPLORER
# ═════════════════════════════════════════════════════════════════
elif "Data Explorer" in page:

    st.markdown("""
    <div class='hero'>
      <div class='hero-badge'>Exploratory Data Analysis</div>
      <div class='hero-title'>Data Explorer</div>
      <div class='hero-subtitle'>
        Upload your student dataset to visualise patterns, distributions,
        and risk indicators across your school population.
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""<div class='info-box'>
      Upload your student CSV file below. The <strong>Data Explorer</strong>
      does not require a response column — it works entirely from student
      feature data to surface patterns that may not be visible to the naked eye.
    </div>""", unsafe_allow_html=True)

    eda_file = st.file_uploader("Upload student dataset (CSV)", type=["csv"],
                                key="eda_uploader")

    if eda_file:
        try:
            df_eda = pd.read_csv(eda_file)
            for col in ["dropped_out", "dropout_risk_score", "risk_tier",
                        "recommended_action"]:
                if col in df_eda.columns:
                    df_eda = df_eda.drop(columns=[col])

            st.markdown(
                f"<div class='success-box'><strong>{len(df_eda):,} records</strong> · "
                f"<strong>{df_eda.shape[1]}</strong> columns loaded.</div>",
                unsafe_allow_html=True,
            )

            # Overview metrics
            st.markdown("<div class='section-title'>Dataset Overview</div>",
                        unsafe_allow_html=True)
            ov1, ov2, ov3, ov4 = st.columns(4)
            n_miss   = df_eda.isnull().sum().sum()
            n_states = df_eda["state"].nunique() if "state" in df_eda.columns else "—"
            for col, val, color, label in zip(
                [ov1, ov2, ov3, ov4],
                [f"{len(df_eda):,}", df_eda.shape[1],
                 n_miss, n_states],
                ["#0a3d2e","#0a3d2e",
                 "#e53e3e" if n_miss > 0 else "#26a96c","#0a3d2e"],
                ["Total Students","Feature Columns","Missing Values","States"],
            ):
                with col:
                    col.markdown(f"""<div class='metric-card'>
                      <div class='metric-value' style='color:{color}'>{val}</div>
                      <div class='metric-label'>{label}</div>
                    </div>""", unsafe_allow_html=True)

            with st.expander("Preview Raw Data", expanded=False):
                st.dataframe(df_eda.head(10), use_container_width=True, hide_index=True)
                st.dataframe(df_eda.describe().round(2), use_container_width=True)

            st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

            # ── Demographics ───────────────────────────────────────
            st.markdown("<div class='section-title'>Demographics</div>",
                        unsafe_allow_html=True)
            d1, d2, d3 = st.columns(3)

            if "gender" in df_eda.columns:
                with d1:
                    fig, ax = plt.subplots(figsize=(4, 3.5))
                    vc = df_eda["gender"].value_counts()
                    ax.pie(vc, labels=vc.index, autopct="%1.1f%%",
                           colors=["#e91e8c","#1e90ff"], startangle=90,
                           wedgeprops=dict(edgecolor="white", linewidth=2),
                           textprops=dict(fontsize=11))
                    ax.set_title("Gender Distribution")
                    st.pyplot(fig, use_container_width=True); plt.close()

            if "school_level" in df_eda.columns:
                with d2:
                    fig, ax = plt.subplots(figsize=(4, 3.5))
                    vc = df_eda["school_level"].value_counts().reindex(
                        ["Primary","JSS","SSS"], fill_value=0)
                    bars = ax.bar(vc.index, vc.values,
                                  color=["#26a96c","#f4c430","#e53e3e"],
                                  edgecolor="white", linewidth=1.5)
                    for bar in bars:
                        ax.text(bar.get_x()+bar.get_width()/2,
                                bar.get_height()+3, str(int(bar.get_height())),
                                ha="center", fontsize=11, fontweight="bold")
                    ax.set_title("School Level Distribution")
                    ax.set_ylabel("Students"); ax.grid(axis="y", alpha=0.4)
                    st.pyplot(fig, use_container_width=True); plt.close()

            if "age" in df_eda.columns:
                with d3:
                    fig, ax = plt.subplots(figsize=(4, 3.5))
                    ax.hist(df_eda["age"].dropna(), bins=range(5,21),
                            color="#26a96c", edgecolor="white",
                            linewidth=0.8, alpha=0.85)
                    ax.axvline(df_eda["age"].mean(), color="#e53e3e",
                               linestyle="--", lw=1.5,
                               label=f"Mean: {df_eda['age'].mean():.1f}")
                    ax.set_title("Age Distribution")
                    ax.set_xlabel("Age (years)"); ax.set_ylabel("Count")
                    ax.legend(fontsize=10); ax.grid(axis="y", alpha=0.4)
                    st.pyplot(fig, use_container_width=True); plt.close()

            st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

            # ── Geography ──────────────────────────────────────────
            st.markdown("<div class='section-title'>Geographic Distribution</div>",
                        unsafe_allow_html=True)
            g1, g2 = st.columns(2)

            if "geopolitical_zone" in df_eda.columns:
                with g1:
                    fig, ax = plt.subplots(figsize=(5.5, 4))
                    vc = df_eda["geopolitical_zone"].value_counts()
                    colors_z = [PALETTE[i % len(PALETTE)] for i in range(len(vc))]
                    bars = ax.barh(vc.index[::-1], vc.values[::-1],
                                   color=colors_z[::-1], edgecolor="white", linewidth=1.2)
                    for bar in bars:
                        ax.text(bar.get_width()+1,
                                bar.get_y()+bar.get_height()/2,
                                str(int(bar.get_width())), va="center", fontsize=11)
                    ax.set_title("Students by Geopolitical Zone")
                    ax.set_xlabel("Number of Students")
                    ax.grid(axis="x", alpha=0.4)
                    plt.tight_layout()
                    st.pyplot(fig, use_container_width=True); plt.close()

            if "location_type" in df_eda.columns:
                with g2:
                    fig, ax = plt.subplots(figsize=(5.5, 4))
                    vc = df_eda["location_type"].value_counts()
                    ax.pie(vc, labels=vc.index, autopct="%1.1f%%",
                           colors=["#26a96c","#f4c430"], startangle=90,
                           explode=[0.04]*len(vc),
                           wedgeprops=dict(edgecolor="white", linewidth=2),
                           textprops=dict(fontsize=11))
                    ax.set_title("Urban vs Rural Students")
                    st.pyplot(fig, use_container_width=True); plt.close()

            st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

            # ── Socioeconomic ──────────────────────────────────────
            st.markdown("<div class='section-title'>Socioeconomic Indicators</div>",
                        unsafe_allow_html=True)
            s1, s2, s3 = st.columns(3)

            if "household_income_quintile" in df_eda.columns:
                with s1:
                    fig, ax = plt.subplots(figsize=(4, 3.5))
                    vc = df_eda["household_income_quintile"].value_counts().sort_index()
                    bars = ax.bar([f"Q{q}" for q in vc.index], vc.values,
                                  color=sns.color_palette("RdYlGn_r", len(vc)),
                                  edgecolor="white", linewidth=1.2)
                    for bar in bars:
                        ax.text(bar.get_x()+bar.get_width()/2,
                                bar.get_height()+1, str(int(bar.get_height())),
                                ha="center", fontsize=11, fontweight="bold")
                    ax.set_title("Income Quintile (Q1=Poorest)")
                    ax.set_ylabel("Students"); ax.grid(axis="y", alpha=0.4)
                    st.pyplot(fig, use_container_width=True); plt.close()

            if "fee_payment_pct" in df_eda.columns:
                with s2:
                    fig, ax = plt.subplots(figsize=(4, 3.5))
                    ax.hist(df_eda["fee_payment_pct"].dropna(), bins=10,
                            color="#f4c430", edgecolor="white",
                            linewidth=0.8, alpha=0.9)
                    ax.axvline(50, color="#e53e3e", linestyle="--",
                               lw=1.5, label="50% paid line")
                    ax.set_title("School Fee Payment (%)")
                    ax.set_xlabel("% of Fees Paid"); ax.set_ylabel("Count")
                    ax.legend(fontsize=10); ax.grid(axis="y", alpha=0.4)
                    st.pyplot(fig, use_container_width=True); plt.close()

            if all(c in df_eda.columns for c in
                   ["child_labour_involved","early_marriage_risk"]):
                with s3:
                    fig, ax = plt.subplots(figsize=(4, 3.5))
                    cl_yes = df_eda["child_labour_involved"].sum()
                    em_yes = df_eda["early_marriage_risk"].sum()
                    pcts   = [c/len(df_eda)*100 for c in [cl_yes, em_yes]]
                    bars   = ax.barh(["Child Labour","Early Marriage Risk"], pcts,
                                     color=["#e53e3e","#dd6b20"],
                                     edgecolor="white", linewidth=1.2)
                    for bar, c in zip(bars, [cl_yes, em_yes]):
                        ax.text(bar.get_width()+0.3,
                                bar.get_y()+bar.get_height()/2,
                                f"{int(c)} ({bar.get_width():.1f}%)",
                                va="center", fontsize=11)
                    ax.set_title("High-Risk Social Indicators")
                    ax.set_xlabel("% of Students")
                    ax.set_xlim(0, max(pcts)*1.4+5)
                    ax.grid(axis="x", alpha=0.4)
                    st.pyplot(fig, use_container_width=True); plt.close()

            st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

            # ── Academic ───────────────────────────────────────────
            st.markdown("<div class='section-title'>Academic Performance</div>",
                        unsafe_allow_html=True)
            a1, a2, a3 = st.columns(3)

            if "attendance_rate_pct" in df_eda.columns:
                with a1:
                    fig, ax = plt.subplots(figsize=(4, 3.5))
                    data_att = df_eda["attendance_rate_pct"].dropna()
                    ax.hist(data_att, bins=20, color="#26a96c",
                            edgecolor="white", linewidth=0.8, alpha=0.85)
                    ax.axvline(60, color="#e53e3e", linestyle="--",
                               lw=1.5, label="60% warning")
                    ax.axvline(data_att.mean(), color="#f4c430", linestyle="-",
                               lw=1.5, label=f"Mean: {data_att.mean():.1f}%")
                    ax.set_title("Attendance Rate Distribution")
                    ax.set_xlabel("Attendance (%)"); ax.set_ylabel("Count")
                    ax.legend(fontsize=10); ax.grid(axis="y", alpha=0.4)
                    st.pyplot(fig, use_container_width=True); plt.close()

            if "avg_term_test_score" in df_eda.columns:
                with a2:
                    fig, ax = plt.subplots(figsize=(4, 3.5))
                    data_sc = df_eda["avg_term_test_score"].dropna()
                    ax.hist(data_sc, bins=20, color="#2b6cb0",
                            edgecolor="white", linewidth=0.8, alpha=0.85)
                    ax.axvline(40, color="#e53e3e", linestyle="--",
                               lw=1.5, label="40-mark threshold")
                    ax.axvline(data_sc.mean(), color="#f4c430", linestyle="-",
                               lw=1.5, label=f"Mean: {data_sc.mean():.1f}")
                    ax.set_title("Test Score Distribution")
                    ax.set_xlabel("Average Test Score"); ax.set_ylabel("Count")
                    ax.legend(fontsize=10); ax.grid(axis="y", alpha=0.4)
                    st.pyplot(fig, use_container_width=True); plt.close()

            if "score_trend" in df_eda.columns:
                with a3:
                    fig, ax = plt.subplots(figsize=(4, 3.5))
                    vc = df_eda["score_trend"].value_counts().reindex(
                        ["Improving","Stable","Declining"], fill_value=0)
                    bars = ax.bar(vc.index, vc.values,
                                  color=["#26a96c","#f4c430","#e53e3e"],
                                  edgecolor="white", linewidth=1.5)
                    for bar in bars:
                        ax.text(bar.get_x()+bar.get_width()/2,
                                bar.get_height()+1, str(int(bar.get_height())),
                                ha="center", fontsize=11, fontweight="bold")
                    ax.set_title("Academic Score Trend")
                    ax.set_ylabel("Students"); ax.grid(axis="y", alpha=0.4)
                    st.pyplot(fig, use_container_width=True); plt.close()

            st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

            # ── Correlation heatmap ────────────────────────────────
            st.markdown("<div class='section-title'>Feature Correlation Heatmap</div>",
                        unsafe_allow_html=True)
            numeric_eda = df_eda.select_dtypes(include=np.number)
            if len(numeric_eda.columns) >= 3:
                fig, ax = plt.subplots(figsize=(10, 7))
                mask = np.triu(np.ones_like(numeric_eda.corr(), dtype=bool))
                sns.heatmap(numeric_eda.corr(), mask=mask, annot=True, fmt=".2f",
                            cmap="RdBu_r", center=0, linewidths=0.5,
                            annot_kws={"size": 10}, vmin=-1, vmax=1, ax=ax)
                ax.set_title("Correlation Matrix — Numeric Features",
                             fontsize=13, fontweight="bold")
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True); plt.close()

            st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)
            st.download_button(
                "Download Dataset as CSV",
                data=df_eda.to_csv(index=False).encode("utf-8"),
                file_name=f"scholarsafe_eda_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv",
            )

        except Exception as e:
            st.error(f"Error loading file: {e}")

    else:
        st.markdown("""
        <div style='text-align:center; padding:4rem 2rem; color:#3d4a3e;'>
          <div style='font-size:4rem; margin-bottom:1rem'>📊</div>
          <div style='font-family:Syne,sans-serif; font-size:1.5rem;
                      font-weight:700; color:#0a3d2e; margin-bottom:0.5rem'>
            Upload a dataset to explore
          </div>
          <div style='font-size:1.12rem; color:#6b7c6c; max-width:460px; margin:0 auto'>
            The Data Explorer will automatically generate charts for demographics,
            geography, socioeconomic indicators, academic performance, and feature
            correlations — with no response column needed.
          </div>
        </div>
        """, unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════
#  PAGE 3 — ABOUT & GUIDE
# ═════════════════════════════════════════════════════════════════
elif "About & Guide" in page:

    st.markdown("""
    <div class='hero'>
      <div class='hero-badge'>Documentation & User Guide</div>
      <div class='hero-title'>About ScholarSafe Nigeria</div>
      <div class='hero-subtitle'>
        Everything you need to know to use this tool effectively in your school.
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='section-title'>What Is This Tool?</div>",
                unsafe_allow_html=True)
    wc1, wc2, wc3 = st.columns(3)
    for col, (icon, title, desc) in zip(
        [wc1, wc2, wc3],
        [
            ("🤖", "AI-Powered",
             "Uses a trained Random Forest machine learning model to predict which students are most likely to drop out — weeks before it happens."),
            ("🇳🇬", "Built for Nigeria",
             "Trained on Nigerian school data with Nigerian-specific dropout drivers: child labour, early marriage, Boko Haram displacement, fee payment cycles, and seasonal attendance."),
            ("👩🏽‍🏫", "Designed for Teachers",
             "No technical knowledge required. Upload a CSV or fill a form, and get colour-coded risk scores with plain-language action recommendations."),
        ]
    ):
        with col:
            st.markdown(f"""<div class='about-card'>
              <div class='about-icon'>{icon}</div>
              <h4>{title}</h4>
              <p style='color:#3d4a3e; margin:0'>{desc}</p>
            </div>""", unsafe_allow_html=True)

    st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Model Performance</div>",
                unsafe_allow_html=True)
    mp1, mp2, mp3, mp4 = st.columns(4)
    for col, (val, label, color) in zip(
        [mp1, mp2, mp3, mp4],
        [("91.7%","Test Accuracy","#26a96c"),
         ("0.827","ROC-AUC Score","#2b6cb0"),
         ("0.80","F1 Score","#dd6b20"),
         ("1,200","Training Records","#0a3d2e")]
    ):
        with col:
            col.markdown(f"""<div class='metric-card'>
              <div class='metric-value' style='color:{color}'>{val}</div>
              <div class='metric-label'>{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""<div class='info-box'>
      <strong>Understanding the Risk Tiers:</strong><br>
      <strong>High Risk (≥50%)</strong> — Immediate intervention required. Counsellor visit + parent contact.<br>
      <strong>Medium Risk (30–49%)</strong> — Elevated concern. Schedule a check-in within a week.<br>
      <strong>Low Risk (&lt;30%)</strong> — Currently stable. Continue regular monitoring.
    </div>""", unsafe_allow_html=True)

    st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>How to Use This App</div>",
                unsafe_allow_html=True)
    st.markdown("""
    <div class='result-card'>
      <h3>Option A — Single Student Prediction</h3>
      <p style='color:#3d4a3e'>
        <span class='step-num'>1</span> Go to <strong>Home &amp; Predict</strong> page<br><br>
        <span class='step-num'>2</span> Select <strong>"Single Student (Manual Input)"</strong><br><br>
        <span class='step-num'>3</span> Fill in all fields across the 4 sections<br><br>
        <span class='step-num'>4</span> Click <strong>"Predict Dropout Risk"</strong><br><br>
        <span class='step-num'>5</span> View the risk score, gauge, risk factors, and recommended action<br><br>
        <span class='step-num'>6</span> Download the result as CSV
      </p>
    </div>
    <div class='result-card'>
      <h3>Option B — Bulk Prediction (Whole Class / School)</h3>
      <p style='color:#3d4a3e'>
        <span class='step-num'>1</span> Go to <strong>Home &amp; Predict</strong> page<br><br>
        <span class='step-num'>2</span> Select <strong>"Bulk Prediction (CSV Upload)"</strong><br><br>
        <span class='step-num'>3</span> Download the <strong>CSV Template</strong> and fill it with student records<br><br>
        <span class='step-num'>4</span> Upload the completed CSV<br><br>
        <span class='step-num'>5</span> Click <strong>"Run Bulk Prediction"</strong><br><br>
        <span class='step-num'>6</span> Review the colour-coded results table and charts<br><br>
        <span class='step-num'>7</span> Download the full enriched results as CSV
      </p>
    </div>
    <div class='result-card'>
      <h3>Option C — Data Explorer</h3>
      <p style='color:#3d4a3e'>
        <span class='step-num'>1</span> Go to <strong>Data Explorer</strong> page<br><br>
        <span class='step-num'>2</span> Upload any student CSV (no response column needed)<br><br>
        <span class='step-num'>3</span> Explore auto-generated charts across 5 categories:
        Demographics, Geography, Socioeconomic, Academic, and Correlations
      </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Required CSV Columns</div>",
                unsafe_allow_html=True)
    st.dataframe(pd.DataFrame({
        "Column": [
            "geopolitical_zone","location_type","age","gender","school_level",
            "school_type","household_income_quintile","fee_payment_pct",
            "distance_to_school_km","two_parent_household","parental_education_level",
            "child_labour_involved","early_marriage_risk","attendance_rate_pct",
            "avg_term_test_score","score_trend","consecutive_absences_days",
            "repeated_a_class","student_teacher_ratio","school_has_wash",
            "school_has_feeding_program","disruption_event_last_year",
        ],
        "Type": [
            "Text","Text","Integer","Text","Text","Text","Integer","Integer",
            "Float","Binary","Text","Binary","Binary","Float","Float","Text",
            "Integer","Binary","Text","Binary","Binary","Binary",
        ],
        "Accepted Values": [
            "North-West / North-East / North-Central / South-West / South-East / South-South",
            "Urban / Rural","5–20","Male / Female","Primary / JSS / SSS",
            "Public / Private / Mission/Community","1 (poorest) to 5 (richest)",
            "0–100","e.g. 2.5","1=Yes / 0=No",
            "None / Primary / Secondary / Tertiary",
            "1=Yes / 0=No","1=Yes / 0=No","0–100","0–100",
            "Improving / Stable / Declining","0–30","1=Yes / 0=No",
            "< 40:1 / 40–60:1 / > 60:1","1=Yes / 0=No","1=Yes / 0=No","1=Yes / 0=No",
        ],
    }), use_container_width=True, hide_index=True, height=560)

    st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align:center; padding:1.8rem; background:white;
                border-radius:12px; border:1px solid #c8dace;'>
      <div style='font-family:Syne,sans-serif; font-weight:800;
                  font-size:1.35rem; color:#0a3d2e; margin-bottom:0.4rem'>
        ScholarSafe Nigeria
      </div>
      <div style='font-size:1.05rem; color:#6b7c6c; line-height:1.7'>
        Built for the <strong>3MTT NextGen Cohort 4</strong> Knowledge Showcase · Education Pillar<br>
        Powered by Scikit-learn · Streamlit · Python<br><br>
        <em>"In Nigeria, a child doesn't drop out in one day.
        The signs appear weeks earlier. This tool gives teachers a superpower
        they've never had."</em>
      </div>
    </div>
    """, unsafe_allow_html=True)
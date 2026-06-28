"""
Digital Labour Market Intelligence Platform — Survey Analytics Dashboard
Main entry point for Streamlit application
"""

import streamlit as st
import sys
import os

# ── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Labour Market Intelligence — Analytics Dashboard",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Ensure local utils are importable ─────────────────────────────────────────
sys.path.insert(0, os.path.dirname(__file__))

# ── Navigation ────────────────────────────────────────────────────────────────
st.sidebar.image(
    "https://img.shields.io/badge/India%20Labour%20Market-Analytics%20Dashboard-blue?style=for-the-badge",
    use_container_width=True,
)
st.sidebar.title("📊 Navigation")
st.sidebar.markdown("---")

PAGE_OPTIONS = {
    "🏠 Overview": "overview",
    "📊 Descriptive Analytics": "descriptive",
    "🔍 Diagnostic Analytics": "diagnostic",
    "⚙️ Feature Engineering": "feature_engineering",
    "🤖 ML Models": "ml_models",
    "📈 EDA (Charts)": "eda",
    "📋 Findings & Validation": "findings",
}

selected_page = st.sidebar.radio("Go to", list(PAGE_OPTIONS.keys()))
page_key = PAGE_OPTIONS[selected_page]

st.sidebar.markdown("---")
st.sidebar.caption(
    "**Dataset:** India F&B Informal Labour Market Survey (N=1,000)\n\n"
    "**Segments:** Employer (280) · Worker (450) · Contractor (180) · Govt (90)\n\n"
    "**Objective:** Validate Digital Labour Market Intelligence Platform"
)

# ── Page Routing ──────────────────────────────────────────────────────────────
if page_key == "overview":
    st.title("🏗️ Digital Labour Market Intelligence Platform")
    st.subheader("Business Idea Validation — Analytics Dashboard")
    st.markdown(
        """
        This dashboard presents a **comprehensive multi-module analysis** of a synthetic survey 
        dataset collected from five stakeholder segments to validate the business hypothesis behind 
        a **Digital Labour Market Intelligence Platform** targeting India's informal F&B sector.

        ---

        ### Business Idea in Brief
        The platform enhances existing government and institutional labour databases by integrating 
        fragmented workforce information, introducing intelligent matching and labour market insights. 
        Rather than collecting primary data or relying on informal hiring channels, it leverages 
        **verified existing data** (eShram, NSDC, PMKVY) to generate:
        - **Demand-side signals** for MSE employers
        - **Supply-side signals** for blue-collar workers
        - **Analytical insights** for government agencies and PPP organisations
        - **Operational tools** for recruitment contractors

        ---

        ### Dashboard Modules
        | Module | What it covers |
        |--------|----------------|
        | 📊 Descriptive Analytics | Frequency distributions, cross-tabulations, summary statistics |
        | 🔍 Diagnostic Analytics | Segment deep-dives, hiring behaviour, pain points, bottlenecks |
        | ⚙️ Feature Engineering | Composite features (DRI, HDS, Trust Score), ML prep, outlier treatment |
        | 🤖 ML Models | KNN, Decision Tree, Random Forest, Gradient Boosted — prediction + evaluation |
        | 📈 EDA | Publication-quality charts — histograms, box plots, scatter, heatmap, radar |
        | 📋 Findings | Consolidated validation scorecard, GTM recommendations, business verdict |

        ---
        """
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Respondents", "1,000")
    col2.metric("Features in Dataset", "301 columns")
    col3.metric("Stakeholder Segments", "5")

    col4, col5, col6 = st.columns(3)
    col4.metric("ML Target Variable", "Platform Adoption (Binary)")
    col5.metric("ML Algorithms", "KNN · DT · RF · GBM")
    col6.metric("Engineered Features", "6 composite indices")

    st.info(
        "👈 Use the sidebar to navigate between modules. "
        "Start with **Descriptive Analytics** for an overview, then proceed sequentially."
    )

elif page_key == "descriptive":
    from pages.page1_descriptive import run
    run()

elif page_key == "diagnostic":
    from pages.page2_diagnostic import run
    run()

elif page_key == "feature_engineering":
    from pages.page3_feature_engineering import run
    run()

elif page_key == "ml_models":
    from pages.page4_ml_models import run
    run()

elif page_key == "eda":
    from pages.page5_eda import run
    run()

elif page_key == "findings":
    from pages.page6_findings import run
    run()

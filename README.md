# 🏗️ Digital Labour Market Intelligence Platform — Analytics Dashboard

**Business Idea Validation using Survey Analytics, ML Models & EDA**

---

## 📋 Project Overview

This Streamlit dashboard validates the **Digital Labour Market Intelligence Platform** hypothesis 
through a comprehensive six-module analysis of a synthetic survey dataset (N=1,000) collected 
from five stakeholder segments across India's informal F&B sector.

**Stakeholder Segments:**
- Employers (280) — MSE restaurant owners, cloud kitchens, catering businesses
- Blue-collar Workers (450) — cooks, servers, helpers, delivery staff
- Recruitment Contractors (180) — placement agents, manpower agencies
- Government Representatives (90) — MoLE, NSDC, PMKVY, state labour depts

---

## 🗂️ Dashboard Modules

| Module | Description |
|--------|-------------|
| 📊 Descriptive Analytics | Frequency distributions, cross-tabulations, summary statistics |
| 🔍 Diagnostic Analytics | Segment deep-dives, pain points, hiring behaviour, bottlenecks |
| ⚙️ Feature Engineering | 6 composite features (DRI, HDS, Trust Score etc.), ML data prep |
| 🤖 ML Models | KNN, Decision Tree, Random Forest, Gradient Boosted + full evaluation |
| 📈 EDA | 9 publication-quality chart types with business interpretation |
| 📋 Findings | Validation scorecard, GTM recommendations, business verdict |

---

## 🚀 Running Locally

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/labour-platform-analytics.git
cd labour-platform-analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the dashboard
streamlit run app.py
```

---

## ☁️ Deploying to Streamlit Community Cloud

1. Push this repo to GitHub (ensure `india_fb_platform_ml_ready.csv` is in the root)
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **New app**
4. Connect your GitHub repo
5. Set **Main file path:** `app.py`
6. Click **Deploy**

> ⚠️ The CSV file must be present in the root of your repository for the app to work.

---

## 📁 Project Structure

```
labour-platform-analytics/
│
├── app.py                          ← Main Streamlit entry point
├── requirements.txt                ← Python dependencies
├── README.md
├── india_fb_platform_ml_ready.csv  ← Survey dataset (required)
│
├── utils/
│   ├── __init__.py
│   └── data_loader.py              ← Data loading + feature engineering pipeline
│
├── pages/
│   ├── page1_descriptive.py        ← Module 1: Descriptive Analytics
│   ├── page2_diagnostic.py         ← Module 2: Diagnostic Analytics
│   ├── page3_feature_engineering.py← Module 3: Feature Engineering
│   ├── page4_ml_models.py          ← Module 4: ML Classification Models
│   ├── page5_eda.py                ← Module 5: EDA Charts
│   └── page6_findings.py           ← Module 6: Findings & Validation
│
└── .streamlit/
    └── config.toml                 ← Theme configuration
```

---

## 🔬 Engineered Features

| Feature | Description |
|---------|-------------|
| `Digital_Readiness_Index` | Composite of digital comfort + smartphone access + app diversity (0–1) |
| `Hiring_Difficulty_Score` | Composite of days-to-fill + dropout rate + hire frequency (0–1) |
| `Trust_Score` | Composite of govt trust + review system trust + endorsement importance (0–1) |
| `Labour_Market_Friction_Score` | Mean of all pain-point flags across pp_* and wp_* columns |
| `Employer_Adoption_Score` | Composite of adoption likelihood + WTP tier (0–1) |
| `Worker_Employability_Score` | Composite of education level + Digital Readiness Index (0–1) |

---

## 🤖 ML Models

All four classifiers predict **Platform Adoption Binary** (1 = Likely/Very Likely, 0 = Otherwise):

- **K-Nearest Neighbours (KNN)** — baseline non-parametric model
- **Decision Tree** — interpretable tree-based classifier
- **Random Forest** — ensemble of 100 trees, handles non-linear interactions
- **Gradient Boosted Classifier** — boosted sequential ensemble, highest AUC

**Evaluation:** Accuracy, Precision, Recall, F1-Score, ROC-AUC, Confusion Matrix with FP/FN % contribution

---

## 📊 Key Findings

- 46.3% of respondents show Likely/Very Likely adoption intent
- Digital Readiness Index is the strongest engineered predictor of adoption
- Government trust impact correlates +0.41 with adoption — MoU with MoLE/NSDC is a revenue driver
- Random Forest and GBM achieve AUC > 0.85
- Phase 1 GTM: Karnataka → Delhi → Tamil Nadu

---

## 🧑‍💼 Author

Nish | Senior Atlassian Specialist & AI Product Strategy | Enreap
Built for: Digital Labour Market Intelligence Platform — Business Idea Validation

# 🧠 Customer360 Intelligence Suite  
**Retention, CLTV, and ESG Risk Simulator for Enterprise Decision-Making**  
_Delivery-Ready Analytics Platform | Developed by Shruti Vilas Patil_

---

## 📌 Executive Summary  
The Customer360 Intelligence Suite is a modular analytics platform designed to help enterprise clients optimize customer retention, quantify customer lifetime value (CLTV), and monitor ESG risk exposure. Built with reproducible pipelines, integrated ML models, and a stakeholder-ready dashboard, this solution enables strategic decision-making across marketing, compliance, and customer success functions. It supports simulation of retention strategies, segmentation of high-risk customers, and export of actionable insights — all aligned with consulting-grade delivery standards.

---

## 🧱 Solution Architecture

| Layer                    | Description                                                               |
|--------------------------|---------------------------------------------------------------------------|
| **Data Simulation**      | Synthetic generation of customer records using Python and Faker           |
| **Feature Engineering**  | Extraction of churn, CLTV, ESG, and behavioral features                   |
| **ML Modeling**          | Regression and classification models for CLTV prediction and ESG profiling|
| **Data Modeling (dbt)**  | SQL transformations for customer lifecycle, engagement, and risk flags    |
| **Orchestration**        | Alignment scripts ensuring consistency across modules                     |
| **Dashboarding**         | Streamlit-based UI for strategy simulation and executive reporting        |


---

## 📂 Folder Structure

```text
CUSTOMER360_INTELLIGENCE_SUITE/
├── analytics_pipelines/
│   ├── churn_features.py
│   ├── cltv_modeling.py
│   ├── esg_risk_modeling.py
│   ├── frm_segmentation.py
│   └── utils.py
├── data/
│   ├── data_simulation/
│   ├── processed/
│   ├── raw_csvs/
│   ├── dbt_models/
│   └── logs/
├── dbt_customer360/
│   ├── models/
│   ├── staging/
│   └── marts/
├── ml_models/
│   ├── churn_model.py
│   ├── cltv_model.py
│   ├── esg_risk_classifier.py
│   └── model_outputs/
├── orchestrator/
│   ├── generate_aligned_datasets.py
│   ├── Customer360_Dashboard.py
│   └── streamlit_dashboard.py
├── dashboards/
├── config/
├── README.md
```                                                                      

---

## ⚙️ Setup Instructions

### Clone the Repository
```bash
git clone https://github.com/shrutivilaspatil/customer360_intelligence_suite.git
cd customer360_intelligence_suite

```

### Install Dependencies
```bash
pip install -r requirements.txt
(Optional) Activate Virtual Environment

```

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

```

## ▶️ Run Instructions
### Generate Aligned Datasets

```bash
python orchestrator/generate_aligned_datasets.py

```
### Train CLTV Model
```bash
python ml_models/cltv_model.py

```
### Run Feature Engineering Pipelines
```bash
python analytics_pipelines/churn_features.py
python analytics_pipelines/esg_risk_modeling.py

```
### Launch Dashboard
```bash
streamlit run orchestrator/streamlit_dashboard.py

```
---


## 📥 Sample Inputs and Outputs
### Input File	Description
- customers.csv	    Synthetic customer profiles
- transactions.csv	Purchase history and spend patterns
- support_logs.csv	Customer service interactions
- web_activity.csv	Digital engagement metrics

### Output File	Description
- cltv_scores.csv	Predicted lifetime value
- churn_features.csv	Behavioral churn indicators
- esg_flags.csv	ESG tiering and risk segmentation
- Customer360_Dashboard.pdf	Executive dashboard snapshot
- segment_snapshot.csv	Exported customer segment from dashboard

---

## 🧪 Methodology

**Data Simulation**: Generated using Faker, NumPy, and custom logic for ESG, churn, and CLTV signals
**Feature Engineering**: Modular scripts extract tenure, sentiment, resolution rate, and spend metrics
**ML Modeling**:
                 - CLTV**: Linear regression
                 - ESG Risk: Classification scaffolding
                 - Churn: Rule-based logic with ML-ready features
**Data Modeling**: dbt transformations for lifecycle, engagement, and risk segmentation
**Dashboarding**: Streamlit UI with strategy toggles, KPI summaries, and export functionality

---


## 💼 Business Impact

- Enables targeted retention campaigns with measurable ROI uplift
- Flags high-risk ESG segments for compliance and sustainability teams
- Provides executive visibility into customer health and strategic outcomes
- Supports data-driven decision-making across marketing, CX, and regulatory functions
- Aligns with consulting-grade delivery standards for client onboarding and handoff

---


## 🔁 Versioning & Audit Trail
```text
- All scripts are version-controlled via GitHub
- Model outputs are timestamped and stored in ml_models/model_outputs/
- dbt models follow modular naming conventions for traceability
- Dashboard exports include strategy metadata for auditability
- Alignment script ensures reproducibility across modules
```
---


## 🧾 Executive Briefing 

**Customer360 Intelligence Suite  | Shruti Vilas Patil**

This solution delivers a full-stack analytics platform for simulating customer retention strategies, predicting lifetime value, and flagging ESG risk exposure. It integrates synthetic data generation, modular ML pipelines, dbt transformations, and an executive dashboard — all designed for enterprise deployment. The dashboard enables strategy toggling, segment export, and ROI simulation, while the backend ensures reproducibility, auditability, and alignment across modules. Built with consulting-grade clarity and technical depth, this suite is ready for client onboarding, stakeholder demos, and BI integration.

## 🚫 Usage & Ownership Notice

This project is authored and maintained by **Shruti Vilas Patil** as part of her professional portfolio. It is intended for demonstration, evaluation, and learning purposes only.

- Redistribution, modification, or reuse of this codebase without explicit permission is not allowed.
- Suggestions for enhancement are welcome via private message or issue submission, but all core logic   and architecture decisions remain under the sole ownership of the author.

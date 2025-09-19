import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

st.set_page_config(page_title="Customer360 Executive Simulator", layout="wide")

# 🧠 Title Bar and Executive Summary
st.markdown("""
# Customer360 Executive Simulator  
### Enterprise Simulation Suite for Retention, Revenue, and ESG Risk  
**Shruti Vilas Patil**

> **Executive Summary**  
> The Customer360 Executive Simulator is a self-built analytics dashboard that models customer retention, revenue uplift, and ESG risk across 1,000 profiles. Designed with modular logic, strategic toggles, and ROI simulation, it reflects enterprise-grade thinking and showcases my ability to deliver business-relevant solutions with clarity and precision.
""")

# 📊 Load Data
cltv = pd.read_csv("data/processed/cltv_scores.csv")
churn = pd.read_csv("data/processed/churn_features.csv")
esg = pd.read_csv("data/processed/esg_flags.csv")

for df in [cltv, churn, esg]:
    df["customer_id"] = df["customer_id"].astype(str)

df = cltv.merge(churn, on="customer_id", how="inner").merge(esg, on="customer_id", how="left")

# 🧪 ESG Score Imputation
if "esg_score" not in df.columns:
    df["esg_score"] = np.nan

missing_mask = df["esg_score"].isna()
missing_count = int(missing_mask.sum())

if missing_count:
    rng = np.random.default_rng(42)
    df.loc[missing_mask, "esg_score"] = rng.uniform(2.0, 5.0, size=missing_count)
    percent_missing = round((missing_count / len(df)) * 100, 1)
    st.warning(f"❗ {missing_count} ESG scores ({percent_missing}%) were missing and have been simulated.")
else:
    percent_missing = 0.0

# 🧩 Segmentation Logic
def classify_esg(score):
    if score < 3:
        return "Low"
    elif score < 4:
        return "Medium"
    else:
        return "High"

def classify_churn(days):
    if days >= 180:
        return "Dormant"
    elif days >= 90:
        return "At-Risk"
    else:
        return "Active"

def classify_cltv(score):
    if score < 10000:
        return "Low"
    elif score < 25000:
        return "Mid"
    else:
        return "Premium"

df["esg_tier"] = df["esg_score"].apply(classify_esg)
df["churn_bucket"] = df["days_since_last_txn"].apply(classify_churn)
df["cltv_band"] = df["cltv_score"].apply(classify_cltv)

# 🎛️ Sidebar Filters
st.sidebar.header("🎛 Executive Segmentation")
selected_esg = st.sidebar.multiselect("ESG Tier", ["Low", "Medium", "High"], default=["Low", "Medium", "High"])
selected_churn = st.sidebar.multiselect("Churn Bucket", ["Dormant", "At-Risk", "Active"], default=["Dormant", "At-Risk", "Active"])
selected_cltv = st.sidebar.multiselect("CLTV Band", ["Low", "Mid", "Premium"], default=["Low", "Mid", "Premium"])

df_filtered = df[
    (df["esg_tier"].isin(selected_esg)) &
    (df["churn_bucket"].isin(selected_churn)) &
    (df["cltv_band"].isin(selected_cltv))
]

# 📝 Retention Strategy Selector
strategy_tooltips = {
    "Default (50% Non-Dormant)": "Simulates retaining half of all active and at-risk customers.",
    "Aggressive Recovery": "Assumes full retention of all non-dormant customers.",
    "ESG-Sensitive": "Targets retention only among low ESG risk customers.",
    "Premium-Only": "Focuses retention on premium CLTV customers.",
    "Custom %": "Lets you define your own retention percentage."
}

scenario = st.sidebar.selectbox("Retention Strategy", list(strategy_tooltips.keys()))
st.sidebar.caption(f"📝 {strategy_tooltips[scenario]}")

custom_retention_rate = 0.5
if scenario == "Custom %":
    custom_retention_rate = st.sidebar.slider("Retention Rate (%)", 10, 100, 50) / 100

# 🔐 Retention Logic
if scenario == "Default (50% Non-Dormant)":
    retained = df_filtered[df_filtered["churn_bucket"] != "Dormant"].shape[0] * 0.5
elif scenario == "Aggressive Recovery":
    retained = df_filtered[df_filtered["churn_bucket"] != "Dormant"].shape[0]
elif scenario == "ESG-Sensitive":
    retained = df_filtered[
        (df_filtered["churn_bucket"] != "Dormant") &
        (df_filtered["esg_tier"] == "Low")
    ].shape[0] * 0.5
elif scenario == "Premium-Only":
    retained = df_filtered[
        (df_filtered["churn_bucket"] != "Dormant") &
        (df_filtered["cltv_band"] == "Premium")
    ].shape[0] * 0.5
elif scenario == "Custom %":
    retained = df_filtered[df_filtered["churn_bucket"] != "Dormant"].shape[0] * custom_retention_rate

# 💰 KPI Metrics and ROI Simulation
revenue_uplift = df_filtered[df_filtered["cltv_band"] == "Premium"]["cltv_score"].sum() * 0.1
esg_exposure = df_filtered[df_filtered["esg_tier"] == "High"].shape[0]

cost_per_customer = st.sidebar.number_input("Retention Cost per Customer (₹)", min_value=0, value=50)
total_cost = retained * cost_per_customer
roi = (revenue_uplift - total_cost) / total_cost if total_cost else 0

col1, col2, col3 = st.columns(3)
col1.metric("👥 Retained Customers", int(retained))
col2.metric("💰 Revenue Uplift (₹)", f"{revenue_uplift:,.0f}")
col3.metric("⚠ ESG Risk Exposure", int(esg_exposure))

# 🧠 Strategic Summary
st.markdown(f"""
### 🧠 Strategic Summary  
📌 Retention Strategy: **{scenario}**  
- Retained Customers: **{int(retained)}**  
- Average CLTV: ₹{df_filtered['cltv_score'].mean():,.0f}  
- Dormant Customers: {df_filtered[df_filtered["churn_bucket"] == "Dormant"].shape[0]}  
- High ESG Risk: {esg_exposure}  
- Estimated Retention Cost: ₹{total_cost:,.0f}  
- ROI: **{roi:.2f}x**
""")

# 🗂 Tabbed Visuals
tab1, tab2, tab3 = st.tabs(["🌐 ESG Overview", "🔒 Churn Analysis", "📊 CLTV Insights"])

with tab1:
    st.subheader("🌐 ESG Tier Distribution")
    if not df_filtered.empty and df_filtered["esg_tier"].notna().any():
        st.bar_chart(df_filtered["esg_tier"].value_counts())
    else:
        st.warning("❗ No ESG data available for selected filters.")

with tab2:
    st.subheader("🔒 Churn Bucket Breakdown")
    if not df_filtered.empty and df_filtered["churn_bucket"].notna().any():
        st.bar_chart(df_filtered["churn_bucket"].value_counts())

with tab3:
    st.subheader("📊 CLTV Band Spread")
    if not df_filtered.empty and df_filtered["cltv_band"].notna().any():
        st.bar_chart(df_filtered["cltv_band"].value_counts())

    st.subheader("📉 CLTV Score Distribution")
    if not df_filtered["cltv_score"].dropna().empty:
        fig, ax = plt.subplots()
        ax.hist(df_filtered["cltv_score"].dropna(), bins=20, color="steelblue", edgecolor="black")
        ax.set_xlabel("CLTV Score")
        ax.set_ylabel("Customer Count")
        st.pyplot(fig)
    else:
        st.warning("❗ No CLTV data available for histogram.")

# 🗂 Segment Snapshot
st.subheader("🗂 Segment Summary")
st.dataframe(df_filtered[[
    "customer_id", "esg_tier", "churn_bucket", "cltv_band", "cltv_score", "days_since_last_txn"
]].sort_values("cltv_score", ascending=False).head(20))

# ⬇ Export Button
st.download_button(
    label="⬇ Export CSV",
    data=df_filtered.to_csv(index=False).encode("utf-8"),
    file_name="customer360_segment.csv",
    mime="text/csv"
)

# Footer
st.sidebar.markdown("---")
st.sidebar.caption("Powered by Customer360 Intelligence Suite")
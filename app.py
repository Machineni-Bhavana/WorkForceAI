import streamlit as st

from utils.charts import apply_theme
apply_theme()

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="WorkForceAI",
    page_icon="assets/logo.png",
    layout="wide"
)

# -------------------------------------------------------
# LOAD CSS
# -------------------------------------------------------

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# -------------------------------------------------------
# SIDEBAR
# -------------------------------------------------------

st.sidebar.image(
    "assets/logo.png",
    width=120
)

st.sidebar.markdown(
    """
    <div style="font-family:'Fraunces',serif;font-weight:600;font-size:22px;margin-top:8px;">
        WorkForceAI
    </div>
    <div style="font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.08em;
                text-transform:uppercase;color:#626A7D;margin-bottom:18px;">
        Workforce Intelligence Suite
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown("""
<div style="font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.1em;
            text-transform:uppercase;color:#626A7D;margin-bottom:10px;">
    Modules
</div>

🏠&nbsp;&nbsp;Dashboard

👤&nbsp;&nbsp;Employee Prediction

📂&nbsp;&nbsp;Batch Prediction

📊&nbsp;&nbsp;Analytics

💰&nbsp;&nbsp;Cost Estimator

🎯&nbsp;&nbsp;What-if Simulator

🤖&nbsp;&nbsp;AI Advisor

📜&nbsp;&nbsp;Prediction History
""", unsafe_allow_html=True)

st.sidebar.markdown("<hr>", unsafe_allow_html=True)
st.sidebar.markdown(
    "<div style='font-size:12px;color:#626A7D;'>Model: AdaBoost · v1.0<br>Data refreshed hourly</div>",
    unsafe_allow_html=True
)

# -------------------------------------------------------
# HERO SECTION
# -------------------------------------------------------

st.markdown(
    """
    <div style='text-align:center;margin-top:8px;'>
        <div class='eyebrow' style='justify-content:center;'>AI-Powered HR Analytics</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    "<div class='main-title'>WorkForceAI</div>",
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='sub-title'>
    Predict attrition risk, quantify its cost, and act on it — a single platform
    that turns workforce data into retention decisions.
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='pill-row'>
        <div class='pill success'><span class='dot'></span>85.03% Model Accuracy</div>
        <div class='pill info'><span class='dot'></span>8 Modules</div>
        <div class='pill'><span class='dot'></span>37 Engineered Features</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.divider()

# -------------------------------------------------------
# HERO MESSAGE
# -------------------------------------------------------


# -------------------------------------------------------
# KPI SECTION
# -------------------------------------------------------

st.markdown("<div class='eyebrow'>Platform Overview</div>", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Models", "1", "AdaBoost")

with c2:
    st.metric("Accuracy", "85.03%", "+3.2%")

with c3:
    st.metric("Features", "22", "+7 Engineered")

with c4:
    st.metric("Modules", "6", "Enterprise")

st.divider()

# -------------------------------------------------------
# FEATURES
# -------------------------------------------------------

st.markdown("<div class='eyebrow'>Platform Features</div>", unsafe_allow_html=True)

row1, row2 = st.columns(2)

with row1:
    st.markdown("""
<div class='card'>

## 👤 Employee Prediction

Predict employee attrition using AI.

✔ Probability

✔ Risk Level

✔ Recommendations

</div>
""", unsafe_allow_html=True)

with row2:
    st.markdown("""
<div class='card'>

## 📂 Batch Analysis

Analyze thousands of employees.

✔ Upload CSV

✔ Download Results

✔ Workforce Summary

</div>
""", unsafe_allow_html=True)



row4, row5 = st.columns(2)


with row4:
    st.markdown("""
<div class='card'>

## 💰 Cost Estimator

Estimate business loss due to attrition.

✔ Replacement Cost

✔ Savings

✔ ROI

</div>
""", unsafe_allow_html=True)

with row5:
    st.markdown("""
<div class='card'>

## 🤖 AI HR Advisor

Receive intelligent HR recommendations.

✔ Retention Strategy

✔ Risk Analysis

✔ Decision Support

</div>
""", unsafe_allow_html=True)

st.divider()

# -------------------------------------------------------
# TECH STACK
# -------------------------------------------------------

st.markdown("<div class='eyebrow'>Technology Stack</div>", unsafe_allow_html=True)

tech1, tech2, tech3, tech4 = st.columns(4)

tech1.info("""
### Machine Learning

AdaBoost

SMOTE

Scikit-Learn
""")

tech2.info("""
### Frontend

Streamlit

Plotly

CSS
""")

tech3.info("""
### Backend

Python

SQLite

Joblib
""")

tech4.info("""
### Analytics

Pandas

NumPy

Feature Engineering
""")

st.divider()

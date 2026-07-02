import streamlit as st
import pandas as pd
import joblib

from utils.preprocessing import create_features

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Batch Prediction",
    page_icon="📂",
    layout="wide"
)

# ==========================================================
# LOAD CSS
# ==========================================================

with open("assets/style.css") as f:

    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ==========================================================
# LOAD MODEL
# ==========================================================

@st.cache_resource
def load_model():

    return joblib.load(
        "model/employee_attrition_model.pkl"
    )

model = load_model()

# ==========================================================
# HEADER
# ==========================================================

st.markdown("""
<div class='main-title'>
📂 Batch Employee Prediction
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='sub-title'>
Predict attrition for an entire workforce in one click.
</div>
""", unsafe_allow_html=True)

st.divider()

# ==========================================================
# FILE UPLOAD
# ==========================================================

uploaded_file = st.file_uploader(

    "Upload Employee CSV",

    type=["csv"]

)

if uploaded_file is None:

    st.info("Please upload an employee dataset.")

    st.stop()

# ==========================================================
# LOAD DATA
# ==========================================================

df = pd.read_csv(uploaded_file)

st.success("Dataset Uploaded Successfully")

st.subheader("Dataset Preview")

st.dataframe(

    df.head(),

    use_container_width=True

)

st.write("")

c1, c2, c3 = st.columns(3)

c1.metric(

    "Employees",

    len(df)

)

c2.metric(

    "Features",

    len(df.columns)

)

c3.metric(

    "Missing Values",

    df.isna().sum().sum()

)

st.divider()

# ==========================================================
# FEATURE ENGINEERING
# ==========================================================

try:

    processed_df = create_features(df.copy())

except Exception as e:

    st.error(f"Feature Engineering Error:\n{e}")

    st.stop()

# ==========================================================
# BATCH PREDICTION
# ==========================================================

if st.button(
    "🚀 Run Batch Prediction",
    use_container_width=True
):

    with st.spinner("Analyzing employees..."):

        predictions = model.predict(processed_df)

        probabilities = model.predict_proba(processed_df)

    # ======================================================
    # SAVE RESULTS
    # ======================================================

    results = df.copy()

    results["Prediction"] = predictions

    results["Leave Probability (%)"] = (
        probabilities[:,1] * 100
    ).round(2)

    results["Stay Probability (%)"] = (
        probabilities[:,0] * 100
    ).round(2)

    results["Prediction"] = results["Prediction"].map({

        0:"Stay",

        1:"Leave"

    })

    # ======================================================
    # RISK LEVEL
    # ======================================================

    def classify(prob):

        if prob < 30:

            return "🟢 LOW"

        elif prob < 70:

            return "🟡 MEDIUM"

        else:

            return "🔴 HIGH"

    results["Risk"] = results[
        "Leave Probability (%)"
    ].apply(classify)

    st.success("Prediction Completed Successfully")

    st.divider()

    # ======================================================
    # KPI
    # ======================================================

    total = len(results)

    leave = len(

        results[
            results["Prediction"]=="Leave"
        ]

    )

    stay = len(

        results[
            results["Prediction"]=="Stay"
        ]

    )

    high = len(

        results[
            results["Risk"]=="🔴 HIGH"
        ]

    )

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(

        "Employees",

        total

    )

    c2.metric(

        "Likely Leave",

        leave

    )

    c3.metric(

        "Likely Stay",

        stay

    )

    c4.metric(

        "High Risk",

        high

    )

    st.divider()

    # ======================================================
    # RESULTS TABLE
    # ======================================================

    st.subheader("Prediction Results")

    st.dataframe(

        results,

        use_container_width=True

    )

    st.divider()

# ==========================================================
# DOWNLOAD REPORT
# ==========================================================

    csv = results.to_csv(index=False)

    st.download_button(

        "📥 Download Prediction Report",

        csv,

        file_name="Batch_Prediction_Report.csv",

        mime="text/csv",

        use_container_width=True

    )

    st.divider()

# ==========================================================
# FOOTER
# ==========================================================

    st.caption(

        "WorkForceAI • Batch Prediction"

    )


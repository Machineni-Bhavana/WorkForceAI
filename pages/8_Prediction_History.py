import streamlit as st
import pandas as pd

from utils.database import (
    load_history,
    delete_prediction,
    clear_history
)

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(

    page_title="Prediction History",

    page_icon="📜",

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
# HEADER
# ==========================================================

st.markdown("""

<div class="main-title">

📜 Prediction History

</div>

""",unsafe_allow_html=True)

st.markdown("""

<div class="sub-title">

View every employee prediction stored in the database

</div>

""",unsafe_allow_html=True)

st.divider()

# ==========================================================
# LOAD DATABASE
# ==========================================================

history = load_history()

# ==========================================================
# EMPTY DATABASE
# ==========================================================

if history.empty:

    st.info("No predictions found.")

    st.stop()

# ==========================================================
# KPI CARDS
# ==========================================================

total = len(history)

high = len(

    history[history["risk"]=="🔴 HIGH"]

)

avg = history["probability"].mean()

latest = history.iloc[0]["employee_id"]

c1,c2,c3,c4 = st.columns(4)

c1.metric(

    "Total Predictions",

    total

)

c2.metric(

    "High Risk",

    high

)

c3.metric(

    "Average Probability",

    f"{avg:.2f}%"

)

c4.metric(

    "Latest",

    latest

)

st.divider()

# ==========================================================
# FILTERS
# ==========================================================

col1,col2 = st.columns(2)

with col1:

    employee_search = st.text_input(

        "Search Employee ID"

    )

with col2:

    risk_filter = st.selectbox(

        "Risk Filter",

        [

            "All",

            "🟢 LOW",

            "🟡 MEDIUM",

            "🔴 HIGH"

        ]

    )

filtered = history.copy()

if employee_search:

    filtered = filtered[

        filtered["employee_id"]

        .str.contains(

            employee_search,

            case=False

        )

    ]

if risk_filter!="All":

    filtered = filtered[

        filtered["risk"]==risk_filter

    ]

st.divider()

# ==========================================================
# TABLE
# ==========================================================

st.subheader("Prediction History")

st.dataframe(

    filtered,

    use_container_width=True,

    hide_index=True

)

st.divider()

# ==========================================================
# DOWNLOAD HISTORY
# ==========================================================

st.subheader("📥 Export History")

csv = filtered.to_csv(index=False)

st.download_button(
    label="⬇ Download History as CSV",
    data=csv,
    file_name="prediction_history.csv",
    mime="text/csv",
    use_container_width=True
)

st.divider()



# ==========================================================
# DELETE RECORD
# ==========================================================

st.subheader("🗑 Delete Prediction")

ids = history["id"].tolist()

record = st.selectbox(

    "Select Record ID",

    ids

)

col1, col2 = st.columns(2)

with col1:

    if st.button(

        "Delete Selected",

        use_container_width=True

    ):

        delete_prediction(record)

        st.success(

            "Prediction deleted successfully."

        )

        st.rerun()

with col2:

    if st.button(

        "Clear Entire History",

        use_container_width=True

    ):

        clear_history()

        st.success(

            "History cleared successfully."

        )

        st.rerun()

st.divider()

# ==========================================================
# FOOTER
# ==========================================================

st.caption(

    "WorkForceAI • Prediction History"

)


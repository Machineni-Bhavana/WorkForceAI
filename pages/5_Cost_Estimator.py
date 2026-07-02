import streamlit as st
import plotly.graph_objects as go
from utils.charts import apply_theme
apply_theme()

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(

    page_title="Cost Estimator",

    page_icon="💰",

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

<div class='main-title'>

💰 Employee Attrition Cost Estimator

</div>

""",unsafe_allow_html=True)

st.markdown("""

<div class='sub-title'>

Estimate the financial impact of employee attrition.

</div>

""",unsafe_allow_html=True)

st.divider()

# ==========================================================
# INPUTS
# ==========================================================

left,right = st.columns(2)

with left:

    employees_leaving = st.slider(

        "Expected Employees Leaving",

        1,

        500,

        25

    )

    replacement_cost = st.number_input(

        "Replacement Cost Per Employee (₹)",

        min_value=50000,

        max_value=5000000,

        value=800000,

        step=50000

    )

with right:

    hiring_cost = st.number_input(

        "Hiring Cost Per Employee (₹)",

        min_value=10000,

        max_value=1000000,

        value=150000,

        step=10000

    )

    training_cost = st.number_input(

        "Training Cost Per Employee (₹)",

        min_value=10000,

        max_value=1000000,

        value=100000,

        step=10000

    )

st.divider()

# ==========================================================
# CALCULATIONS
# ==========================================================

replacement_total = (

    employees_leaving *

    replacement_cost

)

hiring_total = (

    employees_leaving *

    hiring_cost

)

training_total = (

    employees_leaving *

    training_cost

)

overall_cost = (

    replacement_total +

    hiring_total +

    training_total

)

# ==========================================================
# KPI
# ==========================================================

c1,c2,c3,c4 = st.columns(4)

c1.metric(

    "Employees",

    employees_leaving

)

c2.metric(

    "Hiring Cost",

    f"₹ {hiring_total:,.0f}"

)

c3.metric(

    "Training Cost",

    f"₹ {training_total:,.0f}"

)

c4.metric(

    "Total Cost",

    f"₹ {overall_cost:,.0f}"

)

st.divider()

# ==========================================================
# COST BREAKDOWN
# ==========================================================

st.subheader("📊 Cost Breakdown")

labels = [
    "Replacement Cost",
    "Hiring Cost",
    "Training Cost"
]

values = [
    replacement_total,
    hiring_total,
    training_total
]

fig = go.Figure(

    data=[

        go.Pie(

            labels=labels,

            values=values,

            hole=0.55

        )

    ]

)

fig.update_layout(

    height=450,

    title="Attrition Cost Distribution"

)

st.plotly_chart(

    fig,

    use_container_width=True

)

st.divider()



# ==========================================================
# SAVINGS SIMULATOR
# ==========================================================

st.subheader("💵 Retention Savings Simulator")

reduction = st.slider(

    "Reduce Attrition By (%)",

    0,

    100,

    20

)

saved_employees = (

    employees_leaving *

    reduction / 100

)

money_saved = (

    saved_employees *

    replacement_cost

)

c1,c2 = st.columns(2)

c1.metric(

    "Employees Retained",

    f"{saved_employees:.0f}"

)

c2.metric(

    "Estimated Savings",

    f"₹ {money_saved:,.0f}"

)

st.divider()

# ==========================================================
# ROI CALCULATOR
# ==========================================================

st.subheader("📈 HR Initiative ROI")

investment = st.number_input(

    "Retention Program Budget (₹)",

    min_value=100000,

    max_value=50000000,

    value=5000000,

    step=100000

)

roi = (

    ((money_saved - investment)

    /

    investment)

    *100

)

if investment > 0:

    st.metric(

        "Estimated ROI",

        f"{roi:.2f}%"

    )

st.divider()

# ==========================================================
# AI BUSINESS INSIGHTS
# ==========================================================

st.subheader("🤖 AI Business Insights")

if overall_cost > 30000000:

    st.error("""

### Critical Financial Impact

The estimated attrition cost is extremely high.

Recommended Actions

• Improve employee engagement

• Review salary competitiveness

• Launch retention initiatives

• Reduce overtime

""")

elif overall_cost > 10000000:

    st.warning("""

### Moderate Financial Impact

Attrition costs are significant.

Focus on high-risk departments first.

""")

else:

    st.success("""

### Low Financial Impact

Current financial exposure is manageable.

Continue proactive employee retention.

""")

st.divider()

# ==========================================================
# COST SUMMARY
# ==========================================================

st.subheader("📋 Executive Cost Summary")

summary = {
    "Metric":[
        "Employees Leaving",
        "Replacement Cost",
        "Hiring Cost",
        "Training Cost",
        "Overall Cost",
        "Estimated Savings",
        "ROI"
    ],
    "Value":[
        employees_leaving,
        f"₹ {replacement_total:,.0f}",
        f"₹ {hiring_total:,.0f}",
        f"₹ {training_total:,.0f}",
        f"₹ {overall_cost:,.0f}",
        f"₹ {money_saved:,.0f}",
        f"{roi:.2f}%"
    ]
}

import pandas as pd

summary_df = pd.DataFrame(summary)

st.dataframe(

    summary_df,

    use_container_width=True,

    hide_index=True

)

st.divider()

# ==========================================================
# DOWNLOAD REPORT
# ==========================================================

csv = summary_df.to_csv(index=False)

st.download_button(

    "📥 Download Cost Report",

    csv,

    file_name="Cost_Estimation_Report.csv",

    mime="text/csv",

    use_container_width=True

)

st.divider()

# ==========================================================
# FOOTER
# ==========================================================

st.caption(

    "WorkForceAI • Cost Estimator"

)
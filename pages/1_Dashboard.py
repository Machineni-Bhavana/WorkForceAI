import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.charts import apply_theme
apply_theme()

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Executive Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# LOAD CSS
# --------------------------------------------------

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    df = pd.read_csv(
        "data/WA_Fn-UseC_-HR-Employee-Attrition.csv"
    )

    return df


from utils.data_loader import load_data, preprocess_data

df = load_data()
df = preprocess_data(df)

# --------------------------------------------------
# FEATURE ENGINEERING
# --------------------------------------------------

df["Attrition"] = df["Attrition"].map(
    {
        "Yes":1,
        "No":0
    }
)

df["Age Group"] = pd.cut(

    df["Age"],

    bins=[18,25,35,45,60],

    labels=[

        "18-25",

        "26-35",

        "36-45",

        "46-60"

    ]

)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
"""
<div class='main-title'>
📊 Executive Dashboard
</div>
""",
unsafe_allow_html=True
)

st.markdown(
"""
<div class='sub-title'>
AI Workforce Intelligence Overview
</div>
""",
unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_emp = len(df)

attrition = df["Attrition"].sum()

retention = total_emp - attrition

attrition_rate = attrition / total_emp * 100

avg_salary = df["MonthlyIncome"].mean()

avg_age = df["Age"].mean()

estimated_loss = attrition * 800000


# --------------------------------------------------
# LEFT RIGHT PANELS
# --------------------------------------------------

left,right = st.columns([2,1])

with left:

    st.subheader("🏢 Department Distribution")

    department = (

        df["Department"]

        .value_counts()

        .reset_index()

    )

    department.columns=[

        "Department",

        "Employees"

    ]

    fig = px.bar(

        department,

        x="Department",

        y="Employees",

        color="Employees",

        text="Employees",

        color_continuous_scale="Blues"

    )

    fig.update_layout(

        height=420,

        template="plotly_dark"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    st.subheader("🧑 Gender Distribution")

    fig = px.pie(

        df,

        names="Gender",

        hole=.55,

        color_discrete_sequence=px.colors.qualitative.Set2

    )

    fig.update_layout(

        height=420,

        template="plotly_dark"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# ============================================================
# WORKFORCE ANALYTICS
# ============================================================

st.subheader("📈 Workforce Analytics")

tab1, tab2, tab3 = st.tabs([
    "Age",
    "Salary",
    "Experience"
])

# ============================================================
# AGE
# ============================================================

with tab1:

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            df,
            x="Age",
            nbins=20,
            color="Attrition",
            template="plotly_dark",
            title="Age Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        age_group = (
            df.groupby("Age Group")
            .size()
            .reset_index(name="Employees")
        )

        fig = px.bar(
            age_group,
            x="Age Group",
            y="Employees",
            text="Employees",
            color="Employees",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ============================================================
# SALARY
# ============================================================

with tab2:

    col1, col2 = st.columns(2)

    with col1:

        fig = px.box(

            df,

            x="Department",

            y="MonthlyIncome",

            color="Department",

            template="plotly_dark",

            title="Monthly Income by Department"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with col2:

        fig = px.histogram(

            df,

            x="MonthlyIncome",

            nbins=25,

            color="Attrition",

            template="plotly_dark",

            title="Income Distribution"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

# ============================================================
# EXPERIENCE
# ============================================================

with tab3:

    col1, col2 = st.columns(2)

    with col1:

        fig = px.scatter(

            df,

            x="TotalWorkingYears",

            y="MonthlyIncome",

            color="Attrition",

            size="Age",

            template="plotly_dark",

            title="Experience vs Salary"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with col2:

        fig = px.histogram(

            df,

            x="YearsAtCompany",

            color="Attrition",

            template="plotly_dark",

            title="Years at Company"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

st.divider()

# ============================================================
# OVERTIME ANALYSIS
# ============================================================

left, right = st.columns(2)

with left:

    overtime = (

        df.groupby("OverTime")

        .size()

        .reset_index(name="Employees")

    )

    fig = px.pie(

        overtime,

        names="OverTime",

        values="Employees",

        hole=0.5,

        template="plotly_dark"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    overtime_attrition = (

        df.groupby("OverTime")["Attrition"]

        .mean()

        .reset_index()

    )

    overtime_attrition["Attrition"] *= 100

    fig = px.bar(

        overtime_attrition,

        x="OverTime",

        y="Attrition",

        text="Attrition",

        color="Attrition",

        template="plotly_dark"

    )

    fig.update_traces(

        texttemplate="%{text:.1f}%"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# ============================================================
# BUSINESS TRAVEL
# ============================================================

st.subheader("✈ Business Travel")

travel = (

    df.groupby("BusinessTravel")

    .size()

    .reset_index(name="Employees")

)

fig = px.bar(

    travel,

    x="BusinessTravel",

    y="Employees",

    color="Employees",

    text="Employees",

    template="plotly_dark"

)

st.plotly_chart(

    fig,

    use_container_width=True

)

st.divider()

# ============================================================
# DEPARTMENT ATTRITION DATA
# ============================================================

dept = (
    df.groupby("Department")["Attrition"]
    .mean()
    .reset_index()
)

dept["Attrition"] *= 100


# ============================================================
# TOP HIGH-RISK DEPARTMENTS
# ============================================================

st.subheader("🚨 Top High Risk Departments")

risk_df = (

    df.groupby("Department")

    .agg(

        Employees=("Attrition","count"),

        Attrition=("Attrition","sum"),

        AvgSalary=("MonthlyIncome","mean")

    )

    .reset_index()

)

risk_df["Attrition Rate (%)"] = (

    risk_df["Attrition"]

    /

    risk_df["Employees"]

)*100

risk_df = risk_df.sort_values(

    "Attrition Rate (%)",

    ascending=False

)

st.dataframe(

    risk_df,

    use_container_width=True,

    hide_index=True

)

st.divider()

job_attrition = (
    df.groupby("JobRole")["Attrition"]
    .mean()
    .reset_index()
)

job_attrition["Attrition"] *= 100

# ============================================================
# TOP SALARIES
# ============================================================

st.subheader("💰 Highest Paid Employees")

highest_salary = (

    df.sort_values(

        "MonthlyIncome",

        ascending=False

    )

)

st.dataframe(

    highest_salary[

        [

            "Age",

            "Department",

            "JobRole",

            "MonthlyIncome",

            "YearsAtCompany"

        ]

    ].head(10),

    use_container_width=True

)

st.divider()

job_attrition = (
    df.groupby("JobRole")["Attrition"]
    .mean()
    .reset_index()
)

job_attrition["Attrition"] *= 100

# ============================================================
# AI INSIGHTS
# ============================================================

st.subheader("🤖 AI Workforce Insights")

insight1 = df.groupby("OverTime")["Attrition"].mean()

if insight1["Yes"] > insight1["No"]:

    overtime_msg = "Employees working overtime have significantly higher attrition."

else:

    overtime_msg = "Overtime has little effect on attrition."

highest_dept = (

    dept.sort_values(

        "Attrition",

        ascending=False

    )

    .iloc[0]["Department"]

)

highest_role = (

    job_attrition.sort_values(

        "Attrition",

        ascending=False

    )

    .iloc[0]["JobRole"]

)

# ============================================================
# HIGHEST RISK AGE GROUP
# ============================================================

age_column = None

if "AgeGroup" in df.columns:
    age_column = "AgeGroup"

elif "Age Group" in df.columns:
    age_column = "Age Group"

if age_column:

    age_attrition = (
        df.groupby(age_column)["Attrition"]
        .mean()
        .dropna()
    )

    if len(age_attrition):

        highest_age = age_attrition.idxmax()

    else:

        highest_age = "Unavailable"

else:

    highest_age = "Unavailable"

col1, col2 = st.columns(2)

with col1:

    st.success(f"""
### 📌 Insight 1

{overtime_msg}
""")

    st.info(f"""
### 📌 Insight 2

Highest attrition department:

**{highest_dept}**
""")

with col2:

    st.warning(f"""
### 📌 Insight 3

Highest risk job role:

**{highest_role}**
""")

    st.error(f"""
### 📌 Insight 4

Most vulnerable age group:

**{highest_age}**
""")

st.divider()



# ============================================================
# EXECUTIVE SUMMARY
# ============================================================

st.subheader("📋 Executive Summary")

summary = f"""

### Workforce Summary

• Total Employees : **{total_emp}**

• Attrition Rate : **{attrition_rate:.2f}%**

• Estimated Attrition Cost : **₹ {estimated_loss:,.0f}**

• Average Monthly Salary : **₹ {avg_salary:,.0f}**

### Key Observations

• Department with highest attrition : **{highest_dept}**

• Highest risk role : **{highest_role}**

• Highest risk age group : **{highest_age}**

• {overtime_msg}

### Recommendation

Focus retention efforts on high-risk departments,
improve work-life balance,
review salary competitiveness,
and monitor employees working overtime.

"""

st.markdown(summary)

st.divider()

# ============================================================
# DOWNLOAD REPORT
# ============================================================

csv = risk_df.to_csv(index=False)

st.download_button(

    "📥 Download Department Summary",

    csv,

    file_name="Department_Analytics.csv",

    mime="text/csv"

)

st.divider()

# ============================================================
# FOOTER
# ============================================================

st.markdown("""

<div class='footer'>

🚀 <b>WorkForceAI</b>

<br>

AI Workforce Intelligence Platform

<br><br>

Built using

Python • Streamlit • Plotly • Scikit-Learn

</div>

""",

unsafe_allow_html=True)
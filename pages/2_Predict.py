import streamlit as st
import pandas as pd
import joblib

from utils.database import *
import plotly.graph_objects as go
from utils.charts import apply_theme
apply_theme()
from utils.preprocessing import create_features
from utils.recommendations import generate_recommendations
from utils.database import insert_prediction

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Employee Prediction",
    page_icon="👤",
    layout="wide"
)

# ============================================================
# CSS
# ============================================================

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ============================================================
# MODEL
# ============================================================

@st.cache_resource
def load_model():

    return joblib.load(
        "model/employee_attrition_model.pkl"
    )

model = load_model()

create_database()

# ============================================================
# HEADER
# ============================================================

st.markdown(
"""
<div class='main-title'>
👤 Employee Attrition Prediction
</div>
""",
unsafe_allow_html=True
)

st.markdown(
"""
<div class='sub-title'>
AI-powered employee attrition prediction with intelligent HR recommendations.
</div>
""",
unsafe_allow_html=True
)

st.divider()

# ============================================================
# FORM
# ============================================================

with st.form("prediction_form"):

    # ============================================================
    # PERSONAL INFORMATION
    # ============================================================

    st.subheader("👤 Personal Information")

    c1,c2,c3 = st.columns(3)

    with c1:

        employee_id = st.text_input(
            "Employee ID",
            placeholder="EMP001"
        )

        age = st.slider(
            "Age",
            18,
            60,
            30
        )

        gender = st.selectbox(
            "Gender",
            [
                "Male",
                "Female"
            ]
        )

    with c2:

        marital = st.selectbox(
            "Marital Status",
            [
                "Single",
                "Married",
                "Divorced"
            ]
        )

        education = st.selectbox(
            "Education",
            [1,2,3,4,5]
        )

        education_field = st.selectbox(
            "Education Field",
            [
                "Life Sciences",
                "Medical",
                "Marketing",
                "Technical Degree",
                "Human Resources",
                "Other"
            ]
        )

    with c3:

        distance = st.slider(
            "Distance From Home",
            1,
            30,
            5
        )

        business_travel = st.selectbox(
            "Business Travel",
            [
                "Travel_Rarely",
                "Travel_Frequently",
                "Non-Travel"
            ]
        )

    st.divider()

    # ============================================================
    # EMPLOYMENT
    # ============================================================

    st.subheader("💼 Employment")

    c1,c2,c3 = st.columns(3)

    with c1:

        department = st.selectbox(
            "Department",
            [
                "Sales",
                "Research & Development",
                "Human Resources"
            ]
        )

        job_role = st.selectbox(
            "Job Role",
            [
                "Sales Executive",
                "Research Scientist",
                "Laboratory Technician",
                "Manufacturing Director",
                "Healthcare Representative",
                "Manager",
                "Research Director",
                "Sales Representative",
                "Human Resources"
            ]
        )

    with c2:

        job_level = st.slider(
            "Job Level",
            1,
            5,
            2
        )

        job_involvement = st.slider(
            "Job Involvement",
            1,
            4,
            3
        )

    with c3:

        overtime = st.selectbox(
            "OverTime",
            [
                "Yes",
                "No"
            ]
        )

        stock_option = st.selectbox(
            "Stock Option Level",
            [
                0,1,2,3
            ]
        )

    st.divider()

    # ============================================================
    # COMPENSATION
    # ============================================================

    st.subheader("💰 Compensation")

    c1, c2, c3 = st.columns(3)

    with c1:

        monthly_income = st.number_input(
            "Monthly Income",
            min_value=1000,
            max_value=50000,
            value=5000,
            step=500
        )

        daily_rate = st.number_input(
            "Daily Rate",
            min_value=100,
            max_value=2000,
            value=800
        )

    with c2:

        monthly_rate = st.number_input(
            "Monthly Rate",
            min_value=1000,
            max_value=30000,
            value=12000
        )

        hourly_rate = st.number_input(
            "Hourly Rate",
            min_value=20,
            max_value=150,
            value=60
        )

    with c3:

        percent_salary_hike = st.slider(
            "Percent Salary Hike",
            10,
            30,
            15
        )

    st.divider()

    # ============================================================
    # SATISFACTION
    # ============================================================

    st.subheader("😊 Satisfaction")

    c1, c2, c3 = st.columns(3)

    with c1:

        environment_satisfaction = st.slider(
            "Environment Satisfaction",
            1,
            4,
            3
        )

        job_satisfaction = st.slider(
            "Job Satisfaction",
            1,
            4,
            3
        )

    with c2:

        relationship_satisfaction = st.slider(
            "Relationship Satisfaction",
            1,
            4,
            3
        )

        work_life_balance = st.slider(
            "Work Life Balance",
            1,
            4,
            3
        )

    with c3:

        performance_rating = st.selectbox(
            "Performance Rating",
            [3, 4]
        )

    st.divider()

    # ============================================================
    # EXPERIENCE
    # ============================================================

    st.subheader("📈 Experience")

    c1, c2, c3 = st.columns(3)

    with c1:

        total_working_years = st.slider(
            "Total Working Years",
            0,
            40,
            8
        )

        years_at_company = st.slider(
            "Years At Company",
            0,
            40,
            5
        )

    with c2:

        years_in_current_role = st.slider(
            "Years In Current Role",
            0,
            18,
            3
        )

        years_since_last_promotion = st.slider(
            "Years Since Last Promotion",
            0,
            15,
            1
        )

    with c3:

        years_with_curr_manager = st.slider(
            "Years With Current Manager",
            0,
            17,
            4
        )

        num_companies_worked = st.slider(
            "Number of Companies Worked",
            0,
            10,
            2
        )

    st.divider()

    # ============================================================
    # PERFORMANCE
    # ============================================================

    st.subheader("📊 Performance & Training")

    c1, c2 = st.columns(2)

    with c1:

        training_times_last_year = st.slider(
            "Training Times Last Year",
            0,
            6,
            3
        )

    with c2:

        predict = st.form_submit_button(
            "🚀 Predict Employee Attrition",
            use_container_width=True
        )

# ============================================================
# PREDICTION
# ============================================================

if predict:

    employee = pd.DataFrame({

        "Age":[age],
        "BusinessTravel":[business_travel],
        "DailyRate":[daily_rate],
        "Department":[department],
        "DistanceFromHome":[distance],
        "Education":[education],
        "EducationField":[education_field],
        "EnvironmentSatisfaction":[environment_satisfaction],
        "Gender":[gender],
        "HourlyRate":[hourly_rate],
        "JobInvolvement":[job_involvement],
        "JobLevel":[job_level],
        "JobRole":[job_role],
        "JobSatisfaction":[job_satisfaction],
        "MaritalStatus":[marital],
        "MonthlyIncome":[monthly_income],
        "MonthlyRate":[monthly_rate],
        "NumCompaniesWorked":[num_companies_worked],
        "OverTime":[overtime],
        "PercentSalaryHike":[percent_salary_hike],
        "PerformanceRating":[performance_rating],
        "RelationshipSatisfaction":[relationship_satisfaction],
        "StockOptionLevel":[stock_option],
        "TotalWorkingYears":[total_working_years],
        "TrainingTimesLastYear":[training_times_last_year],
        "WorkLifeBalance":[work_life_balance],
        "YearsAtCompany":[years_at_company],
        "YearsInCurrentRole":[years_in_current_role],
        "YearsSinceLastPromotion":[years_since_last_promotion],
        "YearsWithCurrManager":[years_with_curr_manager]

    })

    # --------------------------------------------------------
    # Feature Engineering
    # --------------------------------------------------------

    employee = create_features(employee)
    
    # --------------------------------------------------------
    # Prediction
    # --------------------------------------------------------

    prediction = model.predict(employee)[0]

    probability = model.predict_proba(employee)[0]

    leave_probability = probability[1] * 100

    stay_probability = probability[0] * 100

    # --------------------------------------------------------
    # Risk Level
    # --------------------------------------------------------

    if leave_probability < 30:

        risk = "🟢 LOW"

    elif leave_probability < 70:

        risk = "🟡 MEDIUM"

    else:

        risk = "🔴 HIGH"

    # --------------------------------------------------------
    # Employee Health Score
    # --------------------------------------------------------

    health_score = round(

        (
            job_satisfaction +
            environment_satisfaction +
            relationship_satisfaction +
            work_life_balance +
            job_involvement
        ) / 20 * 100,

        1

    )

    st.divider()

    st.subheader("📊 Prediction Results")

# ============================================================
# METRICS
# ============================================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(

        "Leave Probability",

        f"{leave_probability:.2f}%"

    )

    c2.metric(

        "Stay Probability",

        f"{stay_probability:.2f}%"

    )

    c3.metric(

        "Risk Level",

        risk

    )

    c4.metric(

        "Health Score",

        f"{health_score}%"

    )

# ============================================================
# GAUGE
# ============================================================

    gauge = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=leave_probability,

            title={"text":"Employee Attrition Risk (%)"},

            gauge={

                "axis":{"range":[0,100]},

                "bar":{"color":"darkblue"},

                "steps":[

                    {"range":[0,30],"color":"green"},

                    {"range":[30,70],"color":"orange"},

                    {"range":[70,100],"color":"red"}

                ]

            }

        )

    )

    gauge.update_layout(

        height=450

    )

    st.plotly_chart(

        gauge,

        use_container_width=True

    )


# ============================================================
# RESULT
# ============================================================

    if prediction == 1:

        st.error(

            "🔴 High Attrition Risk"

        )

    else:

        st.success(

            "🟢 Employee Likely to Stay"

        )
    
# ============================================================
# AI EXECUTIVE SUMMARY
# ============================================================

    st.divider()

    st.subheader("🤖 AI Executive Summary")

    if leave_probability >= 75:

        summary = f"""
This employee has a **CRITICAL attrition risk ({leave_probability:.1f}%)**.

The employee should be prioritized for immediate HR intervention.

Recommended actions:

• Conduct a one-to-one meeting.
• Review compensation.
• Reduce overtime.
• Create a career development plan.
"""

    elif leave_probability >= 50:

        summary = f"""
This employee has a **HIGH attrition risk ({leave_probability:.1f}%)**.

The employee should be monitored closely.

Recommended actions:

• Discuss career growth.
• Review work-life balance.
• Increase engagement.
"""

    elif leave_probability >= 30:

        summary = f"""
This employee has a **MODERATE attrition risk ({leave_probability:.1f}%)**.

Routine monitoring is recommended.

Consider periodic feedback sessions.
"""

    else:

        summary = f"""
This employee has a **LOW attrition risk ({leave_probability:.1f}%)**.

Current engagement appears healthy.

Maintain current HR practices.
"""

    st.info(summary)

# ============================================================
# HR RECOMMENDATIONS
# ============================================================

    st.subheader("💡 HR Recommendations")

    recommendations = generate_recommendations(
        employee.iloc[0]
    )

    for rec in recommendations:

        st.success(rec)

# ============================================================
# EMPLOYEE SUMMARY
# ============================================================

    st.subheader("📋 Employee Summary")

    st.dataframe(

        employee,

        use_container_width=True

    )

# ============================================================
# BUSINESS IMPACT
# ============================================================

    st.subheader("💰 Business Impact")

    replacement_cost = st.slider(

        "Estimated Replacement Cost (₹)",

        100000,

        2000000,

        800000,

        step=50000

    )

    expected_loss = (

        replacement_cost *

        (leave_probability/100)

    )

    col1,col2 = st.columns(2)

    with col1:

        st.metric(

            "Estimated Financial Risk",

            f"₹ {expected_loss:,.0f}"

        )

    with col2:

        st.metric(

            "Retention Success",

            f"{100-leave_probability:.1f}%"

        )

# ============================================================
# DONUT CHART
# ============================================================

    st.subheader("📊 Prediction Probability")

    donut = go.Figure(

        data=[

            go.Pie(

                labels=[

                    "Stay",

                    "Leave"

                ],

                values=[

                    stay_probability,

                    leave_probability

                ],

                hole=0.6

            )

        ]

    )

    donut.update_layout(

        height=450

    )

    st.plotly_chart(

        donut,

        use_container_width=True

    )

# ============================================================
# SAVE TO DATABASE
# ============================================================

    try:

        insert_prediction(

        employee_id,

        int(prediction),

        float(leave_probability),

        risk,

        department,

        job_role,

        monthly_income

    )


        st.success(

            "Prediction saved successfully."

        )

    except:

        st.warning(

            "Database not configured."

        )

# ============================================================
# DOWNLOAD CSV
# ============================================================

    csv = employee.to_csv(

        index=False

    )

    st.download_button(

        "📥 Download Employee Report",

        csv,

        file_name=f"{employee_id}_prediction.csv",

        mime="text/csv"

    )

# ============================================================
# RISK CATEGORY
# ============================================================

    st.subheader("🎯 Risk Classification")

    if leave_probability <= 20:

        st.success("🟢 SAFE")

    elif leave_probability <= 50:

        st.info("🟡 WATCHLIST")

    elif leave_probability <= 75:

        st.warning("🟠 AT RISK")

    else:

        st.error("🔴 CRITICAL")

# ============================================================
# FOOTER
# ============================================================

    st.divider()

    st.caption(
        "WorkForceAI • AI Workforce Intelligence Platform"
    )


import streamlit as st
import pandas as pd

from utils.data_loader import (
    load_data,
    preprocess_data
)

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(

    page_title="AI HR Advisor",

    page_icon="🤖",

    layout="wide"

)

# ==========================================================
# CSS
# ==========================================================

with open("assets/style.css") as f:

    st.markdown(

        f"<style>{f.read()}</style>",

        unsafe_allow_html=True

    )

# ==========================================================
# LOAD DATA
# ==========================================================

df = load_data()
df = preprocess_data(df)

# ==========================================================
# HEADER
# ==========================================================

st.markdown("""

<div class='main-title'>

🤖 AI HR Advisor

</div>

""",unsafe_allow_html=True)

st.markdown("""

<div class='sub-title'>

Ask HR questions and receive AI-powered workforce insights.

</div>

""",unsafe_allow_html=True)

st.divider()

# ==========================================================
# SAMPLE QUESTIONS
# ==========================================================

st.subheader("💬 Try asking")

st.markdown("""

- Which department has highest attrition?

- Which job role is most risky?

- How can HR reduce attrition?

- Give me workforce summary

- Which age group is leaving?

- Show salary insights

- Suggest retention strategies

""")

question = st.text_input(

    "Ask HR Advisor"

)

ask = st.button(

    "Ask AI",

    use_container_width=True

)

st.divider()

# ==========================================================
# AI ENGINE
# ==========================================================

if ask:

    q = question.lower().strip()

    st.subheader("🤖 AI Response")

    # ======================================================
    # WORKFORCE SUMMARY
    # ======================================================

    if "summary" in q or "workforce" in q:

        employees = len(df)

        attrition = df["Attrition"].sum()

        rate = attrition / employees * 100

        avg_salary = df["MonthlyIncome"].mean()

        avg_age = df["Age"].mean()

        st.success(f"""

### 📊 Workforce Summary

• Total Employees : **{employees}**

• Employees Left : **{attrition}**

• Attrition Rate : **{rate:.2f}%**

• Average Monthly Income : **₹ {avg_salary:,.0f}**

• Average Employee Age : **{avg_age:.1f} years**

""")

    # ======================================================
    # DEPARTMENT
    # ======================================================

    elif "department" in q:

        dept = (

            df

            .groupby("Department")["Attrition"]

            .mean()

            .sort_values(

                ascending=False

            )

        )

        highest = dept.index[0]

        value = dept.iloc[0] * 100

        st.warning(f"""

### 🏢 Department Insight

The department with the highest attrition is

**{highest}**

Attrition Rate

**{value:.2f}%**

Recommendation:

Focus employee engagement and retention
initiatives in this department.

""")

    # ======================================================
    # JOB ROLE
    # ======================================================

    elif "job" in q or "role" in q:

        role = (

            df

            .groupby("JobRole")["Attrition"]

            .mean()

            .sort_values(

                ascending=False

            )

        )

        highest = role.index[0]

        value = role.iloc[0] * 100

        st.error(f"""

### 💼 Job Role Analysis

Highest Risk Job Role

**{highest}**

Attrition Rate

**{value:.2f}%**

""")

    # ======================================================
    # AGE
    # ======================================================

    elif "age" in q:

        age = (

            df

            .groupby("Age Group")["Attrition"]

            .mean()

            .sort_values(

                ascending=False

            )

        )

        highest = age.index[0]

        value = age.iloc[0] * 100

        st.info(f"""

### 👥 Age Group Insight

Highest Risk Age Group

**{highest}**

Attrition Rate

**{value:.2f}%**

""")

    # ======================================================
    # SALARY
    # ======================================================

    elif "salary" in q or "income" in q:

        avg = df["MonthlyIncome"].mean()

        minimum = df["MonthlyIncome"].min()

        maximum = df["MonthlyIncome"].max()

        st.success(f"""

### 💰 Salary Analysis

Average Salary

₹ {avg:,.0f}

Minimum Salary

₹ {minimum:,.0f}

Maximum Salary

₹ {maximum:,.0f}

Employees with lower salaries generally
show higher attrition.

""")
        
    # ======================================================
    # RETENTION STRATEGIES
    # ======================================================

    elif "retain" in q or "retention" in q:

        st.success("""

### 🎯 Employee Retention Strategies

1️⃣ Improve employee engagement.

2️⃣ Conduct monthly one-to-one meetings.

3️⃣ Provide competitive compensation.

4️⃣ Reduce unnecessary overtime.

5️⃣ Create clear career growth opportunities.

6️⃣ Recognize employee achievements.

7️⃣ Invest in employee training.

8️⃣ Improve work-life balance.

9️⃣ Offer flexible work arrangements.

🔟 Regularly collect employee feedback.

""")

    # ======================================================
    # OVERTIME ANALYSIS
    # ======================================================

    elif "overtime" in q:

        overtime = (

            df

            .groupby("OverTime")["Attrition"]

            .mean()

        )

        yes = overtime["Yes"] * 100

        no = overtime["No"] * 100

        st.warning(f"""

### ⏰ Overtime Analysis

Employees Working Overtime

Attrition : **{yes:.2f}%**

Employees Without Overtime

Attrition : **{no:.2f}%**

Recommendation:

Reduce continuous overtime to improve employee retention.

""")

    # ======================================================
    # SATISFACTION
    # ======================================================

    elif "satisfaction" in q:

        avg_job = df["JobSatisfaction"].mean()

        avg_env = df["EnvironmentSatisfaction"].mean()

        avg_work = df["WorkLifeBalance"].mean()

        st.info(f"""

### 😊 Satisfaction Insights

Average Job Satisfaction

**{avg_job:.2f}/4**

Average Environment Satisfaction

**{avg_env:.2f}/4**

Average Work-Life Balance

**{avg_work:.2f}/4**

Improving these metrics is strongly associated
with better employee retention.

""")

    # ======================================================
    # RECOMMENDATIONS
    # ======================================================

    elif "recommend" in q or "advice" in q:

        st.success("""

### 🤖 AI Recommendations

✅ Identify high-risk employees early.

✅ Improve employee engagement.

✅ Monitor overtime.

✅ Offer learning opportunities.

✅ Reward high performers.

✅ Review compensation regularly.

✅ Improve work-life balance.

✅ Strengthen leadership communication.

""")

    # ======================================================
    # UNKNOWN QUESTION
    # ======================================================

    else:

        st.warning("""

Sorry, I couldn't understand that question.

Try asking:

• Workforce summary

• Department attrition

• Job role risk

• Salary insights

• Age group

• Overtime

• Satisfaction

• Retention strategies

""")

# ==========================================================
# HR BEST PRACTICES
# ==========================================================

st.divider()

st.subheader("📚 HR Best Practices")

tips = [

    "Conduct regular employee engagement surveys.",

    "Recognize employee achievements frequently.",

    "Provide career growth opportunities.",

    "Encourage work-life balance.",

    "Offer continuous learning and development.",

    "Maintain transparent communication.",

    "Monitor employee satisfaction regularly.",

    "Review compensation against market standards."

]

for tip in tips:

    st.markdown(f"✅ {tip}")

st.divider()

# ==========================================================
# DOWNLOAD CONVERSATION
# ==========================================================

conversation = pd.DataFrame({

    "Question":[question],

    "Generated At":[pd.Timestamp.now()]

})

csv = conversation.to_csv(index=False)

st.download_button(

    "📥 Download Conversation",

    csv,

    file_name="AI_HR_Conversation.csv",

    mime="text/csv",

    use_container_width=True

)

st.divider()

# ==========================================================
# FOOTER
# ==========================================================

st.caption(

    "WorkForceAI • AI HR Advisor"

)
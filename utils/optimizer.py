import pandas as pd


def optimize_employee(employee, model):

    current_probability = model.predict_proba(employee)[0][1]

    recommendations = []

    candidate_changes = [

        {
            "feature": "MonthlyIncome",
            "value": employee["MonthlyIncome"].iloc[0] + 5000,
            "message": "Increase monthly salary by ₹5,000"
        },

        {
            "feature": "OverTime",
            "value": "No",
            "message": "Reduce overtime"
        },

        {
            "feature": "WorkLifeBalance",
            "value": 4,
            "message": "Improve work-life balance"
        },

        {
            "feature": "JobSatisfaction",
            "value": 4,
            "message": "Improve job satisfaction"
        },

        {
            "feature": "EnvironmentSatisfaction",
            "value": 4,
            "message": "Improve workplace environment"
        },

        {
            "feature": "DistanceFromHome",
            "value": 5,
            "message": "Provide hybrid/remote work"
        },

        {
            "feature": "YearsSinceLastPromotion",
            "value": 1,
            "message": "Consider promotion opportunity"
        }

    ]

    for item in candidate_changes:

        temp = employee.copy()

        temp[item["feature"]] = item["value"]

        new_probability = model.predict_proba(temp)[0][1]

        improvement = current_probability - new_probability

        if improvement > 0:

            recommendations.append({

                "Recommendation": item["message"],

                "Current Probability":
                round(current_probability * 100, 2),

                "New Probability":
                round(new_probability * 100, 2),

                "Improvement":
                round(improvement * 100, 2)

            })

    recommendations = sorted(
        recommendations,
        key=lambda x: x["Improvement"],
        reverse=True
    )

    return recommendations

st.divider()

st.header("🤖 AI Retention Optimizer")

recommendations = optimize_employee(
    employee,
    model
)

if len(recommendations) == 0:

    st.success(
        "No better retention strategy found."
    )

else:

    for rec in recommendations:

        st.info(

            f"""
### {rec['Recommendation']}

Current Probability : {rec['Current Probability']}%

Optimized Probability : {rec['New Probability']}%

Improvement : {rec['Improvement']}%
"""
        )

st.divider()

st.header("💰 Estimated Business Savings")

replacement_cost = st.slider(

    "Average Replacement Cost",

    100000,

    3000000,

    800000,

    step=50000

)

if recommendations:

    best = recommendations[0]

    saving = (

        best["Improvement"] / 100

    ) * replacement_cost

    st.metric(

        "Potential Savings",

        f"₹ {saving:,.0f}"

    )

st.subheader("🏆 Best Retention Strategies")

ranking = pd.DataFrame(recommendations)

if not ranking.empty:

    st.dataframe(

        ranking,

        use_container_width=True,

        hide_index=True

    )


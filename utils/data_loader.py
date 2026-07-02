import pandas as pd
import streamlit as st


@st.cache_data
def load_data():
    """
    Load IBM HR Analytics dataset
    """

    df = pd.read_csv(
        "data/WA_Fn-UseC_-HR-Employee-Attrition.csv"
    )

    return df


@st.cache_data
def preprocess_data(df):

    data = df.copy()

    data["Attrition"] = data["Attrition"].map({
        "Yes": 1,
        "No": 0
    })

    data["Age Group"] = pd.cut(
        data["Age"],
        bins=[18,25,35,45,60],
        labels=[
            "18-25",
            "26-35",
            "36-45",
            "46-60"
        ]
    )

    data["Income Group"] = pd.qcut(
        data["MonthlyIncome"],
        4,
        labels=[
            "Low",
            "Medium",
            "High",
            "Very High"
        ]
    )

    return data
import pandas as pd

def create_features(df):

    # -----------------------------
    # Age Group
    # -----------------------------
    df["AgeGroup"] = pd.cut(
        df["Age"],
        bins=[18,25,35,45,60],
        labels=["18-25","26-35","36-45","46-60"],
        include_lowest=True
    )

    # -----------------------------
    # Income Level
    # -----------------------------
    df["IncomeLevel"] = pd.cut(
        df["MonthlyIncome"],
        bins=[0,4000,8000,15000,100000],
        labels=["Low","Medium","High","Very High"],
        include_lowest=True
    )

    # -----------------------------
    # Experience Level
    # -----------------------------
    df["ExperienceLevel"] = pd.cut(
        df["TotalWorkingYears"],
        bins=[-1,2,5,10,100],
        labels=["Fresher","Junior","Mid","Senior"],
        include_lowest=True
    )

    # -----------------------------
    # Long Distance
    # -----------------------------
    df["LongDistance"] = (
        df["DistanceFromHome"] > 15
    ).astype(int)

    # -----------------------------
    # New Employee
    # -----------------------------
    df["NewEmployee"] = (
        df["YearsAtCompany"] <= 2
    ).astype(int)

    # -----------------------------
    # Promotion Delay
    # -----------------------------
    df["PromotionDelay"] = (
        df["YearsAtCompany"]
        -
        df["YearsSinceLastPromotion"]
    )

    # -----------------------------
    # Loyalty Score
    # -----------------------------
    df["LoyaltyScore"] = (
        df["YearsAtCompany"] /
        (df["TotalWorkingYears"] + 1)
    )

    return df
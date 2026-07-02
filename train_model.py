import os
import joblib
import warnings

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder
)

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from sklearn.ensemble import AdaBoostClassifier

from imblearn.pipeline import Pipeline as ImbPipeline

from imblearn.over_sampling import SMOTE

warnings.filterwarnings("ignore")

# ======================================================
# LOAD DATA
# ======================================================

DATA_PATH = "data/WA_Fn-UseC_-HR-Employee-Attrition.csv"

df = pd.read_csv(DATA_PATH)

print(df.head())

print(df.shape)

# ======================================================
# TARGET
# ======================================================

df["Attrition"] = df["Attrition"].map({

    "No":0,

    "Yes":1

})


drop_columns = [

    "EmployeeCount",

    "EmployeeNumber",

    "Over18",

    "StandardHours"

]

df.drop(

    columns=drop_columns,

    inplace=True

)


# ======================================================
# AGE GROUP
# ======================================================

df["AgeGroup"] = pd.cut(

    df["Age"],

    bins=[18,25,35,45,60],

    labels=[

        "18-25",

        "26-35",

        "36-45",

        "46-60"

    ],

    include_lowest=True

)

# ======================================================
# INCOME LEVEL
# ======================================================

df["IncomeLevel"] = pd.cut(

    df["MonthlyIncome"],

    bins=[0,4000,8000,15000,100000],

    labels=[

        "Low",

        "Medium",

        "High",

        "Very High"

    ],

    include_lowest=True

)

# ======================================================
# EXPERIENCE LEVEL
# ======================================================

df["ExperienceLevel"] = pd.cut(

    df["TotalWorkingYears"],

    bins=[-1,2,5,10,100],

    labels=[

        "Fresher",

        "Junior",

        "Mid",

        "Senior"

    ],

    include_lowest=True

)

# ======================================================
# EXTRA FEATURES
# ======================================================

df["LongDistance"] = (

    df["DistanceFromHome"] > 15

).astype(int)

df["NewEmployee"] = (

    df["YearsAtCompany"] <= 2

).astype(int)

df["PromotionDelay"] = (

    df["YearsAtCompany"]

    -

    df["YearsSinceLastPromotion"]

)

df["LoyaltyScore"] = (

    df["YearsAtCompany"]

    /

    (df["TotalWorkingYears"] + 1)

)

# ======================================================
# FEATURES & TARGET
# ======================================================

X = df.drop("Attrition", axis=1)
y = df["Attrition"]

print("\nTarget Distribution:")
print(y.value_counts())

print("\nTotal Features:", X.shape[1])


# ======================================================
# NUMERICAL FEATURES
# ======================================================

numerical_features = [

    "Age",
    "DailyRate",
    "DistanceFromHome",
    "Education",
    "EnvironmentSatisfaction",
    "HourlyRate",
    "JobInvolvement",
    "JobLevel",
    "JobSatisfaction",
    "MonthlyIncome",
    "MonthlyRate",
    "NumCompaniesWorked",
    "PercentSalaryHike",
    "PerformanceRating",
    "RelationshipSatisfaction",
    "StockOptionLevel",
    "TotalWorkingYears",
    "TrainingTimesLastYear",
    "WorkLifeBalance",
    "YearsAtCompany",
    "YearsInCurrentRole",
    "YearsSinceLastPromotion",
    "YearsWithCurrManager",
    "LongDistance",
    "NewEmployee",
    "PromotionDelay",
    "LoyaltyScore"

]

# ======================================================
# CATEGORICAL FEATURES
# ======================================================

categorical_features = [

    "BusinessTravel",
    "Department",
    "EducationField",
    "Gender",
    "JobRole",
    "MaritalStatus",
    "OverTime",
    "AgeGroup",
    "IncomeLevel",
    "ExperienceLevel"

]

# ======================================================
# TRAIN TEST SPLIT
# ======================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,

    test_size=0.20,

    stratify=y,

    random_state=42

)

print("\nTraining Samples:", X_train.shape)
print("Testing Samples:", X_test.shape)

# ======================================================
# PREPROCESSOR
# ======================================================

numeric_transformer = Pipeline(

    steps=[

        ("scaler", StandardScaler())

    ]

)

categorical_transformer = Pipeline(

    steps=[

        ("encoder",

         OneHotEncoder(

             handle_unknown="ignore"

         ))

    ]

)

preprocessor = ColumnTransformer(

    transformers=[

        (

            "num",

            numeric_transformer,

            numerical_features

        ),

        (

            "cat",

            categorical_transformer,

            categorical_features

        )

    ]

)


# ======================================================
# MODEL
# ======================================================

pipeline = ImbPipeline(

    steps=[

        (

            "preprocessor",

            preprocessor

        ),

        (

            "smote",

            SMOTE(

                random_state=42

            )

        ),

        (

            "classifier",

            AdaBoostClassifier(

                n_estimators=200,

                learning_rate=0.5,

                random_state=42

            )

        )

    ]

)

# ======================================================
# TRAIN MODEL
# ======================================================

print("\nTraining model...")

pipeline.fit(X_train, y_train)

print("Training completed.")


# ======================================================
# PREDICTIONS
# ======================================================

y_pred = pipeline.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\n" + "="*50)
print("MODEL PERFORMANCE")
print("="*50)

print(f"\nAccuracy : {accuracy:.4f}")

print("\nClassification Report:\n")

print(

    classification_report(

        y_test,

        y_pred

    )

)

print("\nConfusion Matrix:\n")

print(

    confusion_matrix(

        y_test,

        y_pred

    )

)

# ======================================================
# SAVE MODEL
# ======================================================

os.makedirs(

    "model",

    exist_ok=True

)

joblib.dump(

    pipeline,

    "model/employee_attrition_model.pkl"

)

print("\nModel saved successfully!")

print(

    "Location: model/employee_attrition_model.pkl"

)

# ======================================================
# VERIFY MODEL
# ======================================================

loaded_model = joblib.load(

    "model/employee_attrition_model.pkl"

)

print("\nSaved model loaded successfully.")

print(type(loaded_model))


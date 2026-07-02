import sqlite3
import pandas as pd
from datetime import datetime

DATABASE = "workforceai.db"


# ==========================================================
# CREATE DATABASE
# ==========================================================

def create_database():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS predictions(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        employee_id TEXT,

        prediction INTEGER,

        probability REAL,

        risk TEXT,

        department TEXT,

        job_role TEXT,

        monthly_income REAL,

        timestamp TEXT

    )

    """)

    conn.commit()

    conn.close()


# ==========================================================
# INSERT PREDICTION
# ==========================================================

def insert_prediction(

    employee_id,

    prediction,

    probability,

    risk,

    department,

    job_role,

    monthly_income

):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO predictions(

        employee_id,

        prediction,

        probability,

        risk,

        department,

        job_role,

        monthly_income,

        timestamp

    )

    VALUES(?,?,?,?,?,?,?,?)

    """,

    (

        employee_id,

        prediction,

        probability,

        risk,

        department,

        job_role,

        monthly_income,

        datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    )

    )

    conn.commit()

    conn.close()


# ==========================================================
# LOAD HISTORY
# ==========================================================

def load_history():

    conn = sqlite3.connect(DATABASE)

    df = pd.read_sql(

        "SELECT * FROM predictions ORDER BY id DESC",

        conn

    )

    conn.close()

    return df


# ==========================================================
# DELETE HISTORY
# ==========================================================

def delete_prediction(record_id):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(

        "DELETE FROM predictions WHERE id=?",

        (record_id,)

    )

    conn.commit()

    conn.close()


# ==========================================================
# CLEAR DATABASE
# ==========================================================

def clear_history():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(

        "DELETE FROM predictions"

    )

    conn.commit()

    conn.close()


# ==========================================================
# DASHBOARD METRICS
# ==========================================================

def get_dashboard_metrics():

    df = load_history()

    if df.empty:

        return {

            "total_predictions":0,

            "high_risk":0,

            "average_probability":0

        }

    return {

        "total_predictions":len(df),

        "high_risk":len(

            df[df["risk"]=="🔴 HIGH"]

        ),

        "average_probability":

        round(

            df["probability"].mean(),

            2

        )

    }


# ==========================================================
# RECENT PREDICTIONS
# ==========================================================

def recent_predictions(limit=5):

    conn = sqlite3.connect(DATABASE)

    df = pd.read_sql(

        f"""

        SELECT *

        FROM predictions

        ORDER BY id DESC

        LIMIT {limit}

        """,

        conn

    )

    conn.close()

    return df
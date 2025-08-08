import pandas as pd

def transform_churn_data(df):
    df.columns = [c.strip().replace(" ", "_").lower() for c in df.columns]

    # Convert 'TotalCharges' to numeric
    df["totalcharges"] = pd.to_numeric(df["totalcharges"], errors="coerce")

    # Drop rows with missing values
    df = df.dropna()

    # Convert 'SeniorCitizen' to binary label
    df["seniorcitizen"] = df["seniorcitizen"].astype(int)

    # Binary encoding for churn
    df["churn_flag"] = df["churn"].apply(lambda x: 1 if x == "Yes" else 0)

    # Tenure buckets
    df["tenure_group"] = pd.cut(
        df["tenure"],
        bins=[0, 12, 24, 48, 60, 100],
        labels=["0–12", "13–24", "25–48", "49–60", "60+"]
    )

    return df

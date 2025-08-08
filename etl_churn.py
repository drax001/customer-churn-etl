import pandas as pd
import sqlite3
import yaml
from churn_utils import transform_churn_data

def load_config():
    with open("config.yaml") as f:
        return yaml.safe_load(f)

def extract(csv_path):
    return pd.read_csv(csv_path)

def load_to_db(df, db_path, table_name):
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()
    print(f"✅ Loaded {len(df)} rows to '{table_name}' in {db_path}")

def run_etl():
    config = load_config()
    print("🚀 Starting Churn ETL...")

    df_raw = extract(config["source_csv"])
    print("📥 Extracted raw churn data.")

    df_clean = transform_churn_data(df_raw)
    print("🧹 Transformed churn data.")

    load_to_db(df_clean, config["database"], config["table"])
    print("🏁 ETL complete!")

if __name__ == "__main__":
    run_etl()

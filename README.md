# 🔄 Customer Churn Data Pipeline

This ETL pipeline processes real-world customer churn data, engineers features like churn flags and tenure groups, and loads the results into a local SQLite database for analysis or modeling.

## 🧾 Dataset
[Telco Customer Churn – Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

## 🛠 Features
- Converts TotalCharges to numeric
- Adds churn binary flag
- Creates tenure buckets
- Saves clean data to SQLite (`churn.db`)

## 🚀 How to Run

1. Download the dataset and save as:
   `data/telco_churn.csv`

2. Install dependencies:
   ```bash
   pip install -r requirements.txt

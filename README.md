# 🏦 Alternative Credit Scoring Tool for SMEs

This repository contains an end-to-end Big Data and Machine Learning solution designed to assess the creditworthiness of Small and Medium Enterprises (SMEs) in sub-Saharan Africa.

## 🚀 The Pipeline
1. **ETL (Databricks/PySpark):** Ingested raw behavioral data into Delta Tables.
2. **Feature Engineering:** - **Insurance Penetration:** Aggregated insurance product uptake—a key indicator of risk mitigation behavior.
   - **Financial Inclusion Index:** Composite score of digital payment usage.
   - **Cashflow Stability:** Net margin calculation between business turnover and expenses.
3. **ML Model:** A Weighted Random Forest Classifier (Scikit-Learn/PySpark MLlib) designed to handle class imbalance (Low/Medium/High risk).

## 🛠️ How to Run Locally

### 1. Setup Environment
```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
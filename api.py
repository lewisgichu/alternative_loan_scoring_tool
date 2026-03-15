from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np

app = FastAPI(title="Alternative Credit Scoring API")

# Load your model
model = joblib.load("model.joblib")

class ApplicantData(BaseModel):
    owner_age: int
    business_age_total_months: float
    personal_income: float
    business_expenses: float
    business_turnover: float
    insurance_penetration: float
    financial_inclusion_index: float
    financial_discipline_index: float
    digital_footprint: float
    cash_flow_stress_score: float = 0.0
    credit_risk_exposure: float = 0.0

@app.post("/score")
def predict_risk(data: ApplicantData):
    # 1. Calculate the Derived Features the model expects 
    cashflow_stability = data.business_turnover - data.business_expenses
    
    # Business stability score logic from our analysis:
    if data.business_age_total_months >= 60:
        stability_score = 3
    elif data.business_age_total_months >= 24:
        stability_score = 2
    else:
        stability_score = 1

    # 2. Create the full 13-feature list in the EXACT order used in training 
    features = {
        "owner_age": data.owner_age,
        "business_age_total_months": data.business_age_total_months,
        "personal_income": data.personal_income,
        "business_expenses": data.business_expenses,
        "business_turnover": data.business_turnover,
        "cashflow_stability_index": cashflow_stability,
        "business_stability_score": stability_score,
        "financial_discipline_index": data.financial_discipline_index,
        "financial_inclusion_index": data.financial_inclusion_index,
        "insurance_penetration": data.insurance_penetration,
        "digital_footprint": data.digital_footprint,
        "cash_flow_stress_score": data.cash_flow_stress_score,
        "credit_risk_exposure": data.credit_risk_exposure
    }
    
    input_df = pd.DataFrame([features])
    
    # 3. Generate prediction
    # We use .values to avoid the 'feature names' warning
    prediction_idx = model.predict(input_df.values)[0]
    probabilities = model.predict_proba(input_df.values)[0]
    
    # Map numerical labels back to text 
    # Based on our Label Mapping: 0: High, 1: Low, 2: Medium
    risk_mapping = {0: "High", 1: "Low", 2: "Medium"}
    
    return {
        "risk_level": risk_mapping.get(int(prediction_idx), "Unknown"),
        "confidence": round(float(np.max(probabilities)), 2)
    }
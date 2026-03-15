import streamlit as st
import requests
import pandas as pd

# 1. Page Configuration
st.set_page_config(
    page_title="Alt-Score | Business Intelligence",
    page_icon="🏦",
    layout="wide"
)

# 2. Custom CSS for Professional Styling
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #004a99; color: white; }
    .footer { position: fixed; left: 0; bottom: 0; width: 100%; background-color: white; color: #6c757d; text-align: center; padding: 10px; border-top: 1px solid #dee2e6; }
    </style>
    """, unsafe_allow_html=True)

# 3. Sidebar: Navigation and Instructions
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/bank.png", width=80)
    st.title("Alt-Score SME")
    st.info("Alternative Credit Scoring tool for the Sub-Saharan African market.")
    
    st.subheader("How to use")
    st.write("1. Enter business and owner details.")
    st.write("2. Click 'Run Risk Assessment'.")
    st.write("3. Review the confidence score and risk category.")
    
    st.divider()
    st.markdown("### 🔍 Model Transparency")
    st.caption("This model evaluates 'Alternative' data—behavioral signals like insurance uptake and digital footprint—to bridge the gap where traditional bank history is missing.")

# 4. Header Section
st.title("🏦 SME Alternative Credit Assessment Portal")
st.markdown("---")

# 5. Main Content: Layout into two columns
col_form, col_info = st.columns([2, 1])

with col_form:
    st.subheader("📋 Applicant Information")
    with st.expander("Personal & Business Demographics", expanded=True):
        c1, c2 = st.columns(2)
        owner_age = c1.number_input("Owner Age", 18, 100, 40)
        biz_age = c2.number_input("Business Age (Months)", 0, 1200, 48)
        personal_income = c1.number_input("Monthly Personal Income (KES)", 0.0, value=25000.0)
        biz_expenses = c2.number_input("Monthly Business Expenses (KES)", 0.0, value=15000.0)
        biz_turnover = st.number_input("Monthly Business Turnover (KES)", 0.0, value=50000.0)

    with st.expander("Alternative Behavioral Data", expanded=True):
        c3, c4 = st.columns(2)
        ins_pen = c3.select_slider("Insurance Uptake Index", options=[0, 1, 2, 3, 4], value=1, help="Number of insurance products (Medical, Funeral, Motor, etc.)")
        fin_inc = c4.select_slider("Financial Inclusion Index", options=[0, 1, 2, 3, 4], value=2, help="Uptake of Mobile Money, Debit Cards, etc.")
        digital_foot = st.slider("Digital Footprint Score", 0.0, 4.0, 2.0, help="Frequency of Internet Banking and Digital Transaction usage.")

    if st.button("🚀 Run Risk Assessment"):
        payload = {
            "owner_age": owner_age,
            "business_age_total_months": biz_age,
            "personal_income": personal_income,
            "business_expenses": biz_expenses,
            "business_turnover": biz_turnover,
            "insurance_penetration": float(ins_pen),
            "financial_inclusion_index": float(fin_inc),
            "financial_discipline_index": 1.0,
            "digital_footprint": digital_foot
        }
        
        try:
            response = requests.post("http://127.0.0.1:8000/score", json=payload)
            result = response.json()
            
            # Display Results professionally
            st.divider()
            st.subheader("Resulting Risk Profile")
            r1, r2 = st.columns(2)
            
            risk = result['risk_level']
            if risk == "Low":
                r1.success(f"### RISK LEVEL: {risk}")
            elif risk == "Medium":
                r1.warning(f"### RISK LEVEL: {risk}")
            else:
                r1.error(f"### RISK LEVEL: {risk}")
            
            r2.metric("Confidence Score", f"{result['confidence']*100}%")
            
        except:
            st.error("Backend API Connection Failed. Check if 'api.py' is running.")

with col_info:
    st.subheader("💡 Why this matters")
    st.markdown("""
    **Traditional Credit** often ignores entrepreneurs without bank statements. 
    **Alt-Score** uses:
    * **Insurance Penetration:** High insurance uptake strongly correlates with financial planning and lower default risk.
    * **Financial Inclusion:** Usage of mobile money signals digital literacy and transaction transparency.
    * **Cashflow Stability:** The delta between turnover and expenses reveals true repayment capacity.
    """)
    st.info("The Weighted Random Forest model addresses class imbalance to ensure fair scoring for underserved segments.")

# 6. Footer
st.markdown("""<div class="footer">© 2026 Alt-Score BI Portal | Developed by Lewis Mwangi Gichuki</div>""", unsafe_allow_html=True)
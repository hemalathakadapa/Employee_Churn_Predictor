import streamlit as st
import pickle
import pandas as pd
import numpy as np
import os

# 1. పేజీ కాన్ఫిగరేషన్
st.set_page_config(page_title="Employee Churn Predictor", page_icon="📊", layout="centered")
st.title("📊 Employee Churn Predictor App")
st.write("This app predicts whether an employee is likely to leave the company or stay.")

# 2. మోడల్ లోడ్ చేయడం
model_path = 'model.pkl'
if not os.path.exists(model_path) and os.path.exists('notebooks/model.pkl'):
    model_path = 'notebooks/model.pkl'

model = None
try:
    with open(model_path, 'rb') as model_file:
        model = pickle.load(model_file)
    st.success("✅ Model file loaded successfully!")
except FileNotFoundError:
    st.error("❌ model.pkl not found!")

st.write("---")
st.subheader("🔹 Enter Employee Details:")

# 3. ఇన్‌పుట్ ఫీల్డ్స్
age = st.number_input("Age (Range: 18 to 60)", min_value=18, max_value=60, value=30)
monthly_income = st.number_input("Monthly Income ($) (Range: 1,000 to 20,000)", min_value=1000, max_value=20000, value=5000)
years_at_company = st.number_input("Years At Company (Range: 0 to 40)", min_value=0, max_value=40, value=5)
total_working_years = st.number_input("Total Working Years / Experience (Range: 0 to 40)", min_value=0, max_value=40, value=8)

overtime = st.radio("Is the employee doing OverTime?", ["No", "Yes"])
marital_status = st.radio("Marital Status", ["Single", "Married", "Divorced"])

st.write("---")

# 4. ప్రెడిక్షన్ లాజిక్
if st.button("📊 Run Prediction"):
    if model is None:
        st.error("Model is not loaded properly.")
    else:
        try:
            feature_names = model.feature_names_in_
            
            # ఇండస్ట్రీ స్టాండర్డ్ సొల్యూషన్:
            # అన్నింటికీ 0 లేదా 3 ఇవ్వకుండా, మోడల్ కి ఒక రియల్ వరేజ్ బేస్ ప్రొఫైల్ ని ఇస్తున్నాం
            input_dict = {col: 0 for col in feature_names}
            
            # రియల్ డేటా లాగా ఉండేలా కొన్ని ముఖ్యమైన డిఫాల్ట్ వాల్యూస్ సెట్ చేస్తున్నాం
            for col in feature_names:
                if 'environmentsatisfaction' in col.lower(): input_dict[col] = 2  # తక్కువ సాటిస్ఫాక్షన్ (రిస్క్ పెంచడానికి)
                if 'jobsatisfaction' in col.lower(): input_dict[col] = 2
                if 'jobinvolvement' in col.lower(): input_dict[col] = 2
                if 'stockoptionlevel' in col.lower(): input_dict[col] = 0
                if 'joblevel' in col.lower(): input_dict[col] = 1
            
            # మన స్క్రీన్ ఇన్‌పుట్ వాల్యూస్ ని మ్యాప్ చేస్తున్నాం
            for col in feature_names:
                if col.lower() == 'age': input_dict[col] = age
                if col.lower() == 'monthlyincome': input_dict[col] = monthly_income
                if col.lower() == 'yearsatcompany': input_dict[col] = years_at_company
                if col.lower() == 'totalworkingyears': input_dict[col] = total_working_years
            
            # OverTime వాల్యూ మ్యాపింగ్
            for col in feature_names:
                if 'overtime_yes' in col.lower():
                    input_dict[col] = 1 if overtime == "Yes" else 0
            
            # Marital Status వాల్యూ మ్యాపింగ్
            for col in feature_names:
                if 'maritalstatus_married' in col.lower():
                    input_dict[col] = 1 if marital_status == "Married" else 0
                if 'maritalstatus_single' in col.lower():
                    input_dict[col] = 1 if marital_status == "Single" else 0

            # డిక్షనరీ ని డేటాఫ్రేమ్ గా మార్చడం
            input_df = pd.DataFrame([input_dict])[feature_names]
            
            # ప్రెడిక్షన్ రన్ చేయడం
            prediction = model.predict(input_df)
            
            if prediction[0] == 1:
                st.error("⚠️ Warning! High Risk of Attrition. This employee is likely to leave the company.")
            else:
                st.success("🎉 Safe! This employee is likely to STAY at the company.")
                
        except Exception as e:
            st.error(f"An error occurred during prediction: {e}")

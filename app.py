import streamlit as st
import pickle

# Load trained model
model = pickle.load(open("loan_model.pkl", "rb"))

st.title("🏦 Loan Eligibility Predictor")
st.write("Enter applicant details to check loan eligibility")

# Input fields
gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])   # NEW field
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_employed = st.selectbox("Self Employed", ["Yes", "No"])
property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

applicant_income = st.number_input("Applicant Income", min_value=0)
coapplicant_income = st.number_input("Coapplicant Income", min_value=0)
loan_amount = st.number_input("Loan Amount", min_value=0)
loan_amount_term = st.number_input("Loan Amount Term (in months)", min_value=0)
credit_history = st.selectbox("Credit History", [0, 1])

# Encoding mappings
gender_map = {"Male":1, "Female":0}
married_map = {"Yes":1, "No":0}
education_map = {"Graduate":1, "Not Graduate":0}
self_employed_map = {"Yes":1, "No":0}
property_map = {"Urban":2, "Semiurban":1, "Rural":0}
dependents_map = {"0":0, "1":1, "2":2, "3+":3}

# Feature vector (11 features)
features = [
    gender_map[gender],
    married_map[married],
    education_map[education],
    self_employed_map[self_employed],
    dependents_map[dependents],   # included now
    applicant_income,
    coapplicant_income,
    loan_amount,
    loan_amount_term,
    credit_history,
    property_map[property_area]
]

# Prediction
if st.button("Predict Loan Eligibility"):
    prediction = model.predict([features])[0]
    if prediction == 1:
        st.success("✅ Eligible for Loan")
    else:
        st.error("❌ Not Eligible for Loan")

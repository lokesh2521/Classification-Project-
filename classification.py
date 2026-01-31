import streamlit as st
import pandas as pd
import joblib

model = joblib.load("rf_model.pkl")

st.title("❤️ Heart Disease Prediction")
st.header("Enter Patient Details")

# -------- CATEGORICAL DROPDOWNS --------
sex = st.selectbox("Sex", ["Female", "Male"])

chestpain = st.selectbox("Chest Pain Type", {
    "Typical Angina": 0,
    "Atypical Angina": 1,
    "Non-anginal Pain": 2,
    "Asymptomatic": 3
}.keys())

fastingbs = st.selectbox("Fasting Blood Sugar >120 mg/dl", ["No", "Yes"])

maxhr = st.number_input("Maximum Heart Rate", 60, 220, 150)

exerciseangina = st.selectbox("Exercise Induced Angina", ["No", "Yes"])

oldpeak = st.number_input("Oldpeak (ST depression)", 0.0, 6.0, 1.0)

st_slope = st.selectbox("ST Slope", {
    "Upsloping": 0,
    "Flat": 1,
    "Downsloping": 2
}.keys())

# -------- CONVERT TO MODEL VALUES --------
sex = 1 if sex == "Male" else 0
fastingbs = 1 if fastingbs == "Yes" else 0
exerciseangina = 1 if exerciseangina == "Yes" else 0

chestpain = {
    "Typical Angina": 0,
    "Atypical Angina": 1,
    "Non-anginal Pain": 2,
    "Asymptomatic": 3
}[chestpain]

st_slope = {
    "Upsloping": 0,
    "Flat": 1,
    "Downsloping": 2
}[st_slope]

# -------- PREDICTION --------
if st.button("Predict"):
    input_df = pd.DataFrame([[sex, chestpain, fastingbs, maxhr,
                              exerciseangina, oldpeak, st_slope]],
                            columns=['Sex', 'ChestPainType', 'FastingBS',
                                     'MaxHR', 'ExerciseAngina', 'Oldpeak', 'ST_Slope'])

    prediction = model.predict(input_df)

    if prediction[0] == 1:
        st.error("⚠ High Risk of Heart Disease")
    else:
        st.success("✅ Low Risk of Heart Disease")

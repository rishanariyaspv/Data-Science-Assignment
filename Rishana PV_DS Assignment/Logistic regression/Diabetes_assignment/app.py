import streamlit as st
import pickle
import numpy as np

with open("logistic_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Diabetes Prediction App")

st.write("Enter patient details below:")

pregnancies = st.number_input("Pregnancies", min_value=0)
glucose = st.number_input("Glucose", min_value=0)
blood_pressure = st.number_input("Blood Pressure", min_value=0)
skin_thickness = st.number_input("Skin Thickness", min_value=0)
insulin = st.number_input("Insulin", min_value=0)
bmi = st.number_input("BMI", min_value=0.0)
dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0)
age = st.number_input("Age", min_value=1)

if st.button("Predict"):

    features = np.array([[pregnancies,
                          glucose,
                          blood_pressure,
                          skin_thickness,
                          insulin,
                          bmi,
                          dpf,
                          age]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("Patient is likely Diabetic")
    else:
        st.success("Patient is not Diabetic")
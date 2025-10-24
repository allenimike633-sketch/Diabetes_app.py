import streamlit as st
import pandas as pd
import joblib
 
#load model
model = joblib.load('diabetes_app.pkl')

#App title and intro
st.set_page_config(page_title="Diabetes Prediction App",layout="centered")
st.title("Diabetes Prediction App")
st.write("Fill in the details below to predict the liklihood of Diabetes")

#Input form
with st.form("Prediction form"):
    st.subheader("Enter Patient Data")
 
    col1,col2 = st.columns(2)

    with col1:
        Pregnancies = st.slider("Pregnancies",0,10,step=1)
        Glucose = st.slider("Glucose",0,200,120)
        BloodPressure = st.slider("BloodPressure",0,140,70)
        BMI = st.number_input("BMI",min_value = 0.0,max_value=70.0,value=25.0)

    with col2:
        SkinThickness = st.slider("SkinThickness",0,100,20)
        Insulin = st.slider("Insulin",0,900,80)
        DiabetesPedigreeFuntion = st.number_input("DiabetesPedigreeFunction",0.0,2.5,0.5)
        Age = st.selectbox("Age",options=[i for i in range(18,81,1)],index=2)
    
    submitted = st.form_submit_button("Predict")

#Prediction Logic
if submitted:
    input_data = pd.DataFrame([[Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFuntion,Age]],
                              columns = ['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age'])
    
    prediction = model.predict(input_data)[0]
    
    if prediction == 1:
        st.error("Prediction : Likely Positive for Diabetes. Please seek medical attention.")
    else:
        st.success("Prediction: Negative for Diabetes.")
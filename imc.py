import streamlit as st

st.title("Welcome to the BMI Calculator")

weight = st.number_input("Enter your weight in Kg")
status = st.radio("Select your height format :",('cms','meters','feet'))
bmi=0
try:
    if status == 'cms':
        height = st.number_input('Centimeters')
        bmi = weight/((height/100)**2)
    elif status == 'meters':
        height = st.number_input('Meters')
        bmi = weight/((height)**2)
    else:
        height = st.number_input('feet')
        bmi = weight/((height/3.28)**2)
except:
    print("Zero division Error")

if(st.button("Calculate BMI")):
    st.write("Your BMI index is {}".format(round(bmi)))

if bmi<16:
    st.write("YOU ARE EXTREMELY UNDERWEIGHT")
elif 16<=bmi<18.5:
    st.write("YOU ARE UNDERWEIGHT")
elif 18.5<=bmi<25:
    st.write("YOU ARE HEALTY")
elif 25<=bmi<30:
    st.write("YOU ARE OVERWEIGHT")
elif bmi == 30:
    st.write("YOU ARE EXTREMELY OVERWEIGHT")

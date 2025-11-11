import pandas as pd
import streamlit as st

st.set_page_config("std_form", layout="centered")
st.title("STUDENT FORM")
st.write("write your name and marks")
with st.form("marks_form"):
    name = st.text_input("students_name",value="")
    python = st.number_input("Enter Python Marks (out of 100)",min_value=0,max_value=100)
    r = st.number_input("Enter r Marks (out of 100)",min_value=0,max_value=100)
    c = st.number_input("Enter c Marks (out of 100)",min_value=0,max_value=100)
    submit = st.form_submit_button("sumbit")
    
    
def std_percentage(marks):
    total = sum(marks)
    percentage = (total / 300) * 100
    return percentage

def std_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"
if submit:
    marks = [python, r, c]
    percentage = std_percentage(marks)
    grade = std_grade(percentage)
    st.write(f"Percentage: {percentage:.2f}%")
    st.write(f"Grade: {grade}")
    
    data = {
        "Name": [name],
        "Python Marks": [python],
        "R Marks": [r],
        "C Marks": [c],
        "Percentage": [percentage],
        "Grade": [grade]
    }
    
    df = pd.DataFrame(data)
    st.success("Form submitted successfully!")
    st.dataframe(df)
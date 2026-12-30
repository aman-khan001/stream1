import streamlit as st

st.title("Welcome to the Avion Students Portal!")

name = st.text_input("Please enter your name")
course = st.selectbox("Course:", ["Python", "Java", "C/C++", "Digital Marketing"])

if st.button("Enroll"):
    if name.strip():
        st.success(f"{name} is enrolled, selected course is {course}")

    else:
        st.error("Pelease enter your name")
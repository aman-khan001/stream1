import streamlit as st


st.text_input("Enter the name here", "aman")
st.text_area("Enter your message here")
st.selectbox("Cities", ["Dewas", "Bhopal", "Indore", "Ujjain", "Ratlam", "Dholakpur"])
st.multiselect("Cities", ["Dewas", "Bhopal", "Indore", "Ujjain", "Ratlam", "Dholakpur"])
st.checkbox("Male")
st.checkbox("Female")
st.radio("Cities", ["Dewas", "Bhopal", "Indore"])

st.slider("Age", 18, 75)

st.date_input("Date")
st.time_input("Time")
st.file_uploader("Upload your file")
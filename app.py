import streamlit as st

st.set_page_config(
    page_title="Leap year app",
    page_icon="☠️"
)

st.title("Welcome to Streamlit Application")
st.write("This is our first application")

# name = st.text_input("Enter your name")
year = st.number_input("Enter year here")

if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    st.subheader(f"{year} is a leap year!")
else:
    st.subheader(f"{year} is not a leap year!")






#
# st.write("Hello! ", name)
# st.write("Your age is", age)


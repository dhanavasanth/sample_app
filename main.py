import streamlit as st

st.title("My application")

name = st.text_input("Please enter your name")

if name is not None and st.button("Submit"):
    st.write(f"Hello {name}")


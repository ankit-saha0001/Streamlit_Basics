## IMporting the streamlit 
import streamlit as st
##Title
st.title(f"Welcome to Streamlit")
## Input of the name
name=st.text_input(f"Please enter your name:")
## Button function
if st.button("Greet Me"):
    st.write(f"Hello, {name}!")
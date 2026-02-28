import streamlit as st

st.title("🚀 My First Docker Streamlit App")

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello {name}, Docker + Streamlit working!")
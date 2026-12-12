import streamlit as st
from streamlit_timeline import st_timeline

st.title("Gen-z history")
st.write("welcome to The history of Generation-Z a generation with the digital native of Mobile ")

timeline_data = [
    {"date": "1995-01-01", "title": "Generation-Z born"},
    {"date": "2007-01-01", "title": "Smartphone introduced"},
    {"date": "2010-01-01", "title": "Social media becomes popular"},
]

st_timeline(timeline_data)


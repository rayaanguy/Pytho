import streamlit as st

st.title("Gen-z history")
st.write("Welcome to the history of Generation-Z, a generation born as digital natives.")

timeline_data = [
    ("1995", "Generation-Z born"),
    ("2007", "Smartphone introduced"),
    ("2010", "Social media becomes popular"),
    ("2015", "rise of streaming platforms"),
    ("2019", "Global climate strikes"),
    ("2020", "Pandemic outbreak"),
    ("2021", "Rise of remote work and online working"),
    ("2022", "focusing on mental health and well-being"),
    

]

for date, title in timeline_data:
    st.markdown(f"**{date}** - {title}")


import streamlit as st
from src.generator import explain_sql

st.set_page_config(page_title="AI SQL Explainer")

st.title("🗄️ AI SQL Explainer")

sql_query = st.text_area(
    "Paste SQL Query",
    height=250,
    placeholder="SELECT * FROM employees WHERE salary > 50000;"
)

if st.button("Explain SQL Query"):

    if sql_query:

        explanation = explain_sql(sql_query)

        st.subheader("Explanation")

        st.write(explanation)

    else:
        st.warning("Please enter an SQL query.")
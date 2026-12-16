import streamlit as st
from pathlib import Path
import runpy

answer = runpy.run_path(str(Path(__file__).with_name("main.py")))["answer"]

st.set_page_config(page_title="RetailIQ | Ask")
st.title("Ask RetailIQ")
st.caption(
    "Synthetic data · INR · Check the selected measure and filters before using a result."
)
q = st.text_input(
    "Ask about revenue, profit, margin (%), orders, units or customers",
    "profit by product in 2025",
)
st.write(
    "Try “sales by month in 2024” or “customers by region”. Use one metric at a time."
)
try:
    sql, params, rows = answer(q)
    st.code(sql, language="sql")
    if params:
        st.caption("Year filter · " + params[0])
    st.dataframe(rows, hide_index=True)
    if len(rows) > 1:
        st.bar_chart(rows, x="bucket", y=list(rows[0])[-1])
except (ValueError, OSError) as error:
    st.warning(str(error))

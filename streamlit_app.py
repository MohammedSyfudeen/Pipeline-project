''
import streamlit as st
from core import calculate_emi

st.title("EMI Calculator")
principal = st.number_input("Principal Amount", min_value=0.0, value=100000.0)
rate = st.number_input("Annual Interest Rate (%)", min_value=0.0, value=8.0)
tenure = st.number_input("Tenure (months)", min_value=1, value=12)

if st.button("Calculate EMI"):
    emi = calculate_emi(principal, rate, tenure)
    st.success(f"Your EMI is: {emi:.2f}")

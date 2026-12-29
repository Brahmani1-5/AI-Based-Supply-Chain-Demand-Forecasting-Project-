import streamlit as st
import pandas as pd

st.title("Supply Chain Demand Forecasting")
st.write("Predict future product demand based on past sales.")

month = st.slider("Select Month", 1, 12, 1)
price = st.number_input("Product Price", 100, 5000, 500)
stock = st.number_input("Available Stock", 0, 10000, 1000)

if st.button("Predict Demand"):
    demand = int(1000 - price * 0.5 + month * 50)
    if demand < 0:
        demand = 100
    st.success(f"Predicted Demand: {demand} units")
    if stock < demand:
        st.error("Stock is less. Order more products.")
    else:
        st.info("Stock is sufficient.")

st.subheader("Past Sales Data")
data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [800, 950, 1100, 900, 1300, 1500],
    "Demand": [850, 1000, 1150, 950, 1400, 1600]
})
st.dataframe(data)
st.line_chart(data.set_index("Month"))

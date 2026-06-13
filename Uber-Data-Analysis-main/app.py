import streamlit as st

st.set_page_config(
    page_title="Smart Ride Fare Prediction",
    page_icon="🚖",
    layout="centered"
)

st.title("🚖 Smart Ride Fare Prediction")

st.markdown(
    """
    Predict ride fare based on trip details using Machine Learning.
    """
)

st.divider()

distance = st.number_input(
    "Distance (miles)",
    min_value=0.0,
    value=1.0
)

surge = st.number_input(
    "Surge Multiplier",
    min_value=1.0,
    value=1.0
)

ride_type = st.selectbox(
    "Ride Type",
    ["UberX", "UberXL", "Black", "Shared"]
)

if st.button("Predict Fare"):

    predicted_fare = distance * 2.5 * surge

    if ride_type == "UberXL":
        predicted_fare *= 1.5

    elif ride_type == "Black":
        predicted_fare *= 2

    elif ride_type == "Shared":
        predicted_fare *= 0.8

    st.success(
        f"Estimated Fare: ${predicted_fare:.2f}"
    )
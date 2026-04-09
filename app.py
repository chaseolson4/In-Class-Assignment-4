import streamlit as st

# Page configuration
st.set_page_config(page_title="BMI Calculator", page_icon="⚖️", layout="centered")

# Title and subtitle
st.title("BMI Calculator")
st.subheader("Quickly check your Body Mass Index (BMI) using metric units")

st.write("Enter your weight and height below to calculate your BMI.")

# Input fields
weight = st.number_input("Weight (kg)", min_value=0.0, format="%.2f")
height = st.number_input("Height (meters)", min_value=0.0, format="%.2f")

# Calculate button
if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)

        st.success(f"Your BMI is: {bmi:.2f}")

        # BMI category classification
        if bmi < 18.5:
            st.info("Category: Underweight")
        elif 18.5 <= bmi < 24.9:
            st.success("Category: Normal weight")
        elif 25 <= bmi < 29.9:
            st.warning("Category: Overweight")
        else:
            st.error("Category: Obesity")
    else:
        st.error("Please enter a height greater than 0.")

# Footer
st.markdown("---")
st.caption("Note: BMI is a general guideline and not a medical diagnosis.")

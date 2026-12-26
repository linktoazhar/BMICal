import streamlit as st

st.set_page_config(
    page_title="BMI Calculator",
    st.subheader("Streamlit App"),
    page_icon="⚖️",
    layout="centered",
)

st.title("⚖️ BMI Calculator")
st.caption("Calculate your Body Mass Index and see where you fall on the standard scale.")

# Unit selection
unit = st.radio("Units", ["Metric (kg, cm)", "Imperial (lb, ft/in)"], horizontal=True)

col1, col2 = st.columns(2)

if unit == "Metric (kg, cm)":
    with col1:
        weight_kg = st.number_input(
            "Weight (kg)", min_value=1.0, max_value=500.0, value=70.0, step=0.5
        )
    with col2:
        height_cm = st.number_input(
            "Height (cm)", min_value=30.0, max_value=300.0, value=175.0, step=0.5
        )
    height_m = height_cm / 100.0
    bmi = weight_kg / (height_m**2)
else:
    with col1:
        weight_lb = st.number_input(
            "Weight (lb)", min_value=2.0, max_value=1100.0, value=154.0, step=1.0
        )
    with col2:
        h_col1, h_col2 = st.columns(2)
        with h_col1:
            feet = st.number_input("Feet", min_value=1, max_value=9, value=5, step=1)
        with h_col2:
            inches = st.number_input(
                "Inches", min_value=0.0, max_value=11.9, value=9.0, step=0.5
            )
    total_inches = (feet * 12.0) + inches
    bmi = (weight_lb / (total_inches**2)) * 703.0


def classify_bmi(value: float) -> tuple[str, str, str]:
    if value < 18.5:
        return "Underweight", "info", "Below the standard reference range."
    if value < 25.0:
        return "Normal weight", "success", "Within the standard reference range."
    if value < 30.0:
        return "Overweight", "warning", "Above the standard reference range."
    return "Obesity", "error", "Significantly above the standard reference range."


category, status_type, note = classify_bmi(bmi)

st.divider()

m1, m2 = st.columns(2)
m1.metric("Your BMI", f"{bmi:.1f}")
m2.metric("Category", category)

getattr(st, status_type)(f"**{category}** — {note}")

# Simple visual progress bar scaled to a 10–45 BMI range
normalized = max(0.0, min(1.0, (bmi - 10.0) / (45.0 - 10.0)))
st.progress(normalized, text=f"Scale position (10–45 range): {bmi:.1f}")

with st.expander("BMI Reference Ranges (Adults)"):
    st.markdown(
        """
        | Category | BMI Range (kg/m²) |
        | :--- | :--- |
        | Underweight | Less than 18.5 |
        | Normal weight | 18.5 – 24.9 |
        | Overweight | 25.0 – 29.9 |
        | Obesity | 30.0 or higher |
        """
    )
    st.caption(
        "BMI is a screening tool for adults and does not directly measure body fat, "
        "muscle mass, or distribution."
    )

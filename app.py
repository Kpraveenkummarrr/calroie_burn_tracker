import streamlit as st
import numpy as np
import pandas as pd
import pickle
import plotly.express as px
import plotly.graph_objects as go

# Page config
st.set_page_config(
    page_title="🔥 Calorie Burn Tracker",
    page_icon="🔥",
    layout="wide"
)

# Load model
model = pickle.load(open("calorie_model.pkl", "rb"))

# Title
st.markdown(
    "<h1 style='text-align:center; color:#ff4b4b;'>🔥 Calorie Burn Tracker</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center;'>AI Powered Fitness & Health Dashboard</p>",
    unsafe_allow_html=True
)

# Sidebar Inputs
st.sidebar.header("🏃 User Details")

age = st.sidebar.number_input("Age", 10, 80, 25)
weight = st.sidebar.number_input("Weight (kg)", 30.0, 150.0, 70.0)
height = st.sidebar.number_input("Height (cm)", 120.0, 210.0, 175.0)
duration = st.sidebar.slider("Workout Duration (min)", 5, 120, 30)
heart_rate = st.sidebar.slider("Heart Rate (bpm)", 60, 200, 120)

# Predict Button
if st.sidebar.button("🔥 Calculate Calories"):

    # Prediction
    input_data = np.array([[age, weight, height, duration, heart_rate]])
    calories = model.predict(input_data)[0]

    bmi = weight / ((height / 100) ** 2)

    col1, col2, col3 = st.columns(3)

    # Calories Card
    col1.metric(
        label="🔥 Calories Burned",
        value=f"{round(calories,2)} kcal"
    )

    # BMI Card
    col2.metric(
        label="⚖️ BMI",
        value=round(bmi, 2)
    )

    # Status
    if bmi < 18.5:
        status = "Underweight"
        color = "orange"
    elif bmi < 25:
        status = "Healthy"
        color = "green"
    else:
        status = "Overweight"
        color = "red"

    col3.markdown(
        f"<h3 style='color:{color}; text-align:center;'>{status}</h3>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    # 🔹 Bar Chart
    bar_df = pd.DataFrame({
        "Metric": ["Calories", "Duration", "Heart Rate"],
        "Value": [calories, duration, heart_rate]
    })

    bar_fig = px.bar(
        bar_df,
        x="Metric",
        y="Value",
        color="Metric",
        title="📊 Workout Summary",
        template="plotly_dark"
    )

    st.plotly_chart(bar_fig, use_container_width=True)

    # 🔹 Gauge Chart (Calories)
    gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=calories,
        title={'text': "🔥 Calories Burn Gauge"},
        gauge={
            'axis': {'range': [0, 800]},
            'bar': {'color': "#ff4b4b"},
            'steps': [
                {'range': [0, 300], 'color': "lightgreen"},
                {'range': [300, 600], 'color': "orange"},
                {'range': [600, 800], 'color': "red"}
            ],
        }
    ))

    st.plotly_chart(gauge, use_container_width=True)

    # 🔹 History Table (Demo)
    history = pd.DataFrame({
        "Age": [age],
        "Weight": [weight],
        "Duration": [duration],
        "Heart Rate": [heart_rate],
        "Calories": [round(calories,2)]
    })

    st.subheader("📅 Workout History")
    st.dataframe(history)

    # AI Suggestion
    st.info(
        "💡 Tip: Increase workout duration by 10 minutes to burn more calories!"
    )

else:
    st.markdown(
        "<h3 style='text-align:center; color:gray;'>Enter details in sidebar 👈</h3>",
        unsafe_allow_html=True
    )

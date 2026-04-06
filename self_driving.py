import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("🚗 Self-Driving Car Sensor Noise")

    distance = st.slider("Actual Distance (m)", 1, 100, 20)
    noise_level = st.slider("Noise Level", 0, 20, 5)

    measurements = distance + np.random.randn(100) * noise_level

    fig, ax = plt.subplots()
    ax.scatter(measurements, np.zeros_like(measurements), label="Measured")
    ax.axvline(distance, linestyle='--', label="True Distance")

    ax.set_xlabel("Distance")
    ax.set_yticks([])
    ax.legend()

    st.pyplot(fig)

    st.info("🌫️ Noise causes incorrect object detection in self-driving cars.")
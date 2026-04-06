import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("📍 GPS Accuracy Simulation")

    noise = st.slider("Noise Level", 1, 50, 10)

    true_x, true_y = 0, 0
    points_x = true_x + np.random.randn(100) * noise
    points_y = true_y + np.random.randn(100) * noise

    fig, ax = plt.subplots()
    ax.scatter(points_x, points_y, label="Measured Points")
    ax.scatter(true_x, true_y, color='red', label="True Position")

    ax.legend()
    st.pyplot(fig)

    st.info("🗺️ GPS errors occur due to buildings blocking signals.")
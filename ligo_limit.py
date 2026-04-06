import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("LIGO-Style Measurement Limit")

    P = st.slider("Laser Power (Arbitrary Units)", 1, 100, 10)

    power = np.linspace(1, 100, 500)

    shot_noise = 1 / np.sqrt(power)
    radiation_pressure = power * 0.01

    total_noise = np.sqrt(shot_noise**2 + radiation_pressure**2)

    fig, ax = plt.subplots()
    ax.plot(power, shot_noise, label="Shot Noise")
    ax.plot(power, radiation_pressure, label="Radiation Pressure Noise")
    ax.plot(power, total_noise, label="Total Noise")
    ax.set_xlabel("Laser Power")
    ax.set_ylabel("Noise")
    ax.legend()
    ax.set_title("Tradeoff Leading to Standard Quantum Limit")

    st.pyplot(fig)
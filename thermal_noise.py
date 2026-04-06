import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

k_B = 1.380649e-23  # Boltzmann constant

def run():
    st.header("Thermal Noise (Johnson–Nyquist Noise)")

    T = st.slider("Temperature (K)", 1, 500, 300)
    R = st.slider("Resistance (Ohms)", 1, 10000, 1000)
    B = st.slider("Bandwidth (Hz)", 1, 100000, 10000)

    Vrms = np.sqrt(4 * k_B * T * R * B)

    st.subheader(f"V_rms = {Vrms:.3e} Volts")

    samples = 10000
    noise = np.random.normal(0, Vrms, samples)

    fig, ax = plt.subplots()
    ax.hist(noise, bins=50)
    ax.set_title("Thermal Voltage Distribution")
    ax.set_xlabel("Voltage")
    ax.set_ylabel("Frequency")

    st.pyplot(fig)
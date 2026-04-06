import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

def run():
    st.header("Classical Thermal Noise")

    amplitude = st.slider("Noise Amplitude", 0.1, 5.0, 1.0)
    frequency = st.slider("Signal Frequency", 1, 20, 5)

    t = np.linspace(0, 2*np.pi, 1000)
    signal = np.sin(frequency * t)
    noise = amplitude * np.random.randn(1000)

    fig, ax = plt.subplots()
    ax.plot(t, signal + noise)
    ax.set_xlabel("Time")
    ax.set_ylabel("Amplitude")

    st.pyplot(fig)
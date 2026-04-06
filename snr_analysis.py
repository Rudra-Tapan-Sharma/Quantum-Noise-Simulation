import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("Signal-to-Noise Ratio")

    signal = st.slider("Signal Amplitude", 1, 100, 10)
    noise = st.slider("Noise Amplitude", 1, 100, 5)

    snr_linear = signal / noise
    snr_db = 20 * np.log10(snr_linear)

    st.subheader(f"SNR (Linear): {snr_linear:.2f}")
    st.subheader(f"SNR (dB): {snr_db:.2f} dB")

    x = np.linspace(0, 2*np.pi, 1000)
    y = signal*np.sin(x) + noise*np.random.randn(1000)

    fig, ax = plt.subplots()
    ax.plot(x, y)
    ax.set_title("Noisy Signal")

    st.pyplot(fig)
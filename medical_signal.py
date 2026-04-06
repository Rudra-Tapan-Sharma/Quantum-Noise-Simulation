import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("🏥 ECG Signal with Noise")

    noise_level = st.slider("Noise Level", 0.1, 2.0, 0.5)

    t = np.linspace(0, 1, 500)
    clean = np.sin(10 * 2 * np.pi * t)
    noise = noise_level * np.random.randn(500)

    noisy = clean + noise

    fig, ax = plt.subplots()
    ax.plot(t, clean, label="Clean Signal")
    ax.plot(t, noisy, label="Noisy Signal")
    ax.legend()

    st.pyplot(fig)

    st.info("❤️ High noise can make heart signals hard to detect.")
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("🧠 Brain Signal Detection (EEG Noise)")

    noise_level = st.slider("Noise Level", 0.1, 3.0, 1.0)

    t = np.linspace(0, 1, 500)

    # Simulated brain wave (alpha wave ~10 Hz)
    clean_signal = np.sin(2 * np.pi * 10 * t)

    noise = noise_level * np.random.randn(500)
    noisy_signal = clean_signal + noise

    # PLOT
    fig, ax = plt.subplots()
    ax.plot(t, clean_signal, label="Clean Brain Signal")
    ax.plot(t, noisy_signal, label="Noisy Signal", alpha=0.7)

    ax.set_xlabel("Time")
    ax.set_ylabel("Amplitude")
    ax.legend()

    st.pyplot(fig)

    # SNR calculation
    signal_power = np.mean(clean_signal**2)
    noise_power = np.mean(noise**2)
    snr = signal_power / noise_power

    st.subheader(f"SNR: {snr:.2f}")

    if snr > 1:
        st.success("🧠 Signal Detectable")
    else:
        st.error("⚠️ Signal Lost in Noise")

    st.info("🧠 EEG machines must reduce noise to accurately read brain activity.")
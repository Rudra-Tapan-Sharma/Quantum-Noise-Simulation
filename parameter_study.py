import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

def run():
    st.header("SNR vs Noise Level Study")

    signal_power = st.slider("Signal Power", 1, 100, 20)

    noise_levels = np.linspace(1, 50, 100)
    snr_values = signal_power / noise_levels

    fig, ax = plt.subplots()
    ax.plot(noise_levels, snr_values)
    ax.set_xlabel("Noise Level")
    ax.set_ylabel("SNR")

    st.pyplot(fig)
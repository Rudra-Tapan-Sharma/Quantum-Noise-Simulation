import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("📡 Mobile Network Signal Quality")

    distance = st.slider("Distance from Tower (km)", 1, 50, 5)
    interference = st.slider("Interference Level", 1, 100, 20)

    signal_power = 100 / distance
    noise_power = interference
    snr = signal_power / noise_power

    # QUALITY
    if snr > 2:
        quality = "🟢 Excellent"
    elif snr > 1:
        quality = "🟡 Good"
    else:
        quality = "🔴 Poor"

    st.subheader(f"SNR: {snr:.2f}")
    st.subheader(f"Call Quality: {quality}")

    # GRAPH
    distances = np.linspace(1, 50, 100)
    signal = 100 / distances
    noise = np.ones_like(distances) * interference

    fig, ax = plt.subplots()
    ax.plot(distances, signal, label="Signal Strength")
    ax.plot(distances, noise, label="Noise Level")
    ax.set_xlabel("Distance from Tower")
    ax.set_ylabel("Power")
    ax.legend()

    st.pyplot(fig)

    st.info("📍 Calls drop in elevators due to weak signal + high interference.")
    st.info("📍 Thick walls and concrete can reduce signal strength by up to 90%.")
    st.info("📍 Electronic devices like routers and microwaves create interference in wireless signals.")
    st.info("📍 Thermal noise increases with temperature, affecting signal clarity.")
    st.info("📍 Moving vehicles experience signal fluctuation due to Doppler shift.")
    st.info("📍 Higher frequency signals (like 5G mmWave) have shorter range but higher data rates.")
    

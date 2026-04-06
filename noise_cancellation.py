import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("🎧 Noise Cancellation (Headphones)")

    cancel = st.checkbox("Enable Noise Cancellation")

    t = np.linspace(0, 2*np.pi, 1000)
    noise = np.sin(10*t) + 0.5*np.random.randn(1000)

    if cancel:
        anti_noise = -noise
        result = noise + anti_noise
    else:
        result = noise

    fig, ax = plt.subplots()
    ax.plot(t, noise, label="Original Noise")

    if cancel:
        ax.plot(t, result, label="After Cancellation")

    ax.legend()
    st.pyplot(fig)

    st.info("🎵 ANC headphones cancel noise using opposite waves.")
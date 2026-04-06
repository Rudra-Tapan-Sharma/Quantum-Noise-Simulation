import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("📷 Camera Low-Light Noise")

    light = st.slider("Light Level", 1, 100, 20)
    iso = st.slider("ISO Sensitivity", 100, 6400, 800)

    noise_level = iso / light

    st.subheader(f"Noise Level: {noise_level:.2f}")

    # CREATE IMAGE
    image = np.ones((100, 100)) * 0.5
    noise = np.random.randn(100, 100) * (noise_level / 100)
    noisy_image = image + noise

    fig, ax = plt.subplots()
    ax.imshow(noisy_image, cmap='gray')
    ax.set_title("Simulated Noisy Image")
    ax.axis('off')

    st.pyplot(fig)

    st.info("🌙 Grainy photos occur due to low light and high ISO.")
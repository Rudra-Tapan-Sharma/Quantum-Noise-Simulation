import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("Sensor Precision Limit (Averaging)")

    N = st.slider("Number of Measurements (N)", 1, 10000, 100)

    noise_std = 1 / np.sqrt(N)

    st.subheader(f"Measurement Uncertainty ~ 1/√N = {noise_std:.4f}")

    N_vals = np.linspace(1, 10000, 500)
    uncertainty = 1 / np.sqrt(N_vals)

    fig, ax = plt.subplots()
    ax.plot(N_vals, uncertainty)
    ax.set_xlabel("Number of Measurements")
    ax.set_ylabel("Uncertainty")
    ax.set_title("Precision Improves as 1/√N")

    st.pyplot(fig)
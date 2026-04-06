import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("Shot Noise (Poisson Statistics)")

    N = st.slider("Average Photon Count", 1, 10000, 100)

    samples = 5000
    data = np.random.poisson(N, samples)

    st.write("Mean:", np.mean(data))
    st.write("Standard Deviation:", np.std(data))
    st.write("Expected √N:", np.sqrt(N))

    fig, ax = plt.subplots()
    ax.hist(data, bins=50)
    ax.set_title("Poisson Distribution")

    st.pyplot(fig)
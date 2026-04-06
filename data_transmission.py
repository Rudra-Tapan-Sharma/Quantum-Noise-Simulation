import streamlit as st
import random
import matplotlib.pyplot as plt

def run():
    st.header("💻 Data Transmission Errors")

    data = st.text_input("Enter Binary Data", "1010101010")
    error_rate = st.slider("Error Probability (%)", 0, 100, 10)

    original = [int(bit) for bit in data]
    received = []

    for bit in original:
        if random.randint(0,100) < error_rate:
            received.append(1 - bit)
        else:
            received.append(bit)

    st.subheader(f"Original: {data}")
    st.subheader(f"Received: {''.join(map(str, received))}")

    # GRAPH
    fig, ax = plt.subplots()
    ax.step(range(len(original)), original, label="Original", where='mid')
    ax.step(range(len(received)), received, label="Received", where='mid')

    ax.set_xlabel("Bit Index")
    ax.set_ylabel("Value (0 or 1)")
    ax.legend()

    st.pyplot(fig)

    st.info("🌐 Noise flips bits → errors in internet communication.")
import streamlit as st

# EXISTING MODULES
import thermal_noise
import shot_noise
import snr_analysis
import precision_limit
import ligo_limit

# NEW REAL-LIFE MODULES
import mobile_signal
import noise_cancellation
import camera_noise
import medical_signal
import self_driving
import gps_noise
import data_transmission
import eeg_signal 

# PAGE CONFIG
st.set_page_config(page_title="Measurement Limits Lab", layout="wide")


# CUSTOM UI (DARK MODERN THEME)
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0e1117, #1c1f2b);
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

/* Titles */
h1, h2, h3 {
    color: #00f5ff;
}

/* Padding */
.block-container {
    padding: 2rem 3rem;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(45deg, #00f5ff, #00ff88);
    color: black;
    border-radius: 10px;
    padding: 0.5rem 1rem;
    border: none;
}

/* Sliders */
.stSlider > div > div {
    color: #00f5ff;
}

/* Info box */
.stAlert {
    border-radius: 10px;
}

/* Divider */
hr {
    border: 1px solid #00f5ff;
}

</style>
""", unsafe_allow_html=True)


# HEADER SECTION
st.markdown("""
# 🔬 Measurement Noise & Precision Lab

### Explore how noise affects real-world systems 🚀
---
""")

# HERO BANNER
st.markdown("""
<div style="
    background: linear-gradient(90deg, #00f5ff, #00ff88);
    padding: 20px;
    border-radius: 15px;
    color: black;
    font-weight: bold;
    text-align: center;
    font-size: 18px;
">
🚀 Interactive simulations of noise in physics, engineering, and real-world technology
</div>
""", unsafe_allow_html=True)


# SIDEBAR
st.sidebar.markdown("## 🔍 Navigation")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Thermal Noise (Johnson–Nyquist)",
        "Shot Noise (Poisson Statistics)",
        "Signal-to-Noise Ratio",
        "Sensor Precision Limit",
        "LIGO-Style Measurement Limit",

        "----- Real Life Applications -----",
        "Mobile Signal Quality",
        "Noise Cancellation (Headphones)",
        "Camera Low-Light Noise",
        "Medical Signal (ECG)",
        "Self-Driving Sensors",
        "GPS Accuracy",
        "Data Transmission Errors",
        "Brain Signal Detection (EEG)",
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("💡 Tip: Explore real-life modules for best understanding!")


# ROUTING LOGIC

# CORE PHYSICS
if menu == "Thermal Noise (Johnson–Nyquist)":
    st.markdown("## ⚡ Thermal Noise (Johnson–Nyquist)")
    st.markdown("---")
    thermal_noise.run()

elif menu == "Shot Noise (Poisson Statistics)":
    st.markdown("## ⚛️ Shot Noise (Poisson Statistics)")
    st.markdown("---")
    shot_noise.run()

elif menu == "Signal-to-Noise Ratio":
    st.markdown("## 📊 Signal-to-Noise Ratio")
    st.markdown("---")
    snr_analysis.run()

elif menu == "Sensor Precision Limit":
    st.markdown("## 🎯 Sensor Precision Limit")
    st.markdown("---")
    precision_limit.run()

elif menu == "LIGO-Style Measurement Limit":
    st.markdown("## 🌌 LIGO-Style Measurement Limit")
    st.markdown("---")
    ligo_limit.run()


# REAL LIFE APPLICATIONS
elif menu == "Mobile Signal Quality":
    st.markdown("## 📡 Mobile Network Signal Quality")
    st.markdown("---")
    mobile_signal.run()

elif menu == "Noise Cancellation (Headphones)":
    st.markdown("## 🎧 Noise Cancellation")
    st.markdown("---")
    noise_cancellation.run()

elif menu == "Camera Low-Light Noise":
    st.markdown("## 📷 Camera Low-Light Noise")
    st.markdown("---")
    camera_noise.run()

elif menu == "Medical Signal (ECG)":
    st.markdown("## 🏥 Medical Signal (ECG)")
    st.markdown("---")
    medical_signal.run()

elif menu == "Self-Driving Sensors":
    st.markdown("## 🚗 Self-Driving Sensors")
    st.markdown("---")
    self_driving.run()

elif menu == "GPS Accuracy":
    st.markdown("## 📍 GPS Accuracy")
    st.markdown("---")
    gps_noise.run()

elif menu == "Data Transmission Errors":
    st.markdown("## 💻 Data Transmission Errors")
    st.markdown("---")
    data_transmission.run()
elif menu == "Brain Signal Detection (EEG)":
    st.markdown("## 🧠 Brain Signal Detection")
    st.markdown("---")
    eeg_signal.run()
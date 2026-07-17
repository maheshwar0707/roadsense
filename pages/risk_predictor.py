import streamlit as st
import sys
import os

# Force local directory path to take absolute precedence for local utils.py
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
if 'utils' in sys.modules:
    del sys.modules['utils']

import utils

# Apply custom styling
utils.apply_custom_css()

# Header strip
st.markdown("""
<div style="background-color: #FF4B4B; padding: 12px; border-radius: 6px; text-align: center; margin-bottom: 20px;">
    <h2 style="color: #0A192F; margin: 0; font-family: 'Outfit', sans-serif; font-weight: 800; letter-spacing: 1px;">ROADSENSE RISK PREDICTOR</h2>
    <p style="color: #e2e8f0; margin: 0; font-size: 0.95rem; font-weight: 600; letter-spacing: 1px;">PREDICTIVE MULTI-PARAMETER ACCIDENT SIMULATION MODEL</p>
</div>
""", unsafe_allow_html=True)

# Initialize simulator state if not present
if "rs_weather" not in st.session_state:
    st.session_state.rs_weather = "Clear"
if "rs_time" not in st.session_state:
    st.session_state.rs_time = "Morning"
if "rs_speed" not in st.session_state:
    st.session_state.rs_speed = "Medium"
if "rs_vehicle" not in st.session_state:
    st.session_state.rs_vehicle = "Car"
if "rs_area" not in st.session_state:
    st.session_state.rs_area = "Highway"
if "rs_age" not in st.session_state:
    st.session_state.rs_age = "26-40"
if "rs_gender" not in st.session_state:
    st.session_state.rs_gender = "Male"
if "rs_risk_score" not in st.session_state:
    st.session_state.rs_risk_score = 0.0
if "rs_simulated" not in st.session_state:
    st.session_state.rs_simulated = False

# Layout - st.columns(2) for balanced input panel
col1, col2 = st.columns(2)

with col1:
    with st.container():
        st.markdown("<h5 style='color:#FF4B4B; margin-top:0px;'>◈ ENVIRONMENT AND SPEED PARAMETERS</h5>", unsafe_allow_html=True)
        weather_sel = st.selectbox(
            "Weather Profile",
            options=["Clear", "Rainy", "Foggy", "Snowy"],
            index=["Clear", "Rainy", "Foggy", "Snowy"].index(st.session_state.rs_weather),
            key="rs_weather"
        )
        time_sel = st.selectbox(
            "Travel Time Window",
            options=["Morning", "Afternoon", "Evening", "Night"],
            index=["Morning", "Afternoon", "Evening", "Night"].index(st.session_state.rs_time),
            key="rs_time"
        )
        speed_sel = st.selectbox(
            "Speed Level Classification",
            options=["Low", "Medium", "High"],
            index=["Low", "Medium", "High"].index(st.session_state.rs_speed),
            key="rs_speed"
        )
        vehicle_sel = st.selectbox(
            "Vehicle Classification",
            options=["Car", "Bike", "Truck", "Bus"],
            index=["Car", "Bike", "Truck", "Bus"].index(st.session_state.rs_vehicle),
            key="rs_vehicle"
        )

with col2:
    with st.container():
        st.markdown("<h5 style='color:#FF4B4B; margin-top:0px;'>◈ ROADWAY AND DRIVER PARAMETERS</h5>", unsafe_allow_html=True)
        area_sel = st.selectbox(
            "Road Area Category",
            options=["Urban", "Rural", "Highway"],
            index=["Urban", "Rural", "Highway"].index(st.session_state.rs_area),
            key="rs_area"
        )
        age_sel = st.selectbox(
            "Driver Age Bracket",
            options=["18-25", "26-40", "41-60", "60+"],
            index=["18-25", "26-40", "41-60", "60+"].index(st.session_state.rs_age),
            key="rs_age"
        )
        gender_sel = st.selectbox(
            "Driver Gender Profile",
            options=["Male", "Female", "Other"],
            index=["Male", "Female", "Other"].index(st.session_state.rs_gender),
            key="rs_gender"
        )

st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
run_sim = st.button("Run Simulation", use_container_width=True)

if run_sim:
    inputs = {
        'Speed': speed_sel,
        'Weather': weather_sel,
        'Time': time_sel,
        'Vehicle': vehicle_sel,
        'Area': area_sel,
        'Age': age_sel,
        'Gender': gender_sel
    }
    st.session_state.rs_risk_score = utils.calculate_predictive_risk(inputs)
    st.session_state.rs_simulated = True

if st.session_state.rs_simulated:
    st.markdown("---")
    res_col1, res_col2 = st.columns(2)
    with res_col1:
        with st.container():
            st.metric(
                label="Predictive Risk Score",
                value=f"{st.session_state.rs_risk_score:.1f}%",
                delta="Elevated Accident Danger" if st.session_state.rs_risk_score > 50 else "Safe Parameters Range",
                delta_color="inverse" if st.session_state.rs_risk_score > 50 else "normal"
            )
    with res_col2:
        with st.container():
            if st.session_state.rs_risk_score < 35:
                st.success("Safe sectors traffic environment simulated.")
            elif st.session_state.rs_risk_score <= 70:
                st.warning("Moderate roadway danger levels predicted.")
            else:
                st.error("Severe accident warning threshold exceeded.")

import streamlit as st
import plotly.graph_objects as go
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
    <p style="color: #e2e8f0; margin: 0; font-size: 0.95rem; font-weight: 600; letter-spacing: 1px;">LOCATION-AWARE MULTI-PARAMETER ACCIDENT SIMULATION MODEL</p>
</div>
""", unsafe_allow_html=True)

# 1. Hierarchical Filters
active_state = st.selectbox(
    "Active State",
    options=[
        "Andaman and Nicobar Islands", "Andhra Pradesh", "Arunachal Pradesh", 
        "Assam", "Bihar", "Chandigarh", "Chhattisgarh", 
        "Dadra and Nagar Haveli and Daman and Diu", "Delhi", "Goa", "Gujarat", 
        "Haryana", "Himachal Pradesh", "Jammu and Kashmir", "Jharkhand", 
        "Karnataka", "Kerala", "Ladakh", "Lakshadweep", "Madhya Pradesh", 
        "Maharashtra", "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Odisha", 
        "Puducherry", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu", 
        "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal"
    ]
)

# Dynamically populate district list based on active state selection
if active_state == "Tamil Nadu":
    try:
        df_dist = utils.load_district_data()
        district_list = sorted(df_dist['District'].unique().tolist())
    except Exception:
        district_list = ["CHENNAI CITY"]
elif active_state == "Chennai":
    district_list = ["CHENNAI CITY"]
else:
    district_list = ["No Data Available"]

selected_district = st.selectbox(
    "Target District",
    options=district_list,
    index=0
)

# 2. Silent Multiplier Calculation (Keep logic, remove display context)
rdi_multiplier, rank = utils.calculate_district_risk_index(selected_district)

st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)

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
if "rs_risk_factors" not in st.session_state:
    st.session_state.rs_risk_factors = []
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
    # Weighted by the silent Regional Danger Index (RDI) multiplier in the background
    st.session_state.rs_risk_score, st.session_state.rs_risk_factors = utils.calculate_risk_factors(inputs, rdi_multiplier)
    st.session_state.rs_simulated = True

if st.session_state.rs_simulated:
    st.markdown("---")
    res_col1, res_col2 = st.columns(2)
    with res_col1:
        with st.container():
            # Dynamic needle bar color based on minimal risk levels
            if st.session_state.rs_risk_score < 20:
                bar_color = '#50C878' # Emerald Green
            elif st.session_state.rs_risk_score <= 30:
                bar_color = '#FB7185' # Muted Orange
            else:
                bar_color = '#E11D48' # Crimson Red

            # Premium Speedometer Gauge Chart (Max 100)
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=st.session_state.rs_risk_score,
                domain={'x': [0, 1], 'y': [0, 1]},
                number={'suffix': "%", 'font': {'size': 36, 'color': '#f1f5f9', 'family': 'Outfit, sans-serif'}},
                gauge={
                    'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#64748B"},
                    'bar': {'color': bar_color},
                    'bgcolor': "rgba(0,0,0,0)",
                    'borderwidth': 2,
                    'bordercolor': "#64748B",
                    'steps': [
                        {'range': [0, 20], 'color': 'rgba(80, 200, 120, 0.12)'},
                        {'range': [20, 30], 'color': 'rgba(251, 113, 133, 0.12)'},
                        {'range': [30, 100], 'color': 'rgba(225, 29, 72, 0.20)'}
                    ]
                }
            ))
            fig_gauge.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=20, r=20, t=10, b=10),
                height=220
            )
            st.plotly_chart(fig_gauge, use_container_width=True, config={'displayModeBar': False})
            
    with res_col2:
        with st.container():
            st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)
            if st.session_state.rs_risk_score < 20:
                st.success("Safe sectors traffic environment simulated.")
                risk_level = "LOW RISK"
            elif st.session_state.rs_risk_score <= 30:
                st.warning("Moderate roadway danger levels predicted.")
                risk_level = "MODERATE RISK"
            else:
                st.error("Severe accident warning threshold exceeded.")
                risk_level = "HIGH RISK"


            # Render Explainable AI (XAI) section matching mock format
            top_factors = st.session_state.rs_risk_factors
            factors_html = "".join([
                f"<div style='color: #e2e8f0; font-size: 0.82rem; margin-bottom: 4px;'>✓ {f['name']} (+{f['impact']:.1f}%)</div>"
                for f in top_factors[:4]
            ])

            st.markdown(f"""<div style="background-color: #0b1528; border: 1px solid #FF4B4B; padding: 15px; border-radius: 6px; margin-top: 15px; box-shadow: 0 0 10px rgba(255, 75, 75, 0.15);">
<h5 style="color: #FB7185; margin: 0 0 8px 0; font-size: 0.95rem; font-weight: 700; font-family: 'Outfit', sans-serif;">🧠 EXPLAINABLE AI (XAI) DIAGNOSTICS</h5>
<div style="color: #e2e8f0; font-size: 0.85rem; margin-bottom: 8px;">
<strong>Prediction:</strong> <span style="color: {bar_color}; font-weight: 800;">{risk_level} ({st.session_state.rs_risk_score:.1f}%)</span>
</div>
<div style="margin-bottom: 8px;">
<span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 4px; letter-spacing: 0.5px;">REASON FACTOR BREAKDOWN:</span>
{factors_html}
</div>
<div style="color: #64748B; font-size: 0.75rem; font-weight: 600;">
<strong>Confidence:</strong> 95%
</div>
</div>""", unsafe_allow_html=True)

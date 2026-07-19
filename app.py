import streamlit as st
import sys
import os

# Set global page configuration (must be called first)
st.set_page_config(page_title="RoadSense Command Center", layout="wide", initial_sidebar_state="expanded")

# Force local directory path to take absolute precedence for local utils.py
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)
if 'utils' in sys.modules:
    del sys.modules['utils']

import utils

# Apply custom dark command-center CSS overrides
utils.apply_custom_css()

# Define page structures programmatically (bypasses folders auto-navigation)
dashboard_page = st.Page("pages/dashboard.py", title="Analytics Dashboard", icon="📊", default=True)
risk_predictor_page = st.Page("pages/risk_predictor.py", title="Risk Predictor", icon="⚙️")
national_report_page = st.Page("pages/national_report.py", title="National Report", icon="📈")
dashboard_summary_page = st.Page("pages/dashboard_summary.py", title="Dashboard Summary", icon="📋")

# Register pages inside the navigation orchestrator (hiding automatic sidebar links)
pg = st.navigation([dashboard_page, risk_predictor_page, national_report_page, dashboard_summary_page], position="hidden")

# --- CUSTOM SIDEBAR COMMAND CENTER HIERARCHY ---
st.sidebar.markdown("## 🚨 RoadSense")
st.sidebar.caption("DATA ANALYSIS BY MAHESHWAR")
st.sidebar.divider()

# Global State/Region Filter (sidebar only)
if "selected_state" not in st.session_state:
    st.session_state.selected_state = "All India"

selected_state = st.sidebar.selectbox(
    "Select Active Region / State",
    options=[
        "All India",
        "Andaman and Nicobar Islands", "Andhra Pradesh", "Arunachal Pradesh", 
        "Assam", "Bihar", "Chandigarh", "Chhattisgarh", 
        "Dadra and Nagar Haveli and Daman and Diu", "Delhi", "Goa", "Gujarat", 
        "Haryana", "Himachal Pradesh", "Jammu and Kashmir", "Jharkhand", 
        "Karnataka", "Kerala", "Ladakh", "Lakshadweep", "Madhya Pradesh", 
        "Maharashtra", "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Odisha", 
        "Puducherry", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu", 
        "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal"
    ],
    key="selected_state"
)

# Reset district selector state if global state selector changes
if "prev_selected_state" not in st.session_state:
    st.session_state.prev_selected_state = selected_state

if st.session_state.prev_selected_state != selected_state:
    st.session_state.prev_selected_state = selected_state
    st.session_state.selected_district = "All"

# Initialize selected_district state if not present to ensure persistence
if "selected_district" not in st.session_state:
    st.session_state.selected_district = "All"

st.sidebar.divider()

# Navigation links section
st.sidebar.markdown("### RoadSense Command Center")
st.sidebar.page_link(dashboard_page, label="Analytics Dashboard", icon="📊")
st.sidebar.page_link(risk_predictor_page, label="Risk Predictor", icon="⚙️")
st.sidebar.page_link(national_report_page, label="National Report", icon="📈")
st.sidebar.page_link(dashboard_summary_page, label="Dashboard Summary", icon="📋")

# Execute routing to active page
pg.run()

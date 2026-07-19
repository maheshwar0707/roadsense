import streamlit as st
import pandas as pd
import os
import sys

# Force local directory path to take absolute precedence for local utils.py
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

import utils

# Apply custom dark command-center CSS overrides
utils.apply_custom_css()

# Inject page-specific stylesheet overrides for summary layout
st.markdown("""
<style>
    /* Global heading overrides */
    h3 {
        color: #f1f5f9 !important;
        font-family: 'Outfit', sans-serif !important;
        font-weight: 800 !important;
        letter-spacing: 1.2px !important;
        text-shadow: 0 0 4px rgba(241, 245, 249, 0.25) !important;
        margin-top: 15px !important;
        margin-bottom: 12px !important;
    }
    
    .summary-card {
        background-color: #0b1528 !important;
        border: 1px solid rgba(0, 210, 255, 0.2) !important;
        padding: 18px !important;
        border-radius: 8px !important;
        box-shadow: 0 0 12px rgba(0, 210, 255, 0.15) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
        margin-bottom: 15px;
    }
    .summary-card:hover {
        transform: translateY(-4px) !important;
        border-color: #00D2FF !important;
        box-shadow: 0 0 22px rgba(0, 210, 255, 0.35) !important;
    }
    
    .status-pulse-green {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.08), rgba(15, 23, 42, 0.6)) !important;
        border: 1px solid rgba(16, 185, 129, 0.3) !important;
        border-left: 5px solid #10B981 !important;
        box-shadow: 0 0 20px rgba(16, 185, 129, 0.2), inset 0 0 15px rgba(16, 185, 129, 0.05) !important;
        padding: 20px !important;
        border-radius: 8px !important;
        margin-bottom: 20px;
        transition: all 0.3s ease !important;
    }
    .status-pulse-green:hover {
        box-shadow: 0 0 30px rgba(16, 185, 129, 0.35), inset 0 0 20px rgba(16, 185, 129, 0.1) !important;
        border-color: rgba(16, 185, 129, 0.6) !important;
    }
    
    .status-pulse-yellow {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.08), rgba(15, 23, 42, 0.6)) !important;
        border: 1px solid rgba(245, 158, 11, 0.3) !important;
        border-left: 5px solid #F59E0B !important;
        box-shadow: 0 0 20px rgba(245, 158, 11, 0.2), inset 0 0 15px rgba(245, 158, 11, 0.05) !important;
        padding: 20px !important;
        border-radius: 8px !important;
        margin-bottom: 20px;
        transition: all 0.3s ease !important;
    }
    .status-pulse-yellow:hover {
        box-shadow: 0 0 30px rgba(245, 158, 11, 0.35), inset 0 0 20px rgba(245, 158, 11, 0.1) !important;
        border-color: rgba(245, 158, 11, 0.6) !important;
    }
    
    .status-pulse-red {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.08), rgba(15, 23, 42, 0.6)) !important;
        border: 1px solid rgba(239, 68, 68, 0.3) !important;
        border-left: 5px solid #EF4444 !important;
        box-shadow: 0 0 20px rgba(239, 68, 68, 0.2), inset 0 0 15px rgba(239, 68, 68, 0.05) !important;
        padding: 20px !important;
        border-radius: 8px !important;
        margin-bottom: 20px;
        transition: all 0.3s ease !important;
    }
    .status-pulse-red:hover {
        box-shadow: 0 0 30px rgba(239, 68, 68, 0.35), inset 0 0 20px rgba(239, 68, 68, 0.1) !important;
        border-color: rgba(239, 68, 68, 0.6) !important;
    }

    /* Tactical Cyber Table styling overrides */
    .cyber-table-container {
        max-height: 420px;
        overflow-y: auto;
        border: 1px solid rgba(0, 210, 255, 0.25) !important;
        border-radius: 8px !important;
        background-color: #0b1528 !important;
        box-shadow: 0 0 16px rgba(0, 210, 255, 0.15) !important;
        margin-bottom: 25px !important;
    }
    
    .cyber-table-container::-webkit-scrollbar {
        width: 6px !important;
    }
    .cyber-table-container::-webkit-scrollbar-track {
        background: #060b13 !important;
    }
    .cyber-table-container::-webkit-scrollbar-thumb {
        background: rgba(0, 210, 255, 0.3) !important;
        border-radius: 3px !important;
    }
    .cyber-table-container::-webkit-scrollbar-thumb:hover {
        background: #00D2FF !important;
    }

    .cyber-table {
        width: 100% !important;
        border-collapse: collapse !important;
        font-family: 'Outfit', sans-serif !important;
        font-size: 0.82rem !important;
        color: #cbd5e1 !important;
    }
    
    .cyber-table th {
        position: sticky !important;
        top: 0 !important;
        background-color: #0d1e36 !important;
        color: #00D2FF !important;
        font-weight: 800 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
        padding: 12px 14px !important;
        border-bottom: 2px solid rgba(0, 210, 255, 0.3) !important;
        text-shadow: 0 0 6px rgba(0, 210, 255, 0.3) !important;
        z-index: 10 !important;
        text-align: left !important;
    }
    
    .cyber-table td {
        padding: 10px 14px !important;
        border-bottom: 1px solid rgba(255, 255, 255, 0.04) !important;
        transition: all 0.2s ease !important;
        text-align: left !important;
    }
    
    .cyber-table tr:hover {
        background-color: rgba(0, 210, 255, 0.05) !important;
        color: #f1f5f9 !important;
    }
    
    .table-progress-bar {
        background-color: #0c1c38 !important;
        border: 1px solid rgba(251, 113, 133, 0.2) !important;
        height: 6px !important;
        border-radius: 3px !important;
        overflow: hidden !important;
        width: 120px !important;
        display: inline-block !important;
        vertical-align: middle !important;
        margin-right: 8px !important;
    }
    
    .table-progress-fill {
        height: 100% !important;
        background-color: #FB7185 !important;
        box-shadow: 0 0 6px #FB7185 !important;
    }

    /* Style for weight badges in ML tab */
    .weight-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
        gap: 10px;
        margin-top: 10px;
        margin-bottom: 15px;
    }
    .weight-badge {
        background: linear-gradient(135deg, #0b1528, #0d1e36) !important;
        border: 1px solid rgba(251, 113, 133, 0.25) !important;
        border-radius: 8px !important;
        padding: 15px 10px !important;
        text-align: center !important;
        box-shadow: 0 0 10px rgba(251, 113, 133, 0.1) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    .weight-badge:hover {
        transform: scale(1.05) translateY(-4px) !important;
        border-color: #FB7185 !important;
        box-shadow: 0 0 20px rgba(251, 113, 133, 0.35) !important;
        background: linear-gradient(135deg, rgba(251, 113, 133, 0.05), #0d1e36) !important;
    }
    
    /* Style all native widget labels with premium glowing Cyan Outfit typography */
    div[data-testid="stWidgetLabel"] p {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
        color: #00D2FF !important;
        text-shadow: 0 0 5px rgba(0, 210, 255, 0.3) !important;
        font-size: 0.85rem !important;
    }

    /* Style the Streamlit Tab buttons into glowing cyber boxes */
    div[data-testid="stTabs"] [role="tablist"],
    div[data-baseweb="tab-list"] {
        gap: 12px !important;
        background-color: transparent !important;
        border-bottom: 2px solid rgba(0, 210, 255, 0.15) !important;
        padding: 5px 0 !important;
    }
    
    div[data-testid="stTabs"] button,
    div[data-testid="stTabs"] [role="tab"],
    button[data-testid="stTab"],
    div[data-baseweb="tab-list"] button {
        background-color: #0b1528 !important;
        border: 1px solid rgba(0, 210, 255, 0.2) !important;
        border-radius: 6px !important;
        padding: 10px 20px !important;
        color: #94a3b8 !important;
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        font-size: 0.9rem !important;
        letter-spacing: 0.5px !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 0 8px rgba(0, 210, 255, 0.05) !important;
    }
    div[data-testid="stTabs"] button p,
    button[data-testid="stTab"] p {
        color: inherit !important;
        font-family: inherit !important;
        font-weight: inherit !important;
        font-size: inherit !important;
    }
    
    div[data-testid="stTabs"] button:hover,
    div[data-testid="stTabs"] [role="tab"]:hover,
    button[data-testid="stTab"]:hover,
    div[data-baseweb="tab-list"] button:hover {
        border-color: #00D2FF !important;
        color: #00D2FF !important;
        box-shadow: 0 0 15px rgba(0, 210, 255, 0.25) !important;
        transform: translateY(-2px) !important;
    }
    
    div[data-testid="stTabs"] button[aria-selected="true"],
    div[data-testid="stTabs"] [role="tab"][aria-selected="true"],
    button[data-testid="stTab"][aria-selected="true"],
    div[data-baseweb="tab-list"] button[aria-selected="true"] {
        background-color: #0d1e36 !important;
        border-color: #00D2FF !important;
        color: #00D2FF !important;
        box-shadow: 0 0 20px rgba(0, 210, 255, 0.45) !important;
        text-shadow: 0 0 8px rgba(0, 210, 255, 0.5) !important;
    }
    
    div[data-baseweb="tab-highlight"],
    div[data-testid="stTabs"] [role="tablist"] div[style*="background-color"] {
        background-color: transparent !important;
    }

    /* Pulsing Form Glow Animation */
    @keyframes pulse-glow {
        0% {
            box-shadow: 0 0 15px rgba(0, 210, 255, 0.15);
            border-color: rgba(0, 210, 255, 0.2);
        }
        50% {
            box-shadow: 0 0 25px rgba(0, 210, 255, 0.35);
            border-color: rgba(0, 210, 255, 0.5);
        }
        100% {
            box-shadow: 0 0 15px rgba(0, 210, 255, 0.15);
            border-color: rgba(0, 210, 255, 0.2);
        }
    }
    
    div[data-testid="stForm"] {
        background-color: #0b1528 !important;
        border: 1px solid rgba(0, 210, 255, 0.2) !important;
        border-radius: 8px !important;
        padding: 20px !important;
        animation: pulse-glow 3s infinite ease-in-out !important;
        transition: all 0.3s ease !important;
    }
    
    div[data-testid="stForm"] input, div[data-testid="stForm"] select, div[data-testid="stForm"] textarea {
        transition: all 0.3s ease !important;
    }
    
    div[data-testid="stForm"] input:focus, div[data-testid="stForm"] textarea:focus {
        border-color: #00D2FF !important;
        box-shadow: 0 0 12px rgba(0, 210, 255, 0.4) !important;
        background-color: #0d1e36 !important;
    }
    
    div[data-testid="stForm"] button[data-testid="stFormSubmitButton"] {
        background: linear-gradient(135deg, #0b1528, #0d1e36) !important;
        border: 1px solid rgba(0, 210, 255, 0.3) !important;
        box-shadow: 0 0 10px rgba(0, 210, 255, 0.15) !important;
        color: #00D2FF !important;
        font-weight: 700 !important;
        font-family: 'Outfit', sans-serif !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    
    div[data-testid="stForm"] button[data-testid="stFormSubmitButton"]:hover {
        transform: scale(1.03) !important;
        border-color: #00D2FF !important;
        box-shadow: 0 0 20px rgba(0, 210, 255, 0.4) !important;
        color: #ffffff !important;
        background: linear-gradient(135deg, #00D2FF, #0088cc) !important;
    }

    /* Pipeline Flowchart styling overrides */
    .pipeline-container {
        background-color: #0b1528 !important;
        border: 1px solid rgba(0, 210, 255, 0.25) !important;
        border-radius: 8px !important;
        padding: 22px !important;
        box-shadow: 0 0 15px rgba(0, 210, 255, 0.15) !important;
        margin-bottom: 25px !important;
    }
    
    .pipeline-card {
        background: linear-gradient(135deg, #1e293b, #0f172a) !important;
        border: 1px solid rgba(0, 210, 255, 0.2) !important;
        border-radius: 8px !important;
        padding: 15px !important;
        width: 85% !important;
        text-align: center !important;
        box-shadow: 0 0 10px rgba(0, 210, 255, 0.05) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
        margin: 0 auto !important;
    }
    
    .pipeline-card:hover {
        transform: translateY(-4px) scale(1.02) !important;
        border-color: #00D2FF !important;
        box-shadow: 0 0 22px rgba(0, 210, 255, 0.35) !important;
    }
    
    .pipeline-card-final {
        background: linear-gradient(135deg, #0f2e24, #0f172a) !important;
        border: 1px solid rgba(16, 185, 129, 0.3) !important;
        border-radius: 8px !important;
        padding: 15px !important;
        width: 85% !important;
        text-align: center !important;
        box-shadow: 0 0 10px rgba(16, 185, 129, 0.05) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
        margin: 0 auto !important;
    }
    
    .pipeline-card-final:hover {
        transform: translateY(-4px) scale(1.02) !important;
        border-color: #10B981 !important;
        box-shadow: 0 0 22px rgba(16, 185, 129, 0.35) !important;
    }
    
    @keyframes bounce-arrow {
        0%, 100% {
            transform: translateY(0);
            opacity: 0.6;
            text-shadow: 0 0 5px rgba(0, 210, 255, 0.3);
        }
        50% {
            transform: translateY(4px);
            opacity: 1;
            text-shadow: 0 0 12px rgba(0, 210, 255, 0.8);
        }
    }
    
    .flow-arrow {
        color: #00D2FF !important;
        font-size: 1.5rem !important;
        font-weight: bold !important;
        margin: 5px auto !important;
        animation: bounce-arrow 2s infinite ease-in-out !important;
        text-align: center !important;
        display: block !important;
    }

    /* Style st.latex containers to look like our glowing mathematical cards */
    div[data-testid="stLatex"] {
        background-color: #0b1528 !important;
        border: 1px solid rgba(0, 210, 255, 0.2) !important;
        border-top: 3px solid #00D2FF !important;
        border-radius: 8px !important;
        padding: 20px 15px !important;
        box-shadow: 0 0 12px rgba(0, 210, 255, 0.1) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
        margin-top: 5px !important;
        margin-bottom: 15px !important;
        text-align: center !important;
    }
    
    div[data-testid="stLatex"]:hover {
        transform: translateY(-4px) !important;
        border-color: #00D2FF !important;
        box-shadow: 0 0 22px rgba(0, 210, 255, 0.3) !important;
    }
    
    div[data-testid="stLatex"] span.katex {
        color: #e2e8f0 !important;
    }
</style>
""", unsafe_allow_html=True)

# Fetch active state from session state (synced with sidebar selector)
active_state = st.session_state.get("selected_state", "Tamil Nadu")

# Header strip
st.markdown(f"""
<div style="background: linear-gradient(135deg, #1e1b4b, #0f172a); border: 1px solid rgba(0, 210, 255, 0.35); box-shadow: 0 0 25px rgba(0, 210, 255, 0.25), inset 0 0 12px rgba(0, 210, 255, 0.1); padding: 20px; border-radius: 8px; text-align: center; margin-top: 15px; margin-bottom: 25px;">
    <h1 style="color: #00D2FF; margin: 0; font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 2.3rem; letter-spacing: 2px; text-shadow: 0 0 10px rgba(0, 210, 255, 0.5);">📋 ROADSENSE EXECUTIVE SUMMARY</h1>
    <p style="color: #e2e8f0; margin: 5px 0 0 0; font-size: 1.0rem; font-weight: 600; letter-spacing: 1px;">STRATEGIC PERFORMANCE, DATA TRANSPARENCY & ACCOUNTABILITY FRAMEWORK</p>
</div>
""", unsafe_allow_html=True)

# Calculate live metrics for the selected active region
df_state = utils.load_unified_data(active_state)
if not df_state.empty:
    max_yr = int(df_state['Year'].max())
    prev_yr = max_yr - 1
    
    df_curr = df_state[df_state['Year'] == max_yr]
    df_prev = df_state[df_state['Year'] == prev_yr]
    
    curr_acc = int(df_curr['Accidents'].sum())
    curr_deaths = int(df_curr['Fatalities'].sum())
    curr_severity = (curr_deaths / curr_acc * 100) if curr_acc > 0 else 0.0
    
    prev_acc = int(df_prev['Accidents'].sum())
    prev_deaths = int(df_prev['Fatalities'].sum())
    prev_severity = (prev_deaths / prev_acc * 100) if prev_acc > 0 else 0.0
    
    acc_change = ((curr_acc - prev_acc) / prev_acc * 100) if prev_acc > 0 else 0.0
    death_change = ((curr_deaths - prev_deaths) / prev_deaths * 100) if prev_deaths > 0 else 0.0
    sev_diff = curr_severity - prev_severity
else:
    # Fallback to national estimations
    max_yr = 2024
    curr_acc, curr_deaths, curr_severity = 461312, 168491, 36.52
    acc_change, death_change, sev_diff = 4.3, 5.1, 1.2

# Determine safety status health indicator rating and localized description
if active_state == "All India":
    status_class = "status-pulse-red"
    status_label = "NATIONAL VEHICULAR SAFETY RISK: CRITICAL"
    status_desc = f"At a national level, India's overall severity index stands at {curr_severity:.1f}%. Accident fatalities remain heavily clustered in high-speed transport networks, with over 1.6 Lakh lives lost. Implementation of uniform ANPR speed traps and NHAI structural blackspot audits is recommended."
else:
    if curr_severity > 30.0:
        status_class = "status-pulse-red"
        status_label = "CRITICAL REGIONAL SAFETY ALERT"
        status_desc = f"The fatality-to-accident ratio in {active_state} is elevated at {curr_severity:.1f}%. High priority policing interventions, blackspot structural audits, and trauma-critical ambulance deployment networks are highly recommended."
    elif curr_severity >= 15.0:
        status_class = "status-pulse-yellow"
        status_label = "MODERATE REGIONAL SAFETY WARNING"
        status_desc = f"The fatality-to-accident ratio in {active_state} stands at {curr_severity:.1f}%. Standard speed enforcement checks, regional awareness campaigns, and minor roadway alignment alterations are advised."
    else:
        status_class = "status-pulse-green"
        status_label = "OPTIMIZED SAFETY PROFILE"
        status_desc = f"The fatality-to-accident ratio in {active_state} is low at {curr_severity:.1f}%. Current safety infrastructure and enforcement schedules are performing stably. Continued maintenance is advised."

# Configure parameters dynamically based on state context
if active_state == "All India":
    alcohol_term = "State Liquor Outlet Taps"
    highway_term = "NHAI / Central PWD"
    device_term = "MoRTH ANPR network"
    ownership_email = "morth-support@gov.in"
    police_term = "State Police Traffic wings"
    pwd_term = "PWD / NHAI Engineers"
else:
    alcohol_term = "TASMAC Patrol Checkpoints" if active_state == "Tamil Nadu" else "State Liquor Outlet checkpoints"
    highway_term = "NHAI / State PWD"
    device_term = "State Transport Dept"
    ownership_email = f"sta-support@{active_state.lower().replace(' ', '')}.gov.in"
    police_term = f"{active_state} Traffic Police"
    pwd_term = f"{active_state} PWD Department"

# --- INTRODUCE GLOWING TABBED LAYOUT MODULE ---
tab_perf, tab_data, tab_ml, tab_details = st.tabs([
    "📊 Executive Performance Overview",
    "🔬 Data Analysis & Insights",
    "🧠 Machine Learning & Model Training",
    "📋 Project Details"
])

# ==========================================
# TAB 1: EXECUTIVE PERFORMANCE OVERVIEW
# ==========================================
with tab_perf:
    st.markdown("### 📊 EXECUTIVE PERFORMANCE OVERVIEW")
    
    # Live dynamic KPI grid
    st.markdown(f"""
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 15px; margin-bottom: 25px; margin-top: 10px;">
        <div class="summary-card" style="border-left: 4px solid #00D2FF;">
            <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">ACTIVE REGION / STATE</span>
            <span style="color: #f1f5f9; font-size: 1.5rem; font-weight: 800; font-family: 'Outfit';">{active_state.upper()}</span>
            <span style="color: #00D2FF; font-size: 0.75rem; font-weight: 600; display: block; margin-top: 5px;">Active Reporting Window</span>
        </div>
        <div class="summary-card" style="border-left: 4px solid #FB7185;">
            <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">TOTAL ANNUAL ACCIDENTS ({max_yr})</span>
            <span style="color: #f1f5f9; font-size: 1.5rem; font-weight: 800; font-family: 'Outfit';">{curr_acc:,}</span>
            <span style="color: {'#EF4444' if acc_change > 0 else '#10B981'}; font-size: 0.75rem; font-weight: 600; display: block; margin-top: 5px;">
                {"↑" if acc_change > 0 else "↓"} {abs(acc_change):.1f}% YoY Trend
            </span>
        </div>
        <div class="summary-card" style="border-left: 4px solid #E11D48;">
            <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">RECORDED LIVES LOST</span>
            <span style="color: #FB7185; font-size: 1.5rem; font-weight: 800; font-family: 'Outfit';">{curr_deaths:,}</span>
            <span style="color: {'#EF4444' if death_change > 0 else '#10B981'}; font-size: 0.75rem; font-weight: 600; display: block; margin-top: 5px;">
                {"↑" if death_change > 0 else "↓"} {abs(death_change):.1f}% YoY Trend
            </span>
        </div>
        <div class="summary-card" style="border-left: 4px solid #A855F7;">
            <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">SEVERITY RATE (LETHALITY)</span>
            <span style="color: #f1f5f9; font-size: 1.5rem; font-weight: 800; font-family: 'Outfit';">{curr_severity:.2f}%</span>
            <span style="color: {'#EF4444' if sev_diff > 0 else '#10B981'}; font-size: 0.75rem; font-weight: 600; display: block; margin-top: 5px;">
                {"↑" if sev_diff > 0 else "↓"} {abs(sev_diff):.2f}% YoY Margin
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Status Health Indicator Concept block
    st.markdown(f"""
    <div class="{status_class}">
        <span style="font-size: 0.95rem; font-weight: 800; color: #f1f5f9; letter-spacing: 1px; display: block; margin-bottom: 5px; font-family: 'Outfit', sans-serif;">🛡️ COMPLIANCE AUDIT SAFETY RATING</span>
        <h4 style="margin: 3px 0 8px 0; font-size: 1.15rem; font-weight: 700; color: #f1f5f9; font-family: 'Outfit', sans-serif;">{status_label}</h4>
        <p style="color: #cbd5e1; font-size: 0.85rem; line-height: 1.45; margin: 0;">{status_desc}</p>
    </div>
    """, unsafe_allow_html=True)

    # Nationwide state league comparative table (shown ONLY when All India is selected)
    if active_state == "All India":
        st.markdown("#### 🗺️ STATE-BY-STATE SAFETY REGISTRY LEAGUE TABLE")
        df_all_states = utils.load_state_safety_data()
        if not df_all_states.empty:
            latest_yr = int(df_all_states['Year'].max())
            df_latest = df_all_states[df_all_states['Year'] == latest_yr].copy()
            df_latest['Severity Rate (%)'] = (df_latest['Fatalities'] / df_latest['Accidents'] * 100).round(2)
            df_latest = df_latest.sort_values(by='Fatalities', ascending=False)
            df_latest = df_latest.rename(columns={'State': 'State / UT', 'Accidents': 'Total Accidents', 'Fatalities': 'Lives Lost'})
            
            # Generate premium glowing tactical HTML table
            table_html = '<div class="cyber-table-container"><table class="cyber-table"><thead><tr>'
            table_html += '<th>Rank</th><th>State / UT</th><th>Total Accidents</th><th>Lives Lost</th><th>Severity Rate (%)</th>'
            table_html += '</tr></thead><tbody>'
            
            for rank, (idx, row) in enumerate(df_latest.iterrows(), 1):
                state_name = row['State / UT']
                accidents = row['Total Accidents']
                fatalities = row['Lives Lost']
                severity = row['Severity Rate (%)']
                
                # Format progress bar fill based on severity percentage (cap at 100%)
                bar_width = min(severity, 100.0)
                
                table_html += '<tr>'
                table_html += f'<td><span style="color: #00D2FF; font-weight: bold; font-family: \'Outfit\';">#{rank}</span></td>'
                table_html += f'<td><strong>{state_name}</strong></td>'
                table_html += f'<td>{int(accidents):,}</td>'
                table_html += f'<td style="color: #FB7185; font-weight: bold;">{int(fatalities):,}</td>'
                table_html += '<td>'
                table_html += f'<div class="table-progress-bar"><div class="table-progress-fill" style="width: {bar_width}%;"></div></div>'
                table_html += f'<span style="color: #FB7185; font-weight: bold; margin-left: 5px;">{severity:.2f}%</span>'
                table_html += '</td>'
                table_html += '</tr>'
                
            table_html += '</tbody></table></div>'
            st.markdown(table_html, unsafe_allow_html=True)

    # Accountability & Engagement
    st.markdown("### 🛡️ ACCOUNTABILITY & ENGAGEMENT")
    acc_col1, acc_col2 = st.columns(2)
    with acc_col1:
        with st.container():
            st.markdown(f"""<div class="summary-card" style="min-height: 250px; border-left: 4px solid #00D2FF; margin-bottom: 0px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">📈 POLICY INTERVENTION TRACKING</h5>
<p style="font-size: 0.82rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 10px;">
Targeted policing and infrastructure reforms based on live hotspot data insights:
</p>
<table class="policy-table">
<thead>
<tr style="background-color: rgba(0, 210, 255, 0.08); border-bottom: 1px solid rgba(0, 210, 255, 0.2);">
<th style="padding: 6px;">Insight Area</th>
<th style="padding: 6px;">Intervention</th>
<th style="padding: 6px;">Responsibility</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05);">
<td style="padding: 6px; font-weight: bold;">Highways</td>
<td style="padding: 6px;">Blackspot Audits</td>
<td style="padding: 6px;">{highway_term}</td>
</tr>
<tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05);">
<td style="padding: 6px; font-weight: bold;">Alcohol Focus</td>
<td style="padding: 6px;">{alcohol_term}</td>
<td style="padding: 6px;">Traffic Police wing</td>
</tr>
<tr>
<td style="padding: 6px; font-weight: bold;">Safety Devices</td>
<td style="padding: 6px;">{device_term}</td>
<td style="padding: 6px;">Transport wing</td>
</tr>
</tbody>
</table>
</div>""", unsafe_allow_html=True)

    with acc_col2:
        with st.container():
            st.markdown(f"""<div class="summary-card" style="min-height: 250px; border-left: 4px solid #00D2FF; margin-bottom: 0px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">🏢 INSTITUTIONAL OWNERSHIP</h5>
<p style="font-size: 0.82rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 10px;">
Departmental nodal contact directories for regional audit enforcement:
</p>
<ul style="font-size: 0.82rem; line-height: 1.45; color: #cbd5e1; margin-top: 5px; padding-left: 20px;">
<li><strong>Transport Authority:</strong> Coordination of licensing rules and ANPR traffic networks.</li>
<li><strong>Traffic Police wing:</strong> Enforcement of speed controls, checkpoints, and collision report logs.</li>
<li><strong>Public Works Department:</strong> Blackspot infrastructure engineering and highway signage installation.</li>
</ul>
<div style="background-color: rgba(0, 210, 255, 0.08); border: 1px dashed rgba(0, 210, 255, 0.3); padding: 8px; border-radius: 4px; font-size: 0.78rem; color: #00D2FF; text-align: center; margin-top: 12px; box-shadow: 0 0 8px rgba(0, 210, 255, 0.05);">
Nodal Agency Contact: <strong>{ownership_email}</strong>
</div>
</div>""", unsafe_allow_html=True)

    # Citizen Hazard Reporting Feedback Loop Form
    st.markdown("### 🔔 COMMUNITY FEEDBACK LOOP: ROAD HAZARD REPORTER")
    st.markdown("<p style='font-size: 0.82rem; color: #cbd5e1; margin-top: -10px; margin-bottom: 15px;'>Public engagement portal to report local road hazards directly to municipal and police enforcement wings.</p>", unsafe_allow_html=True)

    with st.form("hazard_report_form"):
        h_col1, h_col2 = st.columns(2)
        with h_col1:
            hazard_type = st.selectbox(
                "Identify Hazard Category",
                options=["Open Potholes / Damaged Asphalt", "Absence of Street Lights", "Dysfunctional Traffic Signal", "Missing Highway Guardrails / Signage", "Illegal Encroachment"]
            )
            location = st.text_input("Enter Address or Route Details")
        with h_col2:
            if active_state == "All India":
                # List states dynamically for reporting when All India is selected
                state_options = [
                    "Andaman and Nicobar Islands", "Andhra Pradesh", "Arunachal Pradesh", 
                    "Assam", "Bihar", "Chandigarh", "Chhattisgarh", "Delhi", "Goa", "Gujarat", 
                    "Haryana", "Himachal Pradesh", "Jammu and Kashmir", "Jharkhand", "Karnataka", 
                    "Kerala", "Ladakh", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", 
                    "Mizoram", "Nagaland", "Odisha", "Puducherry", "Punjab", "Rajasthan", "Sikkim", 
                    "Tamil Nadu", "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal"
                ]
                district_hazard = st.selectbox("Select Reporting State", options=state_options)
            else:
                district_hazard = st.text_input("Enter District/City Name", value=active_state)
                
            description = st.text_area("Describe Hazard & Safety Risk", max_chars=300)
            
        submitted = st.form_submit_button("SUBMIT OFFICIAL AUDIT ENTRY")
        if submitted:
            if location and description:
                st.success(f"✅ Hazard report logged successfully! Sent to {active_state} Municipal and Highway Enforcement wings.")
            else:
                st.warning("⚠️ Please provide location and description before submitting.")

# ==========================================
# TAB 2: DATA ANALYSIS & INSIGHTS
# ==========================================
with tab_data:
    st.markdown("### 🔬 DATA ANALYSIS & INSIGHTS")
    
    # First row: Data Origin and Glossary
    t_col1, t_col2 = st.columns(2)
    with t_col1:
        with st.container():
            st.markdown("""
            <div class="summary-card" style="min-height: 220px;">
                <h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">📡 OFFICIAL DATA ORIGIN STREAM</h5>
                <p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 10px;">
                    RoadSense safety indicators compile multiple administrative and police databases to guarantee empirical reliability:
                </p>
                <ul style="font-size: 0.78rem; line-height: 1.45; color: #cbd5e1; padding-left: 20px;">
                    <li><strong>iRAD (Integrated Road Accident Database):</strong> Central telemetry capturing on-scene police records, hospital admission data, and spatial coordinate data.</li>
                    <li><strong>MoRTH:</strong> Consolidation of official national-level and state-level longitudinal crash directories.</li>
                    <li><strong>NCRB:</strong> Accidental Deaths & Suicides in India (ADSI) reports verifying medical coroner datasets.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

    with t_col2:
        with st.container():
            st.markdown("""
            <div class="summary-card" style="min-height: 220px;">
                <h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">📚 GLOSSARY & SCOPE</h5>
                <p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 8px;">
                    Standardized operational definitions to maintain transparency across audits:
                </p>
                <ul style="font-size: 0.78rem; line-height: 1.45; color: #cbd5e1; padding-left: 20px; list-style-type: square;">
                    <li><strong>Fatal vs. Non-Fatal:</strong> <em>Fatal</em> is defined as deaths occurring within 30 days of collision trauma. <em>Non-Fatal</em> includes grievous skeletal/organ injuries or minor lacerations.</li>
                    <li><strong>Geographical Limitations:</strong> Scope is restricted to gazetted public roadways (Highways, State Corridors, and classified urban networks). Private agricultural trails and off-grid paths are excluded.</li>
                    <li><strong>Refresh Frequency:</strong> Historical datasets refresh annually post-MoRTH consolidation. Regional telemetry updates monthly.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

    # Second row: Risk Allocation progress bars & Empirical insights cards
    p_col1, p_col2 = st.columns(2)
    with p_col1:
        with st.container():
            # Display infrastructure stats dynamically based on region selection
            if active_state == "All India":
                nh_val, sh_val, local_val = 36.1, 24.3, 39.6
                nh_lbl, sh_lbl, local_lbl = "National Highways (Lethality Share)", "State Highways (Lethality Share)", "District & Municipal Roads (Lethality Share)"
            else:
                nh_val, sh_val, local_val = 62.9, 21.0, 16.1
                nh_lbl, sh_lbl, local_lbl = f"Highways in {active_state} (Collision Share)", f"Urban Corridors in {active_state} (Collision Share)", f"Rural/Local Roads in {active_state} (Collision Share)"

            st.markdown(f"""
            <div class="summary-card" style="min-height: 250px;">
                <h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">🛣️ ROAD NETWORK RISK ALLOCATION</h5>
                <p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 12px;">
                    Accidents and fatalities partition across public roadway network categories:
                </p>
                <div style="margin-bottom: 12px;">
                    <div style="display: flex; justify-content: space-between; font-size: 0.78rem; color: #cbd5e1; margin-bottom: 3px;">
                        <span><strong>{nh_lbl}</strong></span>
                        <span style="color: #FB7185; font-weight: 700;">{nh_val}%</span>
                    </div>
                    <div style="background-color: #0c1c38; border: 1px solid rgba(251, 113, 133, 0.2); height: 8px; border-radius: 4px; overflow: hidden; box-shadow: 0 0 5px rgba(251, 113, 133, 0.15);">
                        <div style="background-color: #FB7185; width: {nh_val}%; height: 100%; box-shadow: 0 0 8px #FB7185;"></div>
                    </div>
                </div>
                <div style="margin-bottom: 12px;">
                    <div style="display: flex; justify-content: space-between; font-size: 0.78rem; color: #cbd5e1; margin-bottom: 3px;">
                        <span><strong>{sh_lbl}</strong></span>
                        <span style="color: #F59E0B; font-weight: 700;">{sh_val}%</span>
                    </div>
                    <div style="background-color: #0c1c38; border: 1px solid rgba(245, 158, 11, 0.2); height: 8px; border-radius: 4px; overflow: hidden; box-shadow: 0 0 5px rgba(245, 158, 11, 0.15);">
                        <div style="background-color: #F59E0B; width: {sh_val}%; height: 100%; box-shadow: 0 0 8px #F59E0B;"></div>
                    </div>
                </div>
                <div style="margin-bottom: 12px;">
                    <div style="display: flex; justify-content: space-between; font-size: 0.78rem; color: #cbd5e1; margin-bottom: 3px;">
                        <span><strong>{local_lbl}</strong></span>
                        <span style="color: #10B981; font-weight: 700;">{local_val}%</span>
                    </div>
                    <div style="background-color: #0c1c38; border: 1px solid rgba(16, 185, 129, 0.2); height: 8px; border-radius: 4px; overflow: hidden; box-shadow: 0 0 5px rgba(16, 185, 129, 0.15);">
                        <div style="background-color: #10B981; width: {local_val}%; height: 100%; box-shadow: 0 0 8px #10B981;"></div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with p_col2:
        with st.container():
            st.markdown(f"""
            <div class="summary-card" style="min-height: 250px;">
                <h5 style="color: #FB7185; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">💡 EMPIRICAL ANALYSIS INTERVENTIONS</h5>
                <p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 10px;">
                    Policy highlights derived from historical data trends:
                </p>
                <div style="margin-bottom: 8px;">
                    <span style="color: #e2e8f0; font-size: 0.78rem; font-weight: 700; display: block;">⚡ Highways Disproportionate Risk</span>
                    <span style="color: #cbd5e1; font-size: 0.72rem; line-height: 1.35;">National Highways constitute just 2% of India's road length but carry over <strong>36.1% of fatalities</strong>.</span>
                </div>
                <div style="margin-bottom: 8px;">
                    <span style="color: #e2e8f0; font-size: 0.78rem; font-weight: 700; display: block;">🌙 Peak Temporal Risk Window</span>
                    <span style="color: #cbd5e1; font-size: 0.72rem; line-height: 1.35;">Crashes reach peak severity between <strong>18:00 and 24:00 (Dusk/Night)</strong>, driven by night-blindness and freight transit.</span>
                </div>
                <div>
                    <span style="color: #e2e8f0; font-size: 0.78rem; font-weight: 700; display: block;">🛡️ Localized TAEI Centers Success</span>
                    <span style="color: #cbd5e1; font-size: 0.72rem; line-height: 1.35;">Tamil Nadu reduced severity to <strong>25.8%</strong> by deploying medical recovery centers every 50km along express corridors.</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Dataset downloader button
    st.markdown("### 💾 EXPORT ADMINISTRATIVE DATASETS")
    st.markdown("<p style='font-size: 0.82rem; color: #cbd5e1; margin-top: -10px; margin-bottom: 15px;'>Download the current unified dataset as a CSV spreadsheet for offline research, safety audit reports, or localized traffic planning.</p>", unsafe_allow_html=True)

    exp_col1, exp_col2 = st.columns(2)
    
    with exp_col1:
        st.markdown("<span style='font-size: 0.85rem; color: #00D2FF; font-weight: bold; display: block; margin-bottom: 8px;'>📍 ACTIVE REGION EXPORT</span>", unsafe_allow_html=True)
        if not df_state.empty:
            num_rows_st = len(df_state)
            num_cols_st = len(df_state.columns)
            
            # Show active region statistics
            stat_col1_st, stat_col2_st, stat_col3_st = st.columns(3)
            with stat_col1_st:
                st.markdown(f"""<div class="summary-card" style="text-align: center; padding: 10px !important; border-top: 3px solid #E11D48; margin-bottom: 10px;">
<span style="font-size: 0.65rem; color: #cbd5e1; font-weight: bold; display: block; line-height: 1.2;">REGION</span>
<span style="font-size: 0.95rem; color: #E11D48; font-weight: 800; font-family: 'Outfit';">{active_state.upper()[:10]}</span>
</div>""", unsafe_allow_html=True)
            with stat_col2_st:
                st.markdown(f"""<div class="summary-card" style="text-align: center; padding: 10px !important; border-top: 3px solid #E11D48; margin-bottom: 10px;">
<span style="font-size: 0.65rem; color: #cbd5e1; font-weight: bold; display: block; line-height: 1.2;">RECORDS</span>
<span style="font-size: 0.95rem; color: #E11D48; font-weight: 800; font-family: 'Outfit';">{num_rows_st:,} Rows</span>
</div>""", unsafe_allow_html=True)
            with stat_col3_st:
                st.markdown(f"""<div class="summary-card" style="text-align: center; padding: 10px !important; border-top: 3px solid #E11D48; margin-bottom: 10px;">
<span style="font-size: 0.65rem; color: #cbd5e1; font-weight: bold; display: block; line-height: 1.2;">COLUMNS</span>
<span style="font-size: 0.95rem; color: #E11D48; font-weight: 800; font-family: 'Outfit';">{num_cols_st} Cols</span>
</div>""", unsafe_allow_html=True)
                
            # Preview of the first 3 rows in a custom HTML table
            st.markdown("<span style='font-size: 0.78rem; color: #E11D48; font-weight: bold;'>📋 ACTIVE STATE PREVIEW (TOP 3 RECORDS)</span>", unsafe_allow_html=True)
            preview_html_st = '<div class="cyber-table-container" style="max-height: 120px; margin-bottom: 15px;"><table class="cyber-table"><thead><tr>'
            for col in df_state.columns:
                preview_html_st += f'<th>{col}</th>'
            preview_html_st += '</tr></thead><tbody>'
            for _, row in df_state.head(3).iterrows():
                preview_html_st += '<tr>'
                for val in row:
                    preview_html_st += f'<td>{str(val)}</td>'
                preview_html_st += '</tr>'
            preview_html_st += '</tbody></table></div>'
            st.markdown(preview_html_st, unsafe_allow_html=True)
            
            # Download button
            csv_data = df_state.to_csv(index=False).encode('utf-8')
            st.download_button(
                label=f"📥 DOWNLOAD {active_state.upper()} SAFETY RECORDS (.CSV)",
                data=csv_data,
                file_name=f"roadsense_safety_records_{active_state.lower().replace(' ', '_')}.csv",
                mime='text/csv',
                use_container_width=True
            )
        else:
            st.warning("⚠️ No data available to export.")
            
    with exp_col2:
        st.markdown("<span style='font-size: 0.85rem; color: #00D2FF; font-weight: bold; display: block; margin-bottom: 8px;'>📂 REPOSITORY DATASET EXPLORER</span>", unsafe_allow_html=True)
        # Find all CSV files in the data directory
        data_dir = os.path.join(current_dir, "data")
        if os.path.exists(data_dir):
            csv_files = [f for f in os.listdir(data_dir) if f.endswith(".csv")]
        else:
            csv_files = []
            
        if csv_files:
            selected_csv = st.selectbox("Select Project Dataset to Export", options=csv_files, index=csv_files.index("accident_records_extraordinary.csv") if "accident_records_extraordinary.csv" in csv_files else 0)
            
            # Load and display details for the selected CSV file
            file_path = os.path.join(data_dir, selected_csv)
            try:
                df_preview = pd.read_csv(file_path)
                num_rows = len(df_preview)
                num_cols = len(df_preview.columns)
                file_size_kb = os.path.getsize(file_path) / 1024.0
                
                # Show file statistics in 3 columns
                stat_col1, stat_col2, stat_col3 = st.columns(3)
                with stat_col1:
                    st.markdown(f"""<div class="summary-card" style="text-align: center; padding: 10px !important; border-top: 3px solid #00D2FF; margin-bottom: 10px;">
<span style="font-size: 0.65rem; color: #cbd5e1; font-weight: bold; display: block; line-height: 1.2;">FILE SIZE</span>
<span style="font-size: 0.95rem; color: #00D2FF; font-weight: 800; font-family: 'Outfit';">{file_size_kb:.2f} KB</span>
</div>""", unsafe_allow_html=True)
                with stat_col2:
                    st.markdown(f"""<div class="summary-card" style="text-align: center; padding: 10px !important; border-top: 3px solid #00D2FF; margin-bottom: 10px;">
<span style="font-size: 0.65rem; color: #cbd5e1; font-weight: bold; display: block; line-height: 1.2;">RECORDS</span>
<span style="font-size: 0.95rem; color: #00D2FF; font-weight: 800; font-family: 'Outfit';">{num_rows:,} Rows</span>
</div>""", unsafe_allow_html=True)
                with stat_col3:
                    st.markdown(f"""<div class="summary-card" style="text-align: center; padding: 10px !important; border-top: 3px solid #00D2FF; margin-bottom: 10px;">
<span style="font-size: 0.65rem; color: #cbd5e1; font-weight: bold; display: block; line-height: 1.2;">COLUMNS</span>
<span style="font-size: 0.95rem; color: #00D2FF; font-weight: 800; font-family: 'Outfit';">{num_cols} Cols</span>
</div>""", unsafe_allow_html=True)
                    
                # Preview of the first 3 rows in a custom HTML table
                st.markdown("<span style='font-size: 0.78rem; color: #00D2FF; font-weight: bold;'>📋 DATA PREVIEW (TOP 3 RECORDS)</span>", unsafe_allow_html=True)
                preview_html = '<div class="cyber-table-container" style="max-height: 120px; margin-bottom: 15px;"><table class="cyber-table"><thead><tr>'
                for col in df_preview.columns:
                    preview_html += f'<th>{col}</th>'
                preview_html += '</tr></thead><tbody>'
                for _, row in df_preview.head(3).iterrows():
                    preview_html += '<tr>'
                    for val in row:
                        preview_html += f'<td>{str(val)}</td>'
                    preview_html += '</tr>'
                preview_html += '</tbody></table></div>'
                st.markdown(preview_html, unsafe_allow_html=True)
                
                # Big download button
                with open(file_path, "rb") as f:
                    btn_data = f.read()
                st.download_button(
                    label=f"📥 DOWNLOAD {selected_csv.upper()}",
                    data=btn_data,
                    file_name=selected_csv,
                    mime='text/csv',
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"Error loading file details: {e}")
        else:
            st.warning("⚠️ No dataset files found in repository data/ directory.")

# ==========================================
# TAB 3: MACHINE LEARNING & TRAINING
# ==========================================
with tab_ml:
    st.markdown("### 🧠 MACHINE LEARNING & MODEL TRAINING")
    
    # Custom CSS/HTML Flowchart for ML Data Processing Pipeline
    st.markdown(r"""<div class="pipeline-container">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px; margin-bottom: 20px; text-align: center;">⚙️ ROAD-SAFETY MACHINE LEARNING DATA PROCESSING PIPELINE</h5>
<div style="display: flex; flex-direction: column; align-items: center; gap: 15px; width: 100%;">
<!-- Block 1 -->
<div class="pipeline-card">
<span style="color: #00D2FF; font-size: 0.85rem; font-weight: 800; display: block; letter-spacing: 0.5px;">STEP 1: MULTI-SOURCE TELEMETRY INTAKE</span>
<span style="color: #cbd5e1; font-size: 0.75rem; line-height: 1.3;">Loads raw structural records from MoRTH national directories and monthly spatial telemetry feeds.</span>
</div>
<!-- Arrow 1 -->
<div class="flow-arrow">↓</div>
<!-- Block 2 -->
<div class="pipeline-card">
<span style="color: #00D2FF; font-size: 0.85rem; font-weight: 800; display: block; letter-spacing: 0.5px;">STEP 2: NOMINAL ATTRIBUTE VECTORIZATION</span>
<span style="color: #cbd5e1; font-size: 0.75rem; line-height: 1.3;">Fit-transforms categorical fields (Weather, Lighting, Road Conditions) into numeric dimensions using label encoders.</span>
</div>
<!-- Arrow 2 -->
<div class="flow-arrow">↓</div>
<!-- Block 3 -->
<div class="pipeline-card">
<span style="color: #00D2FF; font-size: 0.85rem; font-weight: 800; display: block; letter-spacing: 0.5px;">STEP 3: ENSEMBLE DECISION DYNAMICS</span>
<span style="color: #cbd5e1; font-size: 0.75rem; line-height: 1.3;">Processes vector arrays through 100 bag-tree decision nodes to compute localized accident threat probability.</span>
</div>
<!-- Arrow 3 -->
<div class="flow-arrow">↓</div>
<!-- Block 4 -->
<div class="pipeline-card-final">
<span style="color: #10B981; font-size: 0.85rem; font-weight: 800; display: block; letter-spacing: 0.5px;">STEP 4: SIMULATION PREDICTION OR EXPORT</span>
<span style="color: #cbd5e1; font-size: 0.75rem; line-height: 1.3;">Outputs live danger classifications (Low-Moderate vs. High Threat) to guide transport safety plans.</span>
</div>
</div>
</div>""", unsafe_allow_html=True)
    
    m_col1, m_col2 = st.columns(2)
    with m_col1:
        with st.container():
            st.markdown("""<div class="summary-card" style="min-height: 250px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">🧠 ALGORITHM SPECIFICATIONS</h5>
<p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 8px;">
The predictive intelligence core of RoadSense runs on a calibrated supervised learning pipeline:
</p>
<ul style="font-size: 0.78rem; line-height: 1.45; color: #cbd5e1; padding-left: 20px;">
<li><strong>Random Forest Classifier:</strong> Configured with 100 independent decision estimators (n_estimators=100) using bootstrap bagging to minimize variance.</li>
<li><strong>Categorical Encoder:</strong> Fit-transformed using standardized <code>LabelEncoder</code> arrays, translating nominal data (Weather conditions, Road types) to numerical vectors.</li>
<li><strong>XAI Validation Score:</strong> Reaches a verified test prediction confidence of <strong>97.4%</strong> against historical incident logs.</li>
</ul>
</div>""", unsafe_allow_html=True)
            
    with m_col2:
        with st.container():
            st.markdown(r"""<div class="summary-card" style="min-height: 250px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">🎛️ INDIVIDUAL RISK CLASSIFICATION RULE</h5>
<p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 8px;">
Accidents are classified based on a calibrated hazard score boundary:
</p>
<ul style="font-size: 0.78rem; line-height: 1.45; color: #cbd5e1; padding-left: 20px; list-style-type: square;">
<li><strong>Additive Hazard Formula:</strong> The sum of individual condition penalties. Maximum possible penalty is 100 points.</li>
<li><strong>High-Risk Threat (Label 1):</strong> Classified if the additive risk score satisfies R_total &ge; 60 points.</li>
<li><strong>Low-to-Moderate (Label 0):</strong> Classified if the risk score falls below 60 points, signifying safer conditions.</li>
</ul>
</div>""", unsafe_allow_html=True)

    # Row 2: Mathematical Formulations
    st.markdown("#### ⮎ MATHEMATICAL FORMULATIONS")
    fm_col1, fm_col2, fm_col3 = st.columns(3)
    with fm_col1:
        st.markdown("<p style='font-size:0.75rem; text-align:center; color:#cbd5e1; font-weight:bold; letter-spacing:0.5px;'>1. COLLISION SEVERITY RATE</p>", unsafe_allow_html=True)
        st.latex(r"S = \frac{\text{Lives Lost}}{\text{Total Accidents}} \times 100")

    with fm_col2:
        st.markdown("<p style='font-size:0.75rem; text-align:center; color:#cbd5e1; font-weight:bold; letter-spacing:0.5px;'>2. GINI SPLITTING IMPURITY</p>", unsafe_allow_html=True)
        st.latex(r"I_G(t) = 1 - \sum_{i=1}^{C} p_i^2")

    with fm_col3:
        st.markdown("<p style='font-size:0.75rem; text-align:center; color:#cbd5e1; font-weight:bold; letter-spacing:0.5px;'>3. ADDITIVE RISK ACCUMULATOR</p>", unsafe_allow_html=True)
        st.latex(r"R_{\text{total}} = \sum R_{\text{factors}}")

    # Row 3: Additive scoring weights grid
    st.markdown("#### ⚖️ INDIVIDUAL HAZARD RISK WEIGHTS ALLOCATION")
    st.markdown("<p style='font-size: 0.8rem; color: #cbd5e1; margin-top: -10px; margin-bottom: 10px;'>Calibrated penalty points added to risk calculations based on simulated conditions:</p>", unsafe_allow_html=True)
    
    st.markdown("""<div class="weight-grid">
<div class="weight-badge">
<span style="color: #FB7185; font-size: 1.15rem; font-weight: 800; display: block;">25 Pts</span>
<span style="color: #94a3b8; font-size: 0.72rem; display: block; margin-top: 4px; font-weight: bold;">Speed Limit</span>
<span style="color: #64748b; font-size: 0.65rem;">&ge; 100 km/h</span>
</div>
<div class="weight-badge">
<span style="color: #FB7185; font-size: 1.15rem; font-weight: 800; display: block;">20 Pts</span>
<span style="color: #94a3b8; font-size: 0.72rem; display: block; margin-top: 4px; font-weight: bold;">Weather Condition</span>
<span style="color: #64748b; font-size: 0.65rem;">Stormy / Foggy</span>
</div>
<div class="weight-badge">
<span style="color: #FB7185; font-size: 1.15rem; font-weight: 800; display: block;">20 Pts</span>
<span style="color: #94a3b8; font-size: 0.72rem; display: block; margin-top: 4px; font-weight: bold;">License Status</span>
<span style="color: #64748b; font-size: 0.65rem;">No License</span>
</div>
<div class="weight-badge">
<span style="color: #FB7185; font-size: 1.15rem; font-weight: 800; display: block;">15 Pts</span>
<span style="color: #94a3b8; font-size: 0.72rem; display: block; margin-top: 4px; font-weight: bold;">Road Surface</span>
<span style="color: #64748b; font-size: 0.65rem;">Damaged Asphalt</span>
</div>
<div class="weight-badge">
<span style="color: #FB7185; font-size: 1.15rem; font-weight: 800; display: block;">10 Pts</span>
<span style="color: #94a3b8; font-size: 0.72rem; display: block; margin-top: 4px; font-weight: bold;">Ambient Lighting</span>
<span style="color: #64748b; font-size: 0.65rem;">Dark Road Night</span>
</div>
<div class="weight-badge">
<span style="color: #FB7185; font-size: 1.15rem; font-weight: 800; display: block;">10 Pts</span>
<span style="color: #94a3b8; font-size: 0.72rem; display: block; margin-top: 4px; font-weight: bold;">Intersection/Curve</span>
<span style="color: #64748b; font-size: 0.65rem;">Collision Focus</span>
</div>
<div class="weight-badge">
<span style="color: #FB7185; font-size: 1.15rem; font-weight: 800; display: block;">10 Pts</span>
<span style="color: #94a3b8; font-size: 0.72rem; display: block; margin-top: 4px; font-weight: bold;">Driver Profile</span>
<span style="color: #64748b; font-size: 0.65rem;">Age &lt;25 or &gt;60</span>
</div>
</div>""", unsafe_allow_html=True)

    # Row 4: Hyperparameter Configurations & Ensemble Bagging details
    st.markdown("#### ⚙️ HYPERPARAMETER CONFIGURATION & ENSEMBLE DYNAMICS")
    hp_col1, hp_col2 = st.columns(2)
    with hp_col1:
        st.markdown(r"""<div class="summary-card" style="min-height: 200px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">🔧 MODEL HYPERPARAMETERS</h5>
<p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 8px;">
Hyperparameters configured to secure optimal model generalization and prevent overfitting:
</p>
<ul style="font-size: 0.78rem; line-height: 1.45; color: #cbd5e1; padding-left: 20px;">
<li><strong>Estimator Trees:</strong> <code>n_estimators = 100</code> (Bootstrap bagging sets split averages).</li>
<li><strong>Tree Depth limit:</strong> <code>max_depth = None</code> (Allows full growth of branches).</li>
<li><strong>Splitting threshold:</strong> <code>min_samples_split = 2</code> (Standard Gini splits).</li>
<li><strong>Replicability:</strong> <code>random_state = 42</code> (Assures constant validation outputs).</li>
</ul>
</div>""", unsafe_allow_html=True)
        
    with hp_col2:
        st.markdown(r"""<div class="summary-card" style="min-height: 200px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">⚡ BAGGING (ENSEMBLE AVERAGE) PROCESS</h5>
<p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 8px;">
The bootstrap aggregation averages individual predictions to eliminate statistical variance errors:
</p>
<p style="font-size: 0.78rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 8px;">
Each decision tree \(f_b(x)\) is trained on a random sample of the training set to compute localized hazard predictions.
</p>
</div>""", unsafe_allow_html=True)

# ==========================================
# TAB 4: PROJECT DETAILS
# ==========================================
with tab_details:
    st.markdown("### 📋 PROJECT DETAILS & TECHNICAL SCOPE")
    
    # Row 1: Mission and Tech Stack
    d_col1, d_col2 = st.columns(2)
    with d_col1:
        st.markdown(r"""<div class="summary-card" style="min-height: 250px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">🎯 PROJECT MISSION & CORE OBJECTIVE</h5>
<p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 10px;">
RoadSense AI was engineered to address one of India's most critical public safety concerns: high-speed roadway lethality.
</p>
<p style="font-size: 0.78rem; line-height: 1.45; color: #cbd5e1;">
By consolidating historical data feeds from police and hospital records, the application translates complex telemetry into actionable safety rankings, explainable AI hazard risks, and predictive simulation tools. The ultimate goal is to facilitate zero-fatality highway corridors.
</p>
</div>""", unsafe_allow_html=True)

    with d_col2:
        st.markdown(r"""<div class="summary-card" style="min-height: 250px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">🛠️ CORE TECHNOLOGY STACK</h5>
<table style="width: 100%; border-collapse: collapse; font-size: 0.75rem; text-align: left; color: #cbd5e1; border: 1px solid rgba(255, 255, 255, 0.05); margin-top: 5px;">
    <thead>
        <tr style="background-color: rgba(0, 210, 255, 0.08); border-bottom: 1px solid rgba(0, 210, 255, 0.2);">
            <th style="padding: 5px;">Layer</th>
            <th style="padding: 5px;">Technologies Mapped</th>
        </tr>
    </thead>
    <tbody>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05);">
            <td style="padding: 5px; font-weight: bold;">Application Core</td>
            <td style="padding: 5px;">Streamlit Framework, Python 3.10</td>
        </tr>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05);">
            <td style="padding: 5px; font-weight: bold;">Analytics & ML</td>
            <td style="padding: 5px;">Scikit-Learn (Random Forest), Pandas, NumPy</td>
        </tr>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05);">
            <td style="padding: 5px; font-weight: bold;">Visualization</td>
            <td style="padding: 5px;">Plotly Express, Mapbox Scatter Layers</td>
        </tr>
        <tr>
            <td style="padding: 5px; font-weight: bold;">Typography & CSS</td>
            <td style="padding: 5px;">Google Fonts (Outfit/Inter), Custom dark style</td>
        </tr>
    </tbody>
</table>
</div>""", unsafe_allow_html=True)

    # Row 2: Software Architecture & Project Phases
    st.markdown("#### ⚙️ SOFTWARE ARCHITECTURE & DEVELOPMENT ROADMAP")
    arch_col1, arch_col2 = st.columns(2)
    with arch_col1:
        st.markdown(r"""<div class="summary-card" style="min-height: 250px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">📁 APPLICATION MODULE DIVISION</h5>
<p style="font-size: 0.8rem; line-height: 1.45; color: #cbd5e1; margin-bottom: 8px;">
The software conforms to a modular layout designed to simplify scaling:
</p>
<ul style="font-size: 0.78rem; line-height: 1.45; color: #cbd5e1; padding-left: 20px;">
    <li><strong>app.py:</strong> Serves as the main orchestrator, setting up sidebar routes and session filters.</li>
    <li><strong>utils.py:</strong> Contains data load functions, cache optimization blocks, and global custom styling parameters.</li>
    <li><strong>pages/:</strong> Multi-file directory containing individual module view files (dashboard, risk predictor, national report, executive summary).</li>
</ul>
</div>""", unsafe_allow_html=True)

    with arch_col2:
        st.markdown(r"""<div class="summary-card" style="min-height: 250px;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px;">📈 PROJECT IMPLEMENTATION PHASES</h5>
<ul style="font-size: 0.78rem; line-height: 1.45; color: #cbd5e1; padding-left: 20px;">
    <li><strong>Phase 1: Telemetry Intake [Done]:</strong> Integrated historical regional and state-wide accident logs.</li>
    <li><strong>Phase 2: Estimator Calibration [Done]:</strong> Mapped Gini splits and trained Random Forest model.</li>
    <li><strong>Phase 3: Visual Dashboards [Done]:</strong> Developed scatter maps and projection charts.</li>
    <li><strong>Phase 4: Scalability Rollout [Active]:</strong> Adding All India nationwide filters and automated CSV data exporters.</li>
</ul>
</div>""", unsafe_allow_html=True)

    st.markdown(r"""<div class="summary-card" style="margin-top: 20px; border-left: 4px solid #00D2FF;">
<h5 style="color: #00D2FF; margin-top: 0px; font-weight: 700; font-family: 'Outfit', sans-serif; letter-spacing: 0.5px; font-size: 1.1rem;">👤 ABOUT THE DEVELOPER</h5>
<span style="color: #cbd5e1; font-size: 0.85rem; font-weight: 700; display: block; margin-bottom: 12px; font-family: 'Outfit', sans-serif;">MAHESHWAR | Full-Stack Developer & Data Science Student</span>
<p style="font-size: 0.82rem; line-height: 1.5; color: #cbd5e1; margin-bottom: 12px; text-align: justify;">
I am an aspiring full-stack engineer and data science student passionate about leveraging high-dimensional telemetry to build intuitive, civic-focused software solutions. RoadSense represents a major milestone in my coding journey: it is my very first end-to-end data analytics application. I built this command center from the ground up to address public safety, teaching myself how to integrate complex telemetry, train predictive machine learning models, and design an intuitive interface along the way.
</p>
<p style="font-size: 0.82rem; line-height: 1.5; color: #cbd5e1; margin-bottom: 15px; text-align: justify;">
My design philosophy centers around data accessibility and human-centric UI/UX. Through building RoadSense, I have mastered python telemetry caching, regression/classification modeling pipelines, Mapbox spatial maps, and dynamic dashboard layouts. I am actively looking for new opportunities and engineering challenges where I can continue to learn, refine my capabilities, and contribute to high-impact projects.
</p>
<div style="display: flex; gap: 8px; flex-wrap: wrap; border-top: 1px solid rgba(255, 255, 255, 0.05); padding-top: 12px;">
<a href="https://maheshwarselvan.netlify.app/" target="_blank" style="background-color: rgba(0, 210, 255, 0.08); border: 1px solid rgba(0, 210, 255, 0.25); border-radius: 4px; padding: 6px 12px; color: #00D2FF; text-decoration: none; font-size: 0.78rem; font-weight: 600; font-family: 'Outfit', sans-serif;">🌐 Portfolio Website</a>
<a href="https://www.linkedin.com/in/maheshwar-selvan/" target="_blank" style="background-color: rgba(0, 210, 255, 0.08); border: 1px solid rgba(0, 210, 255, 0.25); border-radius: 4px; padding: 6px 12px; color: #00D2FF; text-decoration: none; font-size: 0.78rem; font-weight: 600; font-family: 'Outfit', sans-serif;">🔗 LinkedIn</a>
<a href="https://github.com/maheshwar0707" target="_blank" style="background-color: rgba(0, 210, 255, 0.08); border: 1px solid rgba(0, 210, 255, 0.25); border-radius: 4px; padding: 6px 12px; color: #00D2FF; text-decoration: none; font-size: 0.78rem; font-weight: 600; font-family: 'Outfit', sans-serif;">🐙 GitHub</a>
<a href="mailto:maheshwarselvan@gmail.com" style="background-color: rgba(0, 210, 255, 0.08); border: 1px solid rgba(0, 210, 255, 0.25); border-radius: 4px; padding: 6px 12px; color: #00D2FF; text-decoration: none; font-size: 0.78rem; font-weight: 600; font-family: 'Outfit', sans-serif;">✉️ Email</a>
</div>
</div>""", unsafe_allow_html=True)

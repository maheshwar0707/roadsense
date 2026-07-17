import sys
import os
import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
import plotly.graph_objects as go
import plotly.express as px

# Ensure local source modules are importable
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.preprocessing import clean_data, extract_features
from src.hotspot_detection import detect_spatial_hotspots
from src.explainability import get_shap_explanation, plot_shap_waterfall

# --- STREAMLIT PAGE SETUP ---
st.set_page_config(
    page_title="RoadSafe Traffic Intelligence Hub",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject Custom CSS for corporate dark theme (Deep Navy, Slate, Signal Yellow)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
    
    /* Global Base */
    .stApp {
        background-color: #0A192F;
        color: #e2e8f0;
        font-family: 'Outfit', 'Inter', sans-serif;
    }
    
    /* Command Center Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0d1e36 !important;
        border-right: 2px solid #FFD700;
    }
    
    /* Floating Glassmorphism Cards with entrance animations */
    @keyframes easeInOutCard {
        0% {
            opacity: 0;
            transform: translateY(15px) scale(0.98);
        }
        100% {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }
    
    .glass-card {
        background: rgba(13, 30, 54, 0.75);
        border-radius: 16px;
        border: 1px solid rgba(255, 215, 0, 0.15);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5), 0 0 15px rgba(255, 215, 0, 0.05);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        padding: 24px;
        margin-bottom: 24px;
        animation: easeInOutCard 0.7s cubic-bezier(0.16, 1, 0.3, 1) both;
    }
    
    .metric-value {
        font-size: 2.3rem;
        font-weight: 800;
        margin: 0;
        transition: color 0.3s ease;
    }
    
    .metric-label {
        font-size: 0.85rem;
        color: #8892B0;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        font-weight: 600;
    }
    
    /* Glow Text classes matching Signal yellow and warning red */
    .neon-yellow {
        color: #FFD700;
        text-shadow: 0 0 8px rgba(255, 215, 0, 0.4);
    }
    .neon-red {
        color: #ff3e3e;
        text-shadow: 0 0 8px rgba(255, 62, 62, 0.4);
    }
    .neon-slate {
        color: #8892B0;
        text-shadow: 0 0 8px rgba(136, 146, 176, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# --- DATA & MODEL LOADER ---
@st.cache_data
def load_and_preprocess_data():
    """Loads, merges, cleans, and applies DBSCAN clustering to the dataset."""
    acc_path = os.path.join(project_root, "data", "Accidents.csv")
    veh_path = os.path.join(project_root, "data", "Vehicles.csv")
    cas_path = os.path.join(project_root, "data", "Casualties.csv")
    
    # Fallback mock paths
    if not (os.path.exists(acc_path) and os.path.exists(veh_path) and os.path.exists(cas_path)):
        acc_path = os.path.join(project_root, "data", "accidents_mock.csv")
        veh_path = os.path.join(project_root, "data", "vehicles_mock.csv")
        cas_path = os.path.join(project_root, "data", "casualties_mock.csv")
        
    try:
        acc = pd.read_csv(acc_path)
        veh = pd.read_csv(veh_path)
        cas = pd.read_csv(cas_path)
        
        df = acc.set_index('Accident_Index').join(veh.set_index('Accident_Index'), how='inner', lsuffix='_acc', rsuffix='_veh')
        df = df.join(cas.set_index('Accident_Index'), how='inner', rsuffix='_cas')
        df.reset_index(inplace=True)
        
        df_cleaned = clean_data(df)
        df_features = extract_features(df_cleaned)
        df_hotspots = detect_spatial_hotspots(df_features)
        
        return df_hotspots, os.path.basename(acc_path)
    except Exception as e:
        st.error(f"Error loading datasets: {e}")
        return pd.DataFrame(), "Unknown"

# Load dataset and extract active parameters
df_data, dataset_name = load_and_preprocess_data()

# --- THE MASTER: DATA INTELLIGENCE & ENRICHMENT LAYER ---
def enrich_data(df):
    """
    Enriches the loaded/clustered dataset with visual mapping columns.
    Defensively checks and guarantees that all indexing columns exist to avoid KeyErrors.
    """
    if df.empty:
        return df
        
    df_enriched = df.copy()
    
    # 1. Guarantee structural columns exist to prevent index errors
    required_cols = {
        'Hour': 12,
        'Is_Night': 0,
        'Accident_Severity': 3,
        'Weather_Conditions': 1,
        'Road_Surface_Conditions': 1,
        'Latitude': 51.5074,
        'Longitude': -0.1278,
        'Risk_Zone': 'LOW RISK',
        'Cluster_ID': -1,
        'Accident_Index': 'UNKNOWN'
    }
    
    for col, default_val in required_cols.items():
        if col not in df_enriched.columns:
            df_enriched[col] = default_val
            
    # 2. Check and parse Hour from Time if Hour was defaulted but Time exists
    if 'Time' in df_enriched.columns and (df_enriched['Hour'] == 12).all():
        try:
            time_series = pd.to_datetime(df_enriched['Time'], format='%H:%M', errors='coerce')
            mask_naive = time_series.isna() & df_enriched['Time'].notna()
            if mask_naive.any():
                time_series.loc[mask_naive] = pd.to_datetime(df_enriched['Time'].loc[mask_naive], format='%H:%M:%S', errors='coerce')
            df_enriched['Hour'] = time_series.dt.hour.fillna(12).astype(int)
            df_enriched['Is_Night'] = ((df_enriched['Hour'] >= 18) | (df_enriched['Hour'] <= 6)).astype(int)
        except Exception:
            pass
            
    # 3. Check and compute Risk_Zone
    if 'Accident_Severity' in df_enriched.columns:
        df_enriched['Risk_Zone'] = np.where(df_enriched['Accident_Severity'] > 2, 'HIGH RISK', 'LOW RISK')
        
    return df_enriched

df_data = enrich_data(df_data)

# Detect Active Region & Coordinates
mean_lat = df_data['Latitude'].mean() if not df_data.empty else 0.0
mean_lon = df_data['Longitude'].mean() if not df_data.empty else 0.0

# Chennai Coordinate Boundaries Range Check
is_chennai = (12.80 <= mean_lat <= 13.25) and (80.10 <= mean_lon <= 80.35)
active_region = "Chennai, India" if is_chennai else "London, UK"

# --- HIGH-FIDELITY SIMULATOR: DIAGNOSTIC ENGINE FORMULA ---
def calculate_weighted_risk(speed_limit, weather, lighting, junction_control, vehicle_type):
    """
    Calculates the Weighted Hazard Coefficient Risk Index (0-100).
    Uses strict multiplier architecture: Rain(1.5x), Night(1.8x), Unsignaled-Junction(2.0x).
    """
    # Base risk derived from speed limit
    base_risk = speed_limit * 0.5
    
    # Weather multiplier (1 = Clear, 2 = Rain, 3 = Fog)
    weather_mult = {1: 1.0, 2: 1.5, 3: 1.8}.get(weather, 1.0)
    
    # Lighting multiplier (1 = Day, 2 = Night, 3 = Dusk)
    lighting_mult = {1: 1.0, 2: 1.8, 3: 1.3}.get(lighting, 1.0)
    
    # Junction Control multiplier (1 = Signaled, 2 = Unsignaled)
    junction_mult = {1: 1.0, 2: 2.0}.get(junction_control, 1.0)
    
    # Vehicle Type multiplier (1 = Car, 2 = Two-Wheeler, 3 = Heavy Vehicle)
    vehicle_mult = {1: 1.0, 2: 1.5, 3: 1.8}.get(vehicle_type, 1.0)
    
    # Apply multipliers
    risk = base_risk * weather_mult * lighting_mult * junction_mult * vehicle_mult
    
    return min(max(float(risk), 0.0), 100.0)

# --- SIDEBAR (COMMAND CENTER) ---
st.sidebar.markdown(
    "<h1 class='neon-yellow' style='text-align: center; margin-bottom: 0px;'>🚨 RoadSafe Hub</h1>"
    "<p style='text-align: center; color: #8892b0; font-size: 0.85rem; letter-spacing: 1.5px;'>TRAFFIC DIAGNOSTIC HUB</p>",
    unsafe_allow_html=True
)
st.sidebar.markdown("---")

st.sidebar.subheader("Navigation")
page = st.sidebar.radio("Go to", ["Diagnostic Map", "Diagnostic Simulator", "Historical Analysis"])

# Sidebar System Status Display
st.sidebar.markdown(f"""
<div class="glass-card" style="padding: 16px; margin-top: 10px; border: 1px solid rgba(255, 215, 0, 0.25);">
    <h4 style="color: #FFD700; margin-top: 0px; margin-bottom: 10px; font-size: 0.95rem;">System Status</h4>
    <p style="margin: 4px 0; font-size: 0.85rem; color: #8892B0;"><b>Dataset:</b> {dataset_name}</p>
    <p style="margin: 4px 0; font-size: 0.85rem; color: #8892B0;"><b>Loaded Rows:</b> {len(df_data)}</p>
    <p style="margin: 4px 0; font-size: 0.85rem; color: #8892B0;"><b>Active Region:</b> {active_region}</p>
</div>
""", unsafe_allow_html=True)

# Global View Reset Button
if 'selected_accident_id' in st.session_state:
    st.sidebar.markdown("---")
    st.sidebar.subheader("Active Selections")
    st.sidebar.info(f"Selected ID: {st.session_state.get('selected_accident_id')}")
    if st.sidebar.button("Reset Selection (Global View)"):
        st.session_state.pop('selected_accident_id', None)
        st.rerun()

# --- DATA STATE MANAGEMENT (SESSION STATE FALLBACKS) ---
default_sevs = [1, 2, 3]
default_hours = (0, 23)
default_weather = sorted(df_data['Weather_Conditions'].unique().tolist()) if not df_data.empty and 'Weather_Conditions' in df_data.columns else []
default_road = sorted(df_data['Road_Surface_Conditions'].unique().tolist()) if not df_data.empty and 'Road_Surface_Conditions' in df_data.columns else []

selected_sevs = st.session_state.get('sev_filter', default_sevs)
hour_range = st.session_state.get('hour_filter', default_hours)
selected_weather = st.session_state.get('weather_filter', default_weather)
selected_road = st.session_state.get('road_filter', default_road)

# Filter the enriched dataset dynamically
filtered_df = df_data.copy()
if not df_data.empty:
    filtered_df = df_data[
        (df_data['Accident_Severity'].isin(selected_sevs)) &
        (df_data['Hour'] >= hour_range[0]) & 
        (df_data['Hour'] <= hour_range[1])
    ]
    if selected_weather:
        filtered_df = filtered_df[filtered_df['Weather_Conditions'].isin(selected_weather)]
    if selected_road:
        filtered_df = filtered_df[filtered_df['Road_Surface_Conditions'].isin(selected_road)]

# Apply Local Click-to-Diagnose Zone Filtering
if 'selected_accident_id' in st.session_state:
    clicked_id = st.session_state['selected_accident_id']
    secondary_df = filtered_df[filtered_df['Accident_Index'] == clicked_id].copy()
    kpi_df = secondary_df
else:
    secondary_df = filtered_df.copy()
    kpi_df = filtered_df.copy()

# Determine Live Data Status Indicator values
if filtered_df.empty:
    status_text = "Data Refreshing"
    status_color = "#ffb300"  # Amber
    border_color = "rgba(255, 179, 0, 0.2)"
else:
    status_text = "System Operational"
    status_color = "#00ff66"  # Green
    border_color = "rgba(0, 255, 102, 0.2)"

# --- HEADER SECTION & LIVE STATUS INDICATOR ---
header_col, status_col = st.columns([4, 1.2])
with header_col:
    st.markdown("<h1 class='neon-yellow' style='margin-bottom: 5px;'>RoadSafe Traffic Intelligence Hub</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #8892b0; font-size: 1.1rem; margin-top:0px;'>Industrial-Grade Traffic Diagnostic Platform</p>", unsafe_allow_html=True)
with status_col:
    st.markdown(f"""
    <div class="glass-card" style="padding: 12px; margin-bottom: 0px; text-align: center; border: 1px solid {border_color}; margin-top: 10px;">
        <div style="display: flex; align-items: center; justify-content: center; gap: 8px;">
            <span style="height: 10px; width: 10px; background-color: {status_color}; border-radius: 50%; display: inline-block; box-shadow: 0 0 8px {status_color};"></span>
            <span style="color: #e2e8f0; font-size: 0.95rem; font-weight: 600; font-family: Outfit;">{status_text}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- THE SLAVE: VISUAL RENDERING LAYER (KPI Cards) ---
kpi_col1, kpi_col2, kpi_col3 = st.columns(3)

try:
    total_accidents = len(kpi_df)
    fatal_accidents = len(kpi_df[kpi_df['Accident_Severity'] == 1])
    fatality_rate = (fatal_accidents / total_accidents * 100) if total_accidents > 0 else 0.0
    
    if 'Risk_Zone' in kpi_df.columns and 'Cluster_ID' in kpi_df.columns:
        high_risk_routes = len(kpi_df[kpi_df['Risk_Zone'] == 'HIGH RISK']['Cluster_ID'].unique())
    else:
        high_risk_routes = 0
except Exception as e:
    total_accidents = 0
    fatality_rate = 0.0
    high_risk_routes = 0

with kpi_col1:
    label_suffix = " (Selected Record)" if 'selected_accident_id' in st.session_state else " (Current Filter)"
    st.markdown(f"""
    <div class="glass-card">
        <div class="metric-label">Total Accidents{label_suffix}</div>
        <div class="metric-value neon-slate">{total_accidents}</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col2:
    st.markdown(f"""
    <div class="glass-card">
        <div class="metric-label">Fatality Rate{label_suffix}</div>
        <div class="metric-value neon-red">{fatality_rate:.2f}%</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col3:
    st.markdown(f"""
    <div class="glass-card">
        <div class="metric-label">High-Risk Route Segments{label_suffix}</div>
        <div class="metric-value neon-yellow">{high_risk_routes}</div>
    </div>
    """, unsafe_allow_html=True)

# --- PAGE 1: DIAGNOSTIC MAP ---
if page == "Diagnostic Map":
    # 2-Column layout: control panel on left, 2D Folium map on right
    control_col, map_col = st.columns([1, 2.5])
    
    with control_col:
        st.markdown("<div class='glass-card' style='height: 100%;'>", unsafe_allow_html=True)
        st.markdown("### Diagnostic Control Panel")
        
        # 1. Severity Filter
        severity_labels = {1: "Fatal", 2: "Severe", 3: "Slight"}
        st.multiselect(
            "Accident Severity Filter",
            options=[1, 2, 3],
            default=default_sevs,
            format_func=lambda x: f"Class {x} - {severity_labels[x]}",
            key='sev_filter'
        )
        
        # 2. Time of Day Slider
        st.slider("Time of Day (24h Range)", 0, 23, default_hours, key='hour_filter')
        
        # 3. Weather Conditions Filter
        weather_options = sorted(df_data['Weather_Conditions'].unique().tolist()) if not df_data.empty and 'Weather_Conditions' in df_data.columns else []
        st.multiselect("Weather Conditions Profiles", weather_options, default=default_weather, key='weather_filter')
        
        # 4. Road Surface Conditions Filter
        road_options = sorted(df_data['Road_Surface_Conditions'].unique().tolist()) if not df_data.empty and 'Road_Surface_Conditions' in df_data.columns else []
        st.multiselect("Road Surface Profiles", road_options, default=default_road, key='road_filter')
        
        st.markdown("</div>", unsafe_allow_html=True)
        
    with map_col:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### 2D Spatial Location Diagnostics (CartoDB Dark Matter)")
        
        # Region verification boundary check
        if not is_chennai:
            st.error("Data Region Mismatch: Please load Chennai-specific dataset.")
            
        if not filtered_df.empty and 'Latitude' in filtered_df.columns and 'Longitude' in filtered_df.columns:
            # Dynamic location centering as requested
            map_center = [filtered_df['Latitude'].mean(), filtered_df['Longitude'].mean()]
            
            # Initialize Folium Map
            m = folium.Map(location=map_center, zoom_start=12, tiles="CartoDB dark_matter")
            
            # Render markers safely up to 500 rows for high-performance mapping
            map_records = filtered_df.head(500)
            for idx, row in map_records.iterrows():
                sev_color = {1: "#ff3e3e", 2: "#FFD700", 3: "#8892B0"}.get(row['Accident_Severity'], "#8892B0")
                
                tooltip_html = (
                    f"Index: {row['Accident_Index']}<br/>"
                    f"Severity: {severity_labels.get(row['Accident_Severity'], 'Unknown')}<br/>"
                    f"Speed Limit: {row['Speed_limit']} MPH"
                )
                
                folium.CircleMarker(
                    location=[row['Latitude'], row['Longitude']],
                    radius=6,
                    color=sev_color,
                    fill=True,
                    fill_color=sev_color,
                    fill_opacity=0.75,
                    tooltip=tooltip_html,
                    popup=f"Accident ID: {row['Accident_Index']}"
                ).add_to(m)
                
            # Render Folium Map & Capture Click Output
            map_output = st_folium(m, key="folium_map", width="100%", height=500)
            
            # Click-to-Diagnose coordinate intercepts
            if map_output and map_output.get("last_object_clicked"):
                clicked_coords = map_output["last_object_clicked"]
                clat = clicked_coords["lat"]
                clon = clicked_coords["lng"]
                
                # Retrieve closest record by coordinate matching (tolerance range 0.0001)
                match = filtered_df[
                    ((filtered_df['Latitude'] - clat).abs() < 0.0001) & 
                    ((filtered_df['Longitude'] - clon).abs() < 0.0001)
                ]
                if not match.empty:
                    clicked_id = match.iloc[0]['Accident_Index']
                    if st.session_state.get('selected_accident_id') != clicked_id:
                        st.session_state['selected_accident_id'] = clicked_id
                        st.rerun()
        else:
            st.info("No matching records found. Please adjust the filters in the control panel.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    # --- SECONDARY CHARTS (Updates based on Global vs Local selection) ---
    st.markdown("---")
    if 'selected_accident_id' in st.session_state:
        st.markdown(f"### 📊 Local Diagnostics for Accident ID: `{st.session_state['selected_accident_id']}`")
    else:
        st.markdown("### 📊 Global Diagnostics Overview")
        
    chart_col1, chart_col2, chart_col3 = st.columns(3)
    
    with chart_col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("##### Accident Severity Profile")
        if not secondary_df.empty:
            sev_counts = secondary_df['Accident_Severity'].value_counts().reset_index()
            sev_counts.columns = ['Severity', 'Count']
            sev_counts['Label'] = sev_counts['Severity'].map(severity_labels)
            fig_sev = px.pie(
                sev_counts,
                names='Label',
                values='Count',
                color_discrete_sequence=['#ff3e3e', '#FFD700', '#8892B0']
            )
            fig_sev.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0', family='Outfit'),
                margin=dict(l=10, r=10, t=10, b=10),
                legend=dict(orientation="h", y=-0.1, x=0.5, xanchor="center")
            )
            st.plotly_chart(fig_sev, use_container_width=True)
        else:
            st.warning("No accident data available for the selected diagnostic criteria.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with chart_col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("##### Driver Age Distribution")
        if not secondary_df.empty and 'Age_of_Driver' in secondary_df.columns:
            fig_age = px.histogram(secondary_df, x='Age_of_Driver', nbins=15, color_discrete_sequence=['#FFD700'])
            fig_age.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0', family='Outfit'),
                xaxis=dict(showgrid=False),
                yaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(fig_age, use_container_width=True)
        else:
            st.warning("No accident data available for the selected diagnostic criteria.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with chart_col3:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("##### Temporal Diagnostic Distribution")
        if not secondary_df.empty:
            hour_counts = secondary_df['Hour'].value_counts().sort_index().reset_index()
            hour_counts.columns = ['Hour', 'Count']
            fig_time = px.line(hour_counts, x='Hour', y='Count', markers=True, color_discrete_sequence=['#8892B0'])
            fig_time.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0', family='Outfit'),
                xaxis=dict(showgrid=False),
                yaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(fig_time, use_container_width=True)
        else:
            st.warning("No accident data available for the selected diagnostic criteria.")
        st.markdown("</div>", unsafe_allow_html=True)

# --- PAGE 2: DIAGNOSTIC SIMULATOR (Weighted Hazard Coefficient Engine) ---
elif page == "Diagnostic Simulator":
    st.markdown("<h2 class='neon-yellow'>Interactive Diagnostic Simulator</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #8892b0;'>Deterministic safety index estimation based on historical road hazards profiling</p>", unsafe_allow_html=True)
    
    sim_col1, sim_col2 = st.columns([1.2, 1])
    
    with sim_col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Environment Parameter Selector")
        
        # 1. Speed Limit
        speed_val = st.slider("Speed Limit (km/h)", 20, 120, 60, step=10)
        
        # 2. Weather Condition
        weather_options = {1: "Clear", 2: "Rain (1.5x multiplier)", 3: "Fog (1.8x multiplier)"}
        weather_val = st.selectbox("Weather Condition Profile", options=[1, 2, 3], format_func=lambda x: weather_options[x])
        
        # 3. Lighting Condition
        light_options = {1: "Daytime", 2: "Nighttime (1.8x multiplier)", 3: "Dusk/Dawn (1.3x multiplier)"}
        light_val = st.selectbox("Lighting Profile", options=[1, 2, 3], format_func=lambda x: light_options[x])
        
        # 4. Junction Control
        junction_options = {1: "Signaled", 2: "Unsignaled Junction (2.0x multiplier)"}
        junction_val = st.selectbox("Junction Control Profile", options=[1, 2], format_func=lambda x: junction_options[x])
        
        # 5. Vehicle Type
        vehicle_options = {1: "Car", 2: "Two-Wheeler (1.5x multiplier)", 3: "Heavy Vehicle (1.8x multiplier)"}
        vehicle_val = st.selectbox("Vehicle Type Profile", options=[1, 2, 3], format_func=lambda x: vehicle_options[x])
        
        st.markdown("</div>", unsafe_allow_html=True)
        
    with sim_col2:
        st.markdown("<div class='glass-card' style='text-align: center;'>", unsafe_allow_html=True)
        st.markdown("### Weighted Hazard Risk Analysis")
        
        # Calculate Risk Score using deterministic formula
        risk_score = calculate_weighted_risk(speed_val, weather_val, light_val, junction_val, vehicle_val)
        
        # Display Risk Score Bold Metric
        st.metric(label="Weighted Risk Index", value=f"{risk_score:.1f} / 100")
        
        # Color-coded status alerts (Green < 30, Yellow 30-70, Red > 70)
        if risk_score < 30:
            status_color = "#00ff66"  # Green
            status_text = "LOW RISK ZONE - STABLE CONDITIONS"
        elif risk_score <= 70:
            status_color = "#ffb300"  # Yellow
            status_text = "MODERATE HAZARD WARNING"
        else:
            status_color = "#ff3e3e"  # Red
            status_text = "CRITICAL RISK SECTOR - HIGH HAZARD"
            
        st.markdown(f"""
        <div style="background-color: rgba(13, 30, 54, 0.8); border-left: 5px solid {status_color}; padding: 15px; border-radius: 4px; margin-top: 20px; text-align: left;">
            <h4 style="color: {status_color}; margin: 0 0 5px 0; font-size: 1.1rem; font-weight: bold;">{status_text}</h4>
            <p style="color: #e2e8f0; margin: 0; font-size: 0.9rem;">The current environmental parameters indicate a risk level of <b>{risk_score:.1f}%</b>.</p>
        </div>
        """, unsafe_allow_html=True)
            
        st.markdown("</div>", unsafe_allow_html=True)

# --- PAGE 3: HISTORICAL ANALYSIS ---
elif page == "Historical Analysis":
    st.markdown("<h2 class='neon-yellow'>Historical Distribution Diagnostics</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Temporal Heatmap (Hour of Day vs Severity)")
        if not df_data.empty:
            # Plotly Density Heatmap as requested
            fig_heatmap = px.density_heatmap(
                df_data,
                x='Accident_Severity',
                y='Hour',
                labels={'Accident_Severity': 'Accident Severity Class', 'Hour': 'Hour of Day'},
                color_continuous_scale=['#0A192F', '#8892B0', '#FFD700']
            )
            fig_heatmap.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0', family='Outfit'),
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=False, gridcolor='rgba(255,255,255,0.05)'),
                margin=dict(l=10, r=10, t=30, b=10)
            )
            st.plotly_chart(fig_heatmap, use_container_width=True)
        else:
            st.warning("No accident data available for the selected diagnostic criteria.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Road Surface vs Accident Severity Correlation Matrix")
        if not df_data.empty:
            # Crosstab Heatmap matrix representing correlations
            crosstab = pd.crosstab(df_data['Road_Surface_Conditions'], df_data['Accident_Severity'])
            
            fig_corr = px.imshow(
                crosstab,
                labels=dict(x="Accident Severity Class", y="Road Surface Profile", color="Accident Count"),
                color_continuous_scale=['#0A192F', '#8892B0', '#FFD700']
            )
            fig_corr.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0', family='Outfit'),
                margin=dict(l=10, r=10, t=30, b=10)
            )
            st.plotly_chart(fig_corr, use_container_width=True)
        else:
            st.warning("No accident data available for the selected diagnostic criteria.")
        st.markdown("</div>", unsafe_allow_html=True)

import streamlit as st
import pandas as pd
import plotly.express as px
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

# Apply custom dark command-center CSS overrides
utils.apply_custom_css()

# Load and process Tamil Nadu district accident dataset
try:
    df_raw = utils.load_and_process_data()
except Exception as e:
    st.error(f"Failed to ingest dataset: {e}")
    df_raw = pd.DataFrame()

# Retrieve selected district from global sidebar session state
selected_dist = st.session_state.get("selected_district", "All")

if df_raw.empty:
    st.warning("⚠️ No traffic diagnostic data available in the current context.")
else:
    # Filter data based on district selection
    if selected_dist != "All":
        df_filtered = df_raw[df_raw['district'] == selected_dist]
    else:
        df_filtered = df_raw

    # --- Header strip ---
    st.markdown(f"""
    <div style="background-color: #E91E63; padding: 12px; border-radius: 6px; text-align: center; margin-bottom: 20px;">
        <h2 style="color: #FFD700; margin: 0; font-family: 'Outfit', sans-serif; font-weight: 800;">TAMIL NADU CRASH DIAGNOSTICS</h2>
        <p style="color: #00FF66; margin: 0; font-size: 0.95rem; font-weight: 600;">ACTIVE DISTRICT: {selected_dist.upper()}</p>
    </div>
    """, unsafe_allow_html=True)

    # --- KPI Metric row ---
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
    
    try:
        total_accidents = int(df_filtered['total_accidents_2020'].sum() + df_filtered['total_accidents_2021'].sum())
        total_fatalities = int(df_filtered['fatal_accidents_2020'].sum() + df_filtered['fatal_accidents_2021'].sum())
        
        if not df_filtered.empty:
            most_prone = df_filtered.loc[df_filtered['total_accidents'].idxmax()]['district']
        else:
            most_prone = "N/A"
    except Exception:
        total_accidents = 0
        total_fatalities = 0
        most_prone = "Error"

    with kpi_col1:
        st.metric(label="Total Accidents", value=f"{total_accidents:,}")
    with kpi_col2:
        st.metric(label="Total Fatalities (2020+2021)", value=f"{total_fatalities:,}")
    with kpi_col3:
        st.metric(label="Most Accident-Prone District", value=most_prone)
    with kpi_col4:
        st.metric(label="Years Analyzed", value="2020 - 2021")

    st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)

    # --- Map Visualization (Interactive Mapbox) ---
    with st.container(border=True):
        st.markdown("<h5 style='margin-top:0px;'>🗺️ Tamil Nadu Hotspot Map Coordinates</h5>", unsafe_allow_html=True)
        try:
            fig_map = px.scatter_mapbox(
                df_filtered,
                lat="latitude",
                lon="longitude",
                color="total_accidents",
                size="total_accidents",
                color_continuous_scale="Reds",
                hover_name="district",
                hover_data=["fatal_accidents_2021", "total_accidents_2021"],
                zoom=6 if selected_dist == "All" else 10,
                mapbox_style="open-street-map",
                template="plotly_dark",
                height=350
            )
            fig_map.update_layout(
                margin=dict(l=0, r=0, t=0, b=0),
                paper_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_map, width='stretch')
        except Exception as e:
            st.warning(f"Map visualization unavailable in current view: {e}")

    # --- Analytical Grid (2x2 layout) ---
    st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
    grid_r1_c1, grid_r1_c2 = st.columns(2)
    grid_r2_c1, grid_r2_c2 = st.columns(2)

    # Chart 1: Rate of Deaths by Vehicle Type (2021)
    with grid_r1_c1:
        with st.container(border=True):
            st.markdown("<h5 style='margin-top:0px;'>🏍️ Rate of Deaths by Vehicle Type (2021)</h5>", unsafe_allow_html=True)
            try:
                vehicles = ['Two-Wheelers', 'Lorries', 'Buses', 'Cars/Jeeps', 'Others']
                deaths_21 = [
                    int(df_filtered['death_by_twowheelers_2021'].sum()),
                    int(df_filtered['death_by_lorries_2021'].sum()),
                    int(df_filtered['death_by_buses_2021'].sum()),
                    int(df_filtered['death_by_carsjeeps_2021'].sum()),
                    int(df_filtered['death_by_others_2021'].sum())
                ]
                df_deaths_vehicle = pd.DataFrame({'Vehicle': vehicles, 'Deaths': deaths_21})
                
                fig_vehicle = px.bar(
                    df_deaths_vehicle,
                    x='Deaths',
                    y='Vehicle',
                    orientation='h',
                    color='Deaths',
                    color_continuous_scale='Reds',
                    template='plotly_dark'
                )
                fig_vehicle.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    coloraxis_showscale=False,
                    margin=dict(l=10, r=10, t=10, b=10),
                    height=250,
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False)
                )
                st.plotly_chart(fig_vehicle, width='stretch')
            except Exception as e:
                st.write(f"Chart unavailable: {e}")

    # Chart 2: Fatal vs. Non-Fatal Accidents (2020 vs 2021)
    with grid_r1_c2:
        with st.container(border=True):
            st.markdown("<h5 style='margin-top:0px;'>📈 Fatal vs. Non-Fatal Accidents (2020 vs 2021)</h5>", unsafe_allow_html=True)
            try:
                acc_data = pd.DataFrame([
                    {'Year': '2020', 'Type': 'Fatal', 'Count': int(df_filtered['fatal_accidents_2020'].sum())},
                    {'Year': '2020', 'Type': 'Non-Fatal', 'Count': int(df_filtered['non_fatal_accidents_2020'].sum())},
                    {'Year': '2021', 'Type': 'Fatal', 'Count': int(df_filtered['fatal_accidents_2021'].sum())},
                    {'Year': '2021', 'Type': 'Non-Fatal', 'Count': int(df_filtered['non_fatal_accidents_2021'].sum())}
                ])
                
                fig_stacked = px.bar(
                    acc_data,
                    x='Year',
                    y='Count',
                    color='Type',
                    barmode='stack',
                    color_discrete_sequence=['#E91E63', '#00FF66'],
                    template='plotly_dark'
                )
                fig_stacked.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    margin=dict(l=10, r=10, t=10, b=10),
                    height=250,
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False)
                )
                st.plotly_chart(fig_stacked, width='stretch')
            except Exception as e:
                st.write(f"Chart unavailable: {e}")

    # Chart 3: Top 10 Districts by Total Accidents
    with grid_r2_c1:
        with st.container(border=True):
            st.markdown("<h5 style='margin-top:0px;'>🏆 Top Districts by Total Accidents</h5>", unsafe_allow_html=True)
            try:
                df_top = df_raw.nlargest(10, 'total_accidents').sort_values(by='total_accidents', ascending=True)
                fig_top = px.bar(
                    df_top,
                    x='total_accidents',
                    y='district',
                    orientation='h',
                    color_discrete_sequence=['#E91E63'],
                    template='plotly_dark'
                )
                fig_top.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    margin=dict(l=10, r=10, t=10, b=10),
                    height=250,
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False)
                )
                st.plotly_chart(fig_top, width='stretch')
            except Exception as e:
                st.write(f"Chart unavailable: {e}")

    # Chart 4: Raw Statistics Data Table
    with grid_r2_c2:
        with st.container(border=True):
            st.markdown("<h5 style='margin-top:0px;'>📋 Raw District Statistics Summary</h5>", unsafe_allow_html=True)
            try:
                df_table = df_filtered[['district', 'total_accidents_2020', 'total_accidents_2021', 'fatal_accidents_2021']].copy()
                df_table.columns = ['District', 'Accidents (2020)', 'Accidents (2021)', 'Fatalities (2021)']
                st.dataframe(
                    df_table,
                    hide_index=True,
                    use_container_width=True
                )
            except Exception as e:
                st.write(f"Table unavailable: {e}")

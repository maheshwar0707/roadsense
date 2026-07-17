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

# Retrieve selected state from global sidebar session state
selected_state = st.session_state.get("selected_state", "Tamil Nadu")

# Dynamically populate district list based on selected state
if selected_state == "Tamil Nadu":
    try:
        df_raw = utils.load_data()
        district_list = ["All"] + sorted(df_raw['district'].unique().tolist())
    except Exception:
        district_list = ["All"]
else:
    district_list = ["No Data Available"]

# Initialize selected district inside main body scope
if "selected_district" not in st.session_state:
    st.session_state.selected_district = district_list[0]
elif st.session_state.selected_district not in district_list:
    st.session_state.selected_district = district_list[0]

# --- Dynamic Page Heading Banner (Red background, bold, high-contrast) ---
st.markdown(f"""
<div style="background-color: #FF4B4B; padding: 16px; border-radius: 8px; text-align: center; margin-bottom: 20px;">
    <h1 style="color: #0A192F; margin: 0; font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 2.3rem; letter-spacing: 2px;">{selected_state.upper()} ROADSENSE</h1>
    <p style="color: #e2e8f0; margin: 0; font-size: 1.1rem; font-weight: 600; letter-spacing: 1px;">TRAFFIC DIAGNOSTIC COMMAND CENTER</p>
</div>
""", unsafe_allow_html=True)

# Main Body Container for District Selector
with st.container():
    selected_district = st.selectbox(
        "Filter Dashboard View by District/Municipality",
        options=district_list,
        index=district_list.index(st.session_state.selected_district) if st.session_state.selected_district in district_list else 0,
        key="selected_district"
    )

st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)

# Fetch filtered dataset from utils logic
df_filtered = utils.get_filtered_data(selected_district)

# Handle cases when data is not available
if selected_district == "No Data Available" or df_filtered.empty:
    st.info("Limited dataset available for this selection.")
else:
    # --- KPI Metric row ---
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
    
    try:
        total_accidents = int(df_filtered['total_accidents_2020'].sum() + df_filtered['total_accidents_2021'].sum())
        total_fatalities = int(df_filtered['fatal_accidents_2020'].sum() + df_filtered['2021_fatal'].sum())
    except Exception:
        total_accidents = 0
        total_fatalities = 0

    with kpi_col1:
        st.metric(label="Total Accidents", value=f"{total_accidents:,}")
    with kpi_col2:
        st.metric(label="Total Fatalities", value=f"{total_fatalities:,}")
    with kpi_col3:
        st.metric(label="Years Analyzed", value="2020 - 2021")
    with kpi_col4:
        st.metric(label="Active District", value=selected_district)

    st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)

    # --- Map Visualization (Interactive Mapbox) ---
    with st.container():
        st.markdown("### ⚿ REGION HOTSPOT GEOLOCATION", unsafe_allow_html=True)
        try:
            fig_map = px.scatter_mapbox(
                df_filtered,
                lat="latitude",
                lon="longitude",
                color="total_accidents",
                size="total_accidents",
                color_continuous_scale="Reds",
                hover_name="district",
                hover_data=["2021_fatal", "total_accidents_2021"],
                zoom=6 if selected_district == "All" else 9,
                mapbox_style="open-street-map",
                template="plotly_dark",
                height=350
            )
            fig_map.update_layout(
                margin=dict(l=0, r=0, t=0, b=0),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                coloraxis_showscale=False
            )
            st.plotly_chart(fig_map, use_container_width=True, config={'displayModeBar': False})
        except Exception as e:
            st.warning(f"Map visualization unavailable in current view: {e}")

    # --- Analytical Grid (2x2 layout) ---
    st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)
    grid_r1_c1, grid_r1_c2 = st.columns(2)
    grid_r2_c1, grid_r2_c2 = st.columns(2)

    # Chart 1: Rate of Deaths by Vehicle Type (Horizontal bar, transparent background)
    with grid_r1_c1:
        with st.container():
            st.markdown("### ◈ TECHNICAL RISK DISTRIBUTION", unsafe_allow_html=True)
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
                    text_auto=True,
                    template='plotly_dark'
                )
                fig_vehicle.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    coloraxis_showscale=False,
                    margin=dict(l=10, r=10, t=20, b=10),
                    height=250,
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False)
                )
                st.plotly_chart(fig_vehicle, use_container_width=True, config={'displayModeBar': False})
            except Exception as e:
                st.write(f"Chart unavailable: {e}")

    # Chart 2: Fatal vs. Non-Fatal Accidents Trend (Stacked Area chart)
    with grid_r1_c2:
        with st.container():
            st.markdown("### ⮎ ACCIDENT SEVERITY DYNAMICS", unsafe_allow_html=True)
            try:
                acc_data = pd.DataFrame([
                    {'Year': '2020', 'Type': 'Fatal', 'Count': int(df_filtered['fatal_accidents_2020'].sum())},
                    {'Year': '2020', 'Type': 'Non-Fatal', 'Count': int(df_filtered['non_fatal_accidents_2020'].sum())},
                    {'Year': '2021', 'Type': 'Fatal', 'Count': int(df_filtered['2021_fatal'].sum())},
                    {'Year': '2021', 'Type': 'Non-Fatal', 'Count': int(df_filtered['non_fatal_accidents_2021'].sum())}
                ])
                
                fig_stacked = px.area(
                    acc_data,
                    x='Year',
                    y='Count',
                    color='Type',
                    color_discrete_sequence=['#FF4B4B', '#FF8D8D'],
                    template='plotly_dark'
                )
                fig_stacked.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    margin=dict(l=10, r=10, t=20, b=10),
                    height=250,
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False)
                )
                st.plotly_chart(fig_stacked, use_container_width=True, config={'displayModeBar': False})
            except Exception as e:
                st.write(f"Chart unavailable: {e}")

    # Chart 3: Top Districts by Total Accidents (Horizontal bars, clean layout)
    with grid_r2_c1:
        with st.container():
            st.markdown("### 📊 TOP DISTRICTS BY TOTAL ACCIDENTS", unsafe_allow_html=True)
            try:
                # Top districts of the loaded dataset
                df_raw_all = utils.load_data()
                df_top = df_raw_all.nlargest(10, 'total_accidents').sort_values(by='total_accidents', ascending=True)
                
                fig_top = px.bar(
                    df_top,
                    x='total_accidents',
                    y='district',
                    orientation='h',
                    color='total_accidents',
                    color_continuous_scale='Reds',
                    text_auto=True,
                    template='plotly_dark'
                )
                fig_top.update_traces(
                    textposition='outside'
                )
                fig_top.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    coloraxis_showscale=False,
                    margin=dict(l=10, r=20, t=20, b=10),
                    height=250,
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False)
                )
                st.plotly_chart(fig_top, use_container_width=True, config={'displayModeBar': False})
            except Exception as e:
                st.write(f"Chart unavailable: {e}")

    # Chart 4: Raw Historical Statistics Summary (Table)
    with grid_r2_c2:
        with st.container():
            st.markdown("### ◳ RAW HISTORICAL STATISTICS SUMMARY", unsafe_allow_html=True)
            try:
                df_table = df_filtered[['district', 'total_accidents_2020', 'total_accidents_2021', '2021_fatal']].copy()
                df_table.columns = ['District', 'Accidents (2020)', 'Accidents (2021)', 'Fatalities (2021)']
                st.dataframe(
                    df_table,
                    hide_index=True,
                    use_container_width=True
                )
            except Exception as e:
                st.write(f"Table unavailable: {e}")

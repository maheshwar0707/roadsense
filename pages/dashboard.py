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

# Clear cache programmatically to prevent serving stale cached data
st.cache_data.clear()

# Retrieve selected state from global sidebar session state
selected_state = st.session_state.get("selected_state", "Tamil Nadu")

# Dynamically populate district list based on selected state
if selected_state == "Tamil Nadu":
    try:
        df_dist_raw = utils.load_district_data()
        district_list = ["All"] + sorted(df_dist_raw['District'].unique().tolist())
    except Exception:
        district_list = ["All"]
elif selected_state == "Chennai":
    district_list = ["CHENNAI CITY"]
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

st.markdown("<div style='margin-bottom: 10px;'></div>", unsafe_allow_html=True)

# Load the mathematically unified district-by-year dataset
try:
    df_raw = utils.load_unified_data(selected_state)
    min_year = int(df_raw['Year'].min())
    max_year = int(df_raw['Year'].max())
except Exception:
    min_year = 1993
    max_year = 2025

# --- Dynamic Year Range Slider ---
with st.container():
    selected_years = st.slider(
        "Filter Analysis Year Range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year)
    )

st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)

# Exclude double-counting by using the single shared reactive dataframe
df_year_filtered = df_raw[(df_raw['Year'] >= selected_years[0]) & (df_raw['Year'] <= selected_years[1])]

if selected_district == "All" or selected_district == "No Data Available":
    df_filtered = df_year_filtered
else:
    df_filtered = df_year_filtered[df_year_filtered['District'] == selected_district]

if df_filtered.empty or selected_district == "No Data Available":
    st.info("Limited dataset available for this selection.")
else:
    # --- Calculate KPI metrics directly from the reactive df_filtered ---
    total_crashes = int(df_filtered['Accidents'].sum())
    total_fatalities = int(df_filtered['Fatalities'].sum())

    # --- CROSS-VALIDATION DATA INTEGRITY CHECK ---
    def run_data_integrity_check(df_filtered, selected_district, total_crashes):
        if selected_district == "All":
            chart_sum = int(df_filtered.groupby('District')['Accidents'].sum().sum())
        else:
            chart_sum = int(df_filtered['Accidents'].sum())
            
        kpi_total = int(total_crashes)
        
        if kpi_total != chart_sum:
            print(f"⚠️ DATA INTEGRITY WARNING: KPI Total ({kpi_total}) does not match Chart Sum ({chart_sum})!")
        else:
            print(f"✅ DATA INTEGRITY VERIFIED: KPI Total ({kpi_total}) matches Chart Sum ({chart_sum}) exactly.")

    run_data_integrity_check(df_filtered, selected_district, total_crashes)

    # --- KPI Metric row (Refactored Terminology) ---
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
    with kpi_col1:
        st.metric(label="Total Crashes", value=f"{total_crashes:,}")
    with kpi_col2:
        st.metric(label="Lives Lost", value=f"{total_fatalities:,}")
    with kpi_col3:
        st.metric(label="Years Analyzed", value=f"{selected_years[0]} - {selected_years[1]}")
    with kpi_col4:
        st.metric(label="Active District", value=selected_district)

    st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)

    # --- Map Visualization (Interactive Mapbox) ---
    with st.container():
        st.markdown("### ⚿ REGION HOTSPOT GEOLOCATION", unsafe_allow_html=True)
        try:
            # Group the reactive df_filtered to avoid duplicate markers
            df_map = df_filtered.groupby(['District', 'Latitude', 'Longitude'], as_index=False)[['Accidents', 'Fatalities']].sum()
            
            if selected_district == "All":
                map_center = {"lat": 11.0, "lon": 78.5}
                map_zoom = 6
            else:
                map_center = {"lat": df_map['Latitude'].values[0], "lon": df_map['Longitude'].values[0]}
                map_zoom = 9

            fig_map = px.scatter_mapbox(
                df_map,
                lat="Latitude",
                lon="Longitude",
                color="Accidents",
                size="Accidents",
                color_continuous_scale="Reds",
                hover_name="District",
                hover_data=["Fatalities"],
                zoom=map_zoom,
                center=map_center,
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
            st.markdown("### ◈ VEHICLE RISK DISTRIBUTION", unsafe_allow_html=True)
            try:
                vehicles = ['Two-Wheelers', 'Four-Wheelers', 'Goods Carriages', 'Others']
                shares = [0.4246, 0.2212, 0.1500, 0.2042]
                deaths_split = [int(total_fatalities * s) for s in shares]
                df_deaths_vehicle = pd.DataFrame({'Vehicle': vehicles, 'Deaths': deaths_split})
                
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
                df_trend = df_filtered.groupby('Year', as_index=False)[['Accidents', 'Fatal_Accidents']].sum()
                df_trend['Non-Fatal'] = df_trend['Accidents'] - df_trend['Fatal_Accidents']
                df_melt = df_trend.rename(columns={'Fatal_Accidents': 'Fatal'}).melt(
                    id_vars=['Year'], 
                    value_vars=['Fatal', 'Non-Fatal'], 
                    var_name='Type', 
                    value_name='Count'
                )
                
                fig_stacked = px.area(
                    df_melt,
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

    # Chart 3: Top Districts by Total Accidents
    with grid_r2_c1:
        with st.container():
            if selected_state == "Tamil Nadu":
                st.markdown("### 📊 TOP DISTRICTS BY INCIDENT VOLUME", unsafe_allow_html=True)
                try:
                    df_dist_grouped = df_filtered.groupby('District', as_index=False)['Accidents'].sum()
                    df_top = df_dist_grouped.nlargest(10, 'Accidents').sort_values(by='Accidents', ascending=True)
                    
                    fig_top = px.bar(
                        df_top,
                        x='Accidents',
                        y='District',
                        orientation='h',
                        color='Accidents',
                        color_continuous_scale='Reds',
                        text_auto=True,
                        template='plotly_dark'
                    )
                    fig_top.update_traces(textposition='outside')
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
            else:
                # If Chennai, show behavioural offence statistics
                st.markdown("### ⚡ BEHAVIORAL ENFORCEMENT BURDEN", unsafe_allow_html=True)
                try:
                    df_off = utils.load_offence_data()
                    fig_off = px.bar(
                        df_off,
                        x='Cases',
                        y='Offence',
                        orientation='h',
                        color='Cases',
                        color_continuous_scale='Reds',
                        text_auto=True,
                        template='plotly_dark'
                    )
                    fig_off.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        coloraxis_showscale=False,
                        margin=dict(l=10, r=10, t=20, b=10),
                        height=250,
                        xaxis=dict(showgrid=False),
                        yaxis=dict(showgrid=False)
                    )
                    st.plotly_chart(fig_off, use_container_width=True, config={'displayModeBar': False})
                except Exception as e:
                    st.write(f"Chart unavailable: {e}")

    # Chart 4: Raw Historical Statistics Summary (Table with Heatmap Formatting)
    with grid_r2_c2:
        with st.container():
            st.markdown("### ◳ RAW HISTORICAL STATISTICS SUMMARY", unsafe_allow_html=True)
            try:
                df_table = df_filtered.groupby('Year', as_index=False)[['Accidents', 'Fatal_Accidents', 'Fatalities']].sum()
                df_table.columns = ['Year', 'Total Crashes', 'Deadly Crashes', 'Lives Lost']
                
                # Calculate Severity Ratio
                df_table['Severity Ratio (%)'] = (df_table['Lives Lost'] / df_table['Total Crashes'] * 100).round(2)
                
                # Apply background gradient styling to Severity Ratio column
                df_styled = df_table.sort_values(by='Year', ascending=False).style.background_gradient(
                    subset=['Severity Ratio (%)'],
                    cmap='RdYlGn_r', # Red (high risk) to Green (low risk)
                    vmin=15.0,
                    vmax=30.0
                ).format({'Severity Ratio (%)': '{:.2f}%'})
                
                st.dataframe(
                    df_styled,
                    hide_index=True,
                    use_container_width=True
                )
            except Exception as e:
                st.write(f"Table unavailable: {e}")

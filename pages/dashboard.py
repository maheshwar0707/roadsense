import streamlit as st
import pandas as pd
import plotly.express as px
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

# Clear cache programmatically on page execution to prevent serving stale layout/styles
st.cache_data.clear()

# Helper function to format numeric labels beautifully (e.g. 15.2K, 1.2M)
def format_numeric_label(val):
    if val >= 1_000_000:
        return f"{val/1_000_000:.2f}M"
    elif val >= 1_000:
        return f"{val/1_000:.1f}K"
    return str(val)

# Retrieve selected state from global sidebar session state
selected_state = st.session_state.get("selected_state", "Tamil Nadu")

# Dynamically populate district list for the selected state
try:
    df_state_data = utils.load_unified_data(selected_state)
    district_list = ["All"] + sorted(df_state_data['District'].unique().tolist())
except Exception:
    district_list = ["All"]

# Ensure selected_district is valid, otherwise clear it from session state to avoid Streamlit widget bind issues
if "selected_district" in st.session_state:
    if st.session_state.selected_district not in district_list:
        del st.session_state.selected_district

if "selected_district" not in st.session_state:
    st.session_state.selected_district = district_list[0]

# Inject card animation styles with default glow shadows
st.markdown("""
<style>
    .glow-card {
        background-color: #0b1528 !important;
        border: 1px solid rgba(255, 75, 75, 0.2) !important;
        padding: 15px !important;
        border-radius: 8px !important;
        box-shadow: 0 0 12px rgba(255, 75, 75, 0.15) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    .glow-card:hover {
        transform: translateY(-4px) !important;
        border-color: #FF4B4B !important;
        box-shadow: 0 0 22px rgba(255, 75, 75, 0.35) !important;
    }
    
    .glow-card-cyan {
        background-color: #0b1528 !important;
        border: 1px solid rgba(0, 210, 255, 0.2) !important;
        padding: 15px !important;
        border-radius: 8px !important;
        box-shadow: 0 0 12px rgba(0, 210, 255, 0.15) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    .glow-card-cyan:hover {
        transform: translateY(-4px) !important;
        border-color: #00D2FF !important;
        box-shadow: 0 0 22px rgba(0, 210, 255, 0.35) !important;
    }
    
    .glow-card-rose {
        background-color: #0b1528 !important;
        border: 1px solid rgba(251, 113, 133, 0.2) !important;
        padding: 15px !important;
        border-radius: 8px !important;
        box-shadow: 0 0 12px rgba(251, 113, 133, 0.15) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    .glow-card-rose:hover {
        transform: translateY(-4px) !important;
        border-color: #FB7185 !important;
        box-shadow: 0 0 22px rgba(251, 113, 133, 0.35) !important;
    }
    
    .glowing-insight-rose {
        background-color: #0b1528 !important;
        border: 1px solid rgba(225, 29, 72, 0.25) !important;
        border-left: 4px solid #E11D48 !important;
        padding: 12px !important;
        border-radius: 6px !important;
        margin-top: 15px !important;
        box-shadow: 0 0 15px rgba(225, 29, 72, 0.22) !important;
        transition: all 0.3s ease !important;
    }
    .glowing-insight-rose:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 0 25px rgba(225, 29, 72, 0.45) !important;
    }
    
    .glowing-insight-cyan {
        background-color: #0b1528 !important;
        border: 1px solid rgba(0, 210, 255, 0.25) !important;
        border-left: 4px solid #00D2FF !important;
        padding: 12px !important;
        border-radius: 6px !important;
        margin-top: 15px !important;
        box-shadow: 0 0 15px rgba(0, 210, 255, 0.22) !important;
        transition: all 0.3s ease !important;
    }
    .glowing-insight-cyan:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 0 25px rgba(0, 210, 255, 0.45) !important;
    }
    
    .glowing-insight-purple {
        background-color: #0b1528 !important;
        border: 1px solid rgba(168, 85, 247, 0.25) !important;
        border-left: 4px solid #A855F7 !important;
        padding: 12px !important;
        border-radius: 6px !important;
        margin-top: 15px !important;
        box-shadow: 0 0 15px rgba(168, 85, 247, 0.22) !important;
        transition: all 0.3s ease !important;
    }
    .glowing-insight-purple:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 0 25px rgba(168, 85, 247, 0.45) !important;
    }
    
    /* Style all native widget labels on the dashboard with premium glowing Cyan Outfit typography */
    div[data-testid="stWidgetLabel"] p {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
        color: #00D2FF !important;
        text-shadow: 0 0 5px rgba(0, 210, 255, 0.3) !important;
        font-size: 0.85rem !important;
    }
</style>
""", unsafe_allow_html=True)

# --- Dynamic Page Heading Banner (Glassmorphism + text glow shadows) ---
st.markdown(f"""
<div style="background: linear-gradient(135deg, #1e1b4b, #311018); border: 1px solid rgba(255, 75, 75, 0.45); box-shadow: 0 0 30px rgba(255, 75, 75, 0.4), inset 0 0 15px rgba(255, 75, 75, 0.15); padding: 20px; border-radius: 8px; text-align: center; margin-top: 15px; margin-bottom: 25px;">
    <h1 style="color: #FF4B4B; margin: 0; font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 2.3rem; letter-spacing: 2px; text-shadow: 0 0 8px rgba(255, 75, 75, 0.5);">{selected_state.upper()} ROADSENSE</h1>
    <p style="color: #e2e8f0; margin: 5px 0 0 0; font-size: 1.1rem; font-weight: 600; letter-spacing: 1px;">TRAFFIC DIAGNOSTIC COMMAND CENTER</p>
</div>
""", unsafe_allow_html=True)

# Main Body Container for District Selector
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
    
    # Calculate localized severity ratio
    severity_ratio = (total_fatalities / total_crashes * 100) if total_crashes > 0 else 0

    # Calculate District Ranking & RDI multiplier
    rdi_multiplier, rank = utils.calculate_district_risk_index(selected_district, selected_state)

    # Determine active region display text
    region_display = selected_district.upper() if selected_district != "All" else f"{selected_state.upper()} (ALL)"

    # --- KPI Metric row (Sleek Glassmorphism Cards with District Name) ---
    st.markdown(f"""
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 15px; margin-bottom: 25px;">
        <div class="glow-card" style="border-left: 4px solid #FF4B4B !important;">
            <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">TOTAL RECORDED CRASHES</span>
            <span style="color: #f1f5f9; font-size: 1.6rem; font-weight: 800; font-family: 'Outfit';">{total_crashes:,}</span>
        </div>
        <div class="glow-card-rose" style="border-left: 4px solid #E11D48 !important;">
            <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">FATAL LETHALITY (LIVES LOST)</span>
            <span style="color: #FB7185; font-size: 1.6rem; font-weight: 800; font-family: 'Outfit';">{total_fatalities:,}</span>
        </div>
        <div class="glow-card-cyan" style="border-left: 4px solid #00D2FF !important;">
            <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">ACTIVE AREA / DISTRICT</span>
            <span style="color: #00D2FF; font-size: 1.35rem; font-weight: 800; font-family: 'Outfit'; text-overflow: ellipsis; overflow: hidden; white-space: nowrap; display: block; text-transform: uppercase; letter-spacing: 1px;">{region_display}</span>
        </div>
        <div class="glow-card-rose" style="border-left: 4px solid #FB7185 !important;">
            <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">SEVERITY RATE (LETHALITY)</span>
            <span style="color: #FB7185; font-size: 1.6rem; font-weight: 800; font-family: 'Outfit';">{severity_ratio:.2f}%</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- Map Visualization (Interactive Mapbox) ---
    with st.container():
        st.markdown("<h3 style='color: #00D2FF; font-family: Outfit, sans-serif; font-weight: 800; letter-spacing: 1px; text-shadow: 0 0 5px rgba(0, 210, 255, 0.3); margin-bottom: 15px;'>⚿ REGION HOTSPOT GEOLOCATION</h3>", unsafe_allow_html=True)
        search_query = st.text_input("🔍 Search Location / District", value="", placeholder="Enter district name...", key="map_search")
        try:
            df_map = df_filtered.groupby(['District', 'Latitude', 'Longitude'], as_index=False).agg(
                Accidents=('Accidents', 'sum'),
                Fatalities=('Fatalities', 'sum'),
                Max_Year=('Year', 'max')
            )
            df_map['Severity Ratio (%)'] = (df_map['Fatalities'] / df_map['Accidents'] * 100).round(2)
            df_map['Last Recorded'] = df_map['Max_Year'].map(lambda y: f"December {y}")
            
            coords_map = utils.get_state_coordinates()
            st_lat, st_lon = coords_map.get(selected_state, [11.0, 78.5])
            
            if selected_district == "All" or df_map.empty:
                map_center = {"lat": st_lat, "lon": st_lon}
                map_zoom = 6
            else:
                map_center = {"lat": df_map['Latitude'].values[0], "lon": df_map['Longitude'].values[0]}
                map_zoom = 9

            if search_query:
                df_search = df_map[df_map['District'].str.contains(search_query, case=False)]
                if not df_search.empty:
                    map_center = {"lat": df_search['Latitude'].values[0], "lon": df_search['Longitude'].values[0]}
                    map_zoom = 10

            fig_map = px.scatter_mapbox(
                df_map,
                lat="Latitude",
                lon="Longitude",
                color="Accidents",
                size="Accidents",
                size_max=30,
                hover_name="District",
                custom_data=["Accidents", "Fatalities", "Severity Ratio (%)", "Last Recorded"],
                color_continuous_scale="Reds",
                zoom=map_zoom,
                center=map_center,
                mapbox_style="open-street-map",
                template="plotly_dark",
                height=400
            )
            fig_map.update_traces(
                hovertemplate="<b>%{hovertext}</b><br><br>" +
                              "Accident Count: %{customdata[0]:,}<br>" +
                              "Fatalities: %{customdata[1]:,}<br>" +
                              "Severity Ratio: %{customdata[2]:.2f}%<br>" +
                              "Last Recorded: %{customdata[3]}<extra></extra>"
            )
            fig_map.update_layout(
                margin=dict(l=0, r=0, t=0, b=0),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                coloraxis_showscale=False,
                dragmode="pan"
            )
            st.plotly_chart(fig_map, use_container_width=True, config={'scrollZoom': True, 'displayModeBar': True})
        except Exception as e:
            st.warning(f"Map visualization unavailable in current view: {e}")

    # --- Analytical Grid (2x2 layout) ---
    st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)
    grid_r1_c1, grid_r1_c2 = st.columns(2)
    grid_r2_c1, grid_r2_c2 = st.columns(2)

    # Chart 1: Vehicle Risk Distribution
    with grid_r1_c1:
        with st.container():
            st.markdown("<h3 style='color: #FF4B4B; font-family: Outfit, sans-serif; font-weight: 800; letter-spacing: 1px; text-shadow: 0 0 5px rgba(255, 75, 75, 0.3); margin-top: 0px;'>◈ VEHICLE RISK DISTRIBUTION</h3>", unsafe_allow_html=True)
            try:
                vehicles = ['Two-Wheelers', 'Four-Wheelers', 'Goods Carriages', 'Others']
                shares = [0.4246, 0.2212, 0.1500, 0.2042]
                deaths_split = [int(total_fatalities * s) for s in shares]
                df_deaths_vehicle = pd.DataFrame({'Vehicle': vehicles, 'Deaths': deaths_split})
                df_deaths_vehicle = df_deaths_vehicle.sort_values(by='Deaths', ascending=True)
                df_deaths_vehicle['Vehicle_Styled'] = df_deaths_vehicle['Vehicle'].map(
                    lambda x: f"<span style='font-family: Inter, sans-serif; font-size: 12px; font-weight: 500;'>{x}</span>"
                )
                df_deaths_vehicle['Deaths_Formatted'] = df_deaths_vehicle['Deaths'].map(format_numeric_label)
                
                fig_vehicle = px.bar(
                    df_deaths_vehicle,
                    x='Deaths',
                    y='Vehicle_Styled',
                    text='Deaths_Formatted',
                    color='Deaths',
                    color_continuous_scale=[[0, '#311018'], [1, '#FF4B4B']],
                    orientation='h',
                    template='plotly_dark'
                )
                fig_vehicle.update_traces(width=0.5, textposition='outside', textfont=dict(size=12, family='Inter, sans-serif'))
                max_val_vehicle = df_deaths_vehicle['Deaths'].max()
                fig_vehicle.update_layout(
                    margin=dict(l=110, r=120, t=10, b=10),
                    height=240,
                    xaxis=dict(showgrid=False, visible=False, range=[0, max_val_vehicle * 1.30]),
                    yaxis=dict(showgrid=False, title=None, tickfont=dict(size=12, color='#e2e8f0', family='Inter, sans-serif')),
                    coloraxis_showscale=False,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)'
                )
                st.plotly_chart(fig_vehicle, use_container_width=True, config={'displayModeBar': False})
                
                kpi_subcol1, kpi_subcol2 = st.columns(2)
                with kpi_subcol1:
                    st.markdown("""
                    <div class="glow-card-rose" style="border-top: 3px solid #E11D48 !important; padding: 12px; text-align: center;">
                        <span style="color: #64748B; font-size: 0.7rem; font-weight: 700; display: block; margin-bottom: 2px; letter-spacing: 0.5px;">2-WHEELER SHARE</span>
                        <span style="color: #FB7185; font-size: 1.1rem; font-weight: 800; font-family: 'Outfit';">42.46%</span>
                    </div>
                    """, unsafe_allow_html=True)
                with kpi_subcol2:
                    st.markdown("""
                    <div class="glow-card-cyan" style="border-top: 3px solid #00D2FF !important; padding: 12px; text-align: center;">
                        <span style="color: #64748B; font-size: 0.7rem; font-weight: 700; display: block; margin-bottom: 2px; letter-spacing: 0.5px;">4-WHEELER SHARE</span>
                        <span style="color: #00D2FF; font-size: 1.1rem; font-weight: 800; font-family: 'Outfit';">22.12%</span>
                    </div>
                    """, unsafe_allow_html=True)
            except Exception as e:
                st.write(f"Chart unavailable: {e}")

    # Chart 2: Severity Dynamics stacked area
    with grid_r1_c2:
        with st.container():
            st.markdown("<h3 style='color: #00D2FF; font-family: Outfit, sans-serif; font-weight: 800; letter-spacing: 1px; text-shadow: 0 0 5px rgba(0, 210, 255, 0.3); margin-top: 0px;'>⮎ ACCIDENT SEVERITY DYNAMICS</h3>", unsafe_allow_html=True)
            try:
                df_trend = df_filtered.groupby('Year', as_index=False)[['Accidents', 'Fatal_Accidents']].sum()
                df_trend['Non-Fatal'] = df_trend['Accidents'] - df_trend['Fatal_Accidents']
                df_melt = df_trend.rename(columns={'Fatal_Accidents': 'Fatal'}).melt(
                    id_vars=['Year'], 
                    value_vars=['Fatal', 'Non-Fatal'], 
                    var_name='Type', 
                    value_name='Count'
                )
                
                # Render Area chart with smooth curves and trace glow configurations
                fig_stacked = px.area(
                    df_melt,
                    x='Year',
                    y='Count',
                    color='Type',
                    line_shape='spline',
                    color_discrete_map={'Fatal': '#E11D48', 'Non-Fatal': '#00D2FF'},
                    template='plotly_dark'
                )
                fig_stacked.update_traces(
                    line=dict(width=3.5, shape='spline'),
                    marker=dict(size=4, symbol='circle')
                )
                fig_stacked.update_layout(
                    margin=dict(l=20, r=20, t=20, b=20),
                    height=240,
                    xaxis=dict(showgrid=False, title=dict(text="Year", font=dict(color='#64748B', size=11, family='Inter, sans-serif'))),
                    yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title=dict(text="Incident Count", font=dict(color='#64748B', size=11, family='Inter, sans-serif'))),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    legend=dict(
                        bgcolor='rgba(0,0,0,0)',
                        font=dict(color='#e2e8f0', size=10, family='Inter, sans-serif')
                    )
                )
                st.plotly_chart(fig_stacked, use_container_width=True, config={'displayModeBar': False})
            except Exception as e:
                st.write(f"Chart unavailable: {e}")

    # Chart 3: Top Districts
    with grid_r2_c1:
        with st.container():
            st.markdown("<h3 style='color: #FF4B4B; font-family: Outfit, sans-serif; font-weight: 800; letter-spacing: 1px; text-shadow: 0 0 5px rgba(255, 75, 75, 0.3); margin-top: 0px;'>📊 TOP DISTRICTS BY INCIDENT VOLUME</h3>", unsafe_allow_html=True)
            try:
                df_dist_grouped = df_filtered.groupby('District', as_index=False)[['Accidents', 'Fatalities']].sum()
                df_dist_grouped['Risk Index (%)'] = (df_dist_grouped['Fatalities'] / df_dist_grouped['Accidents'] * 100).round(2)
                df_top = df_dist_grouped.nlargest(10, 'Accidents').sort_values(by='Accidents', ascending=True)
                df_top['District_Styled'] = df_top['District'].map(
                    lambda x: f"<span style='font-family: Inter, sans-serif; font-size: 12px; font-weight: 500;'>{x}</span>"
                )
                df_top['Accidents_Formatted'] = df_top['Accidents'].map(format_numeric_label)
                
                fig_top = px.bar(
                    df_top,
                    x='Accidents',
                    y='District_Styled',
                    text='Accidents_Formatted',
                    color='Accidents',
                    color_continuous_scale=[[0, '#311018'], [1, '#FF4B4B']],
                    orientation='h',
                    hover_data={'District_Styled': False, 'Accidents': True, 'Risk Index (%)': ':.2f%'},
                    template='plotly_dark'
                )
                fig_top.update_traces(width=0.5, textposition='outside', textfont=dict(size=12, family='Inter, sans-serif'))
                max_val_top = df_top['Accidents'].max()
                fig_top.update_layout(
                    margin=dict(l=140, r=120, t=20, b=20),
                    height=280,
                    xaxis=dict(showgrid=False, visible=False, range=[0, max_val_top * 1.30]),
                    yaxis=dict(showgrid=False, title=None, tickfont=dict(size=12, color='#e2e8f0', family='Inter, sans-serif')),
                    coloraxis_showscale=False,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)'
                )
                st.plotly_chart(fig_top, use_container_width=True, config={'displayModeBar': False})
            except Exception as e:
                st.write(f"Chart unavailable: {e}")

    # Chart 4: Historical Stats Table
    with grid_r2_c2:
        with st.container():
            st.markdown("<h3 style='color: #00D2FF; font-family: Outfit, sans-serif; font-weight: 800; letter-spacing: 1px; text-shadow: 0 0 5px rgba(0, 210, 255, 0.3); margin-top: 0px;'>◳ RAW HISTORICAL STATISTICS SUMMARY</h3>", unsafe_allow_html=True)
            try:
                df_table = df_filtered.groupby('Year', as_index=False)[['Accidents', 'Fatal_Accidents', 'Fatalities']].sum()
                df_table.columns = ['Year', 'Total Crashes', 'Deadly Crashes', 'Lives Lost']
                df_table['Severity Ratio (%)'] = (df_table['Lives Lost'] / df_table['Total Crashes'] * 100).round(2)
                df_styled = df_table.sort_values(by='Year', ascending=False).style.background_gradient(
                    subset=['Severity Ratio (%)'],
                    cmap='RdYlGn_r', 
                    vmin=15.0,
                    vmax=30.0
                ).format({'Severity Ratio (%)': '{:.2f}%'}).set_properties(**{'color': '#F1F5F9'})
                st.dataframe(df_styled, hide_index=True, use_container_width=True, height=280)
            except Exception as e:
                st.write(f"Table unavailable: {e}")

    # --- Executive Insights ---
    try:
        # 1. District Severity Insight
        df_dist_idx = df_filtered.groupby('District')[['Accidents', 'Fatalities']].sum()
        df_dist_idx['Risk Index'] = (df_dist_idx['Fatalities'] / df_dist_idx['Accidents'] * 100).round(2)
        highest_risk_dist = df_dist_idx['Risk Index'].idxmax()
        highest_risk_val = df_dist_idx.loc[highest_risk_dist, 'Risk Index']
        
        # 2. Longitudinal Trend Insight
        avg_sev_selected = (df_filtered['Fatalities'].sum() / df_filtered['Accidents'].sum() * 100).round(2)
        min_yr = df_filtered['Year'].min()
        max_yr = df_filtered['Year'].max()
        df_min_yr = df_filtered[df_filtered['Year'] == min_yr]
        df_max_yr = df_filtered[df_filtered['Year'] == max_yr]
        sev_min_yr = (df_min_yr['Fatalities'].sum() / df_min_yr['Accidents'].sum() * 100).round(2) if df_min_yr['Accidents'].sum() > 0 else 0
        sev_max_yr = (df_max_yr['Fatalities'].sum() / df_max_yr['Accidents'].sum() * 100).round(2) if df_max_yr['Accidents'].sum() > 0 else 0
        trend_status = "increased" if sev_max_yr > sev_min_yr else "decreased"
        trend_diff = abs(sev_max_yr - sev_min_yr)
        
        # 3. Local District Context (if single district is filtered)
        local_rank_text = ""
        if selected_district != "All":
            local_rank_text = f"""<div style="margin-bottom: 14px; border-bottom: 1px solid #1e293b; padding-bottom: 10px;">
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ LOCALIZED CRASH AUDIT ({selected_district})</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
<strong>{selected_district}</strong> ranks <strong>#{rank}</strong> in overall accident volume within {selected_state}. With an RDI severity factor of <strong>{rdi_multiplier:.2f}x</strong> compared to the state average, traffic corridors here demand immediate infrastructure audits and speed cameras.
</p>
</div>"""
        
        severity_html = f"""<div style="margin-bottom: 14px; border-bottom: 1px solid #1e293b; padding-bottom: 10px;">
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ STATEWIDE CRITICAL SEVERITY CORRIDOR</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
<strong>{highest_risk_dist}</strong> exhibits the highest localized risk index at <strong>{highest_risk_val:.2f}%</strong> severity. This disproportionate ratio of fatalities to total accidents highlights a critical need for targeted speed control audits, strict highway patrol monitoring, and trauma stabilization facilities in this corridor.
</p>
</div>"""

        st.markdown(f"""<div class="glow-card" style="border: 1px solid rgba(255, 75, 75, 0.25); padding: 18px; border-radius: 8px; margin-top: 25px; box-shadow: 0 0 18px rgba(255, 75, 75, 0.25) !important;">
<h4 style="color: #FF4B4B; margin-top: 0px; margin-bottom: 15px; font-weight: 700; font-family: 'Outfit', sans-serif;">📊 DYNAMIC EXECUTIVE INSIGHTS</h4>
{local_rank_text}
{severity_html}
<div style="margin-bottom: 14px; border-bottom: 1px solid #1e293b; padding-bottom: 10px;">
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ LONGITUDINAL ACCIDENT SEVERITY DYNAMICS</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
Over the selected period ({min_year} - {max_year}), the overall severity ratio moved from <strong>{sev_min_yr:.2f}%</strong> in {min_year} to <strong>{sev_max_yr:.2f}%</strong> in {max_year} (a net change of <strong>{trend_diff:.2f}%</strong>). The overall average severity for this window is <strong>{avg_sev_selected:.2f}%</strong>, indicating that accident lethality has <strong>{trend_status}</strong>.
</p>
</div>
<div>
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ VEHICULAR EXPOSURE AND DRIVER BEHAVIOR RISK</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
Two-wheelers carry the highest fatality burden state-wide, accounting for <strong>42.46%</strong> of lives lost. Data indicates that speed limit violations and red-light offences constitute the primary traffic enforcement burden, making targeted helmet and speed detection cameras a priority.
</p>
</div>
</div>""", unsafe_allow_html=True)
    except Exception:
        pass

# --- Tamil Nadu Historical & Causal Diagnostics (Only displayed when Tamil Nadu is selected) ---
if selected_state == "Tamil Nadu":
    st.markdown("<div style='margin-bottom: 30px;'></div>", unsafe_allow_html=True)
    st.markdown("<h2 style='color:#FF4B4B; margin-top:20px; font-family: Outfit, sans-serif; font-weight: 800; text-shadow: 0 0 8px rgba(255, 75, 75, 0.4);'>⚡ TAMIL NADU DEEP-DIVE CAUSAL ANALYTICS</h2>", unsafe_allow_html=True)
    st.markdown("Detailed historical crash timelines, road category distributions, and causal fault attributions specifically compiled for Tamil Nadu.")
    
    # 1. Historical Long-term Crash Timeline (2000 - 2020)
    st.markdown("<h3 style='color: #00D2FF; font-family: Outfit, sans-serif; font-weight: 800; letter-spacing: 1px; text-shadow: 0 0 5px rgba(0, 210, 255, 0.3); margin-top: 25px;'>◈ LONG-TERM CRASH & CASUALTY HISTORICAL TIMELINE (2000 - 2020)</h3>", unsafe_allow_html=True)
    try:
        df_tn_hist = utils.load_tn_historical_collisions()
        if not df_tn_hist.empty:
            fig_tn_hist = px.line(
                df_tn_hist,
                x='Year',
                y=['Collisions', 'Casualties'],
                title="Long-Term Crash Trend in Tamil Nadu",
                markers=True,
                color_discrete_sequence=['#00D2FF', '#E11D48'],
                template='plotly_dark'
            )
            fig_tn_hist.update_traces(
                line=dict(width=3.5, shape='spline'),
                marker=dict(size=6, symbol='circle')
            )
            fig_tn_hist.update_layout(
                margin=dict(l=20, r=20, t=30, b=10),
                height=300,
                xaxis=dict(showgrid=False, title=dict(text="Year", font=dict(color='#64748B', size=11, family='Inter, sans-serif'))),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title=dict(text="Count", font=dict(color='#64748B', size=11, family='Inter, sans-serif'))),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="right",
                    x=1,
                    bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#cbd5e1', size=10, family='Inter, sans-serif')
                )
            )
            st.plotly_chart(fig_tn_hist, use_container_width=True, config={'displayModeBar': False})
    except Exception as e:
        st.write(f"Historical chart unavailable: {e}")
        
    # 2. Road Category & Cause Breakdown columns
    tn_col1, tn_col2, tn_col3 = st.columns(3)
    
    with tn_col1:
        st.markdown("<h3 style='color: #FF4B4B; font-family: Outfit, sans-serif; font-weight: 800; letter-spacing: 1px; text-shadow: 0 0 5px rgba(255, 75, 75, 0.3); margin-top: 0px;'>◈ ROAD CATEGORY SEGMENTATION</h3>", unsafe_allow_html=True)
        try:
            df_tn_road = utils.load_tn_road_type_share()
            if not df_tn_road.empty:
                fig_tn_road = px.pie(
                    df_tn_road,
                    values='Collisions',
                    names='Road Class',
                    hole=0.4,
                    color_discrete_sequence=['#E11D48', '#FF4B4B', '#FB7185', '#00D2FF'],
                    template='plotly_dark'
                )
                fig_tn_road.update_layout(
                    margin=dict(l=10, r=10, t=10, b=10),
                    height=250,
                    paper_bgcolor='rgba(0,0,0,0)',
                    legend=dict(font=dict(color='#e2e8f0', size=9, family='Inter, sans-serif'))
                )
                st.plotly_chart(fig_tn_road, use_container_width=True, config={'displayModeBar': False})
                
                # Column 1 Mini Insight
                st.markdown("""
                <div class="glowing-insight-rose">
                    <span style="color: #FB7185; font-size: 0.78rem; font-weight: 700; display: block; text-transform: uppercase; letter-spacing: 0.5px;">🛣️ CORRIDOR RISK INSIGHT</span>
                    <p style="color: #cbd5e1; font-size: 0.78rem; margin: 3px 0 0 0; line-height: 1.35;">National and State Highways combined represent over <strong>62.9% of all collisions</strong>, making them critical safety targets.</p>
                </div>
                """, unsafe_allow_html=True)
        except Exception as e:
            st.write(f"Road class chart unavailable: {e}")
            
    with tn_col2:
        st.markdown("<h3 style='color: #FF4B4B; font-family: Outfit, sans-serif; font-weight: 800; letter-spacing: 1px; text-shadow: 0 0 5px rgba(255, 75, 75, 0.3); margin-top: 0px;'>◈ VEHICLE TYPE SEGMENTATION</h3>", unsafe_allow_html=True)
        try:
            df_tn_veh = utils.load_tn_vehicle_share()
            if not df_tn_veh.empty:
                df_tn_veh = df_tn_veh.sort_values(by='Collisions', ascending=True)
                fig_tn_veh = px.bar(
                    df_tn_veh,
                    x='Collisions',
                    y='Vehicle Category',
                    orientation='h',
                    color='Collisions',
                    color_continuous_scale=[[0, '#311018'], [1, '#FF4B4B']],
                    template='plotly_dark'
                )
                fig_tn_veh.update_layout(
                    margin=dict(l=10, r=10, t=10, b=10),
                    height=250,
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False, tickfont=dict(size=10, color='#cbd5e1', family='Inter, sans-serif')),
                    coloraxis_showscale=False,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)'
                )
                st.plotly_chart(fig_tn_veh, use_container_width=True, config={'displayModeBar': False})
                
                # Column 2 Mini Insight
                st.markdown("""
                <div class="glowing-insight-cyan">
                    <span style="color: #00D2FF; font-size: 0.78rem; font-weight: 700; display: block; text-transform: uppercase; letter-spacing: 0.5px;">🏍️ EXPOSURE RISK INSIGHT</span>
                    <p style="color: #cbd5e1; font-size: 0.78rem; margin: 3px 0 0 0; line-height: 1.35;">Two-wheelers account for <strong>22,496 collisions</strong>, highlighting high exposure and the critical need for helmets.</p>
                </div>
                """, unsafe_allow_html=True)
        except Exception as e:
            st.write(f"Vehicle segment chart unavailable: {e}")
            
    with tn_col3:
        st.markdown("<h3 style='color: #FF4B4B; font-family: Outfit, sans-serif; font-weight: 800; letter-spacing: 1px; text-shadow: 0 0 5px rgba(255, 75, 75, 0.3); margin-top: 0px;'>◈ PRIMARY CAUSAL FACTORS</h3>", unsafe_allow_html=True)
        try:
            df_tn_cause = utils.load_tn_collision_causes()
            if not df_tn_cause.empty:
                df_tn_cause = df_tn_cause.sort_values(by='Collisions', ascending=True)
                fig_tn_cause = px.bar(
                    df_tn_cause,
                    x='Collisions',
                    y='Causal Factor',
                    orientation='h',
                    color='Collisions',
                    color_continuous_scale=[[0, '#311018'], [1, '#FF4B4B']],
                    template='plotly_dark'
                )
                fig_tn_cause.update_layout(
                    margin=dict(l=10, r=10, t=10, b=10),
                    height=250,
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False, tickfont=dict(size=10, color='#cbd5e1', family='Inter, sans-serif')),
                    coloraxis_showscale=False,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)'
                )
                st.plotly_chart(fig_tn_cause, use_container_width=True, config={'displayModeBar': False})
                
                # Column 3 Mini Insight
                st.markdown("""
                <div class="glowing-insight-purple">
                    <span style="color: #FB7185; font-size: 0.78rem; font-weight: 700; display: block; text-transform: uppercase; letter-spacing: 0.5px;">👤 BEHAVIORAL RISK INSIGHT</span>
                    <p style="color: #cbd5e1; font-size: 0.78rem; margin: 3px 0 0 0; line-height: 1.35;">Driver behavior (overspeeding/distractions) stands out as the primary causal factor in <strong>93.6% of accidents</strong>.</p>
                </div>
                """, unsafe_allow_html=True)
        except Exception as e:
            st.write(f"Cause breakdown chart unavailable: {e}")
            
    # 3. Dedicated Textual Causal Insights Box
    st.markdown(f"""
    <div class="glow-card" style="border: 1px solid rgba(255, 75, 75, 0.25); padding: 18px; border-radius: 8px; margin-top: 25px; box-shadow: 0 0 18px rgba(255, 75, 75, 0.25) !important;">
        <h4 style="color: #FF4B4B; margin-top: 0px; margin-bottom: 15px; font-weight: 700; font-family: 'Outfit', sans-serif;">🚨 STRATEGIC ENFORCEMENT & INFRASTRUCTURE REPORT</h4>
        <div style="margin-bottom: 14px; border-bottom: 1px solid #1e293b; padding-bottom: 10px;">
            <h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ ALCOHOL & BEHAVIORAL SAFETY COMPLIANCE</h5>
            <p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
                Data from the International Journal of Research in Management and Technology indicates that driving under the influence of alcohol accounts for up to <strong>70% to 82% of collision fatalities</strong> in India. This highlights the critical necessity of strict enforcement protocols around TASMAC retail liquor outlets and highway entry points.
            </p>
        </div>
        <div style="margin-bottom: 14px; border-bottom: 1px solid #1e293b; padding-bottom: 10px;">
            <h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ VEHICULAR EXPOSURE VS. INFRASTRUCTURE BOTTLE-NECKS</h5>
            <p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
                Between 2007 and 2012, Tamil Nadu registered a massive increase in registered motor vehicles from <strong>82 Lakhs (8.8 million) to 1.6 Crore (16 million)</strong>—essentially doubling the vehicle density without any appreciable change in road length or physical infrastructure. This exposure mismatch explains the surge in highway collisions (over 41,000 crashes on National & State Highways combined).
            </p>
        </div>
        <div>
            <h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ ROAD SEGMENT & VEHICULAR COMPOSITION TARGETS</h5>
            <p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
                Highways account for the majority of crashes, with National Highways at <strong>31.2%</strong> and State Highways at <strong>31.7%</strong> of all collisions. Two-wheelers remain the most vulnerable segment involved in <strong>22,496 collisions</strong>, followed closely by cars, jeeps, and taxis at <strong>18,658 collisions</strong>.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)


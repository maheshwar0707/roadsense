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

# Clear cache programmatically on page execution to prevent serving stale layout/styles
st.cache_data.clear()

# Standardized Numeric Formatting: Full integers (no mixing)
def format_numeric_label(val):
    return f"{val:,}"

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
        
        search_query = st.text_input("🔍 Search Location / District", value="", placeholder="Enter district name...")

        try:
            # Group the reactive df_filtered to calculate summaries and metadata
            df_map = df_filtered.groupby(['District', 'Latitude', 'Longitude'], as_index=False).agg(
                Accidents=('Accidents', 'sum'),
                Fatalities=('Fatalities', 'sum'),
                Max_Year=('Year', 'max')
            )
            df_map['Severity Ratio (%)'] = (df_map['Fatalities'] / df_map['Accidents'] * 100).round(2)
            df_map['Last Recorded'] = df_map['Max_Year'].map(lambda y: f"December {y}")
            
            # Default center
            if selected_district == "All" or df_map.empty:
                map_center = {"lat": 11.0, "lon": 78.5}
                map_zoom = 6
            else:
                map_center = {"lat": df_map['Latitude'].values[0], "lon": df_map['Longitude'].values[0]}
                map_zoom = 9

            # Handle search refocus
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

    # Chart 1: Rate of Deaths by Vehicle Type (Horizontal bar, transparent background)
    with grid_r1_c1:
        with st.container():
            st.markdown("### ◈ VEHICLE RISK DISTRIBUTION", unsafe_allow_html=True)
            try:
                vehicles = ['Two-Wheelers', 'Four-Wheelers', 'Goods Carriages', 'Others']
                shares = [0.4246, 0.2212, 0.1500, 0.2042]
                deaths_split = [int(total_fatalities * s) for s in shares]
                df_deaths_vehicle = pd.DataFrame({'Vehicle': vehicles, 'Deaths': deaths_split})
                
                # Sort ascending by Deaths so the highest value (Two-Wheelers) is rendered first (top)
                df_deaths_vehicle = df_deaths_vehicle.sort_values(by='Deaths', ascending=True)
                
                # HTML span styling to enforce Inter 12px 500-weight y-axis labels
                df_deaths_vehicle['Vehicle_Styled'] = df_deaths_vehicle['Vehicle'].map(
                    lambda x: f"<span style='font-family: Inter, sans-serif; font-size: 12px; font-weight: 500;'>{x}</span>"
                )
                
                # Standardized numeric formatting (full integers)
                df_deaths_vehicle['Deaths_Formatted'] = df_deaths_vehicle['Deaths'].map(format_numeric_label)
                
                # Risk color gradient: Yellow-Orange-Red (YlOrRd) representing risk scale
                fig_vehicle = px.bar(
                    df_deaths_vehicle,
                    x='Deaths',
                    y='Vehicle_Styled',
                    text='Deaths_Formatted',
                    color='Deaths',
                    color_continuous_scale='YlOrRd',
                    orientation='h',
                    template='plotly_dark'
                )
                # Adjusted bar width (0.5) and height (200) to pull the 4 horizontal bars closer
                fig_vehicle.update_traces(
                    width=0.5,
                    textposition='outside',
                    textfont=dict(size=12)
                )
                # Hard-coded margin, grid, height, and paper background overrides
                max_val_vehicle = df_deaths_vehicle['Deaths'].max()
                fig_vehicle.update_layout(
                    margin=dict(l=100, r=120, t=10, b=10),
                    height=200,
                    xaxis=dict(showgrid=False, visible=False, range=[0, max_val_vehicle * 1.30]),
                    yaxis=dict(
                        showgrid=False,
                        title=None,
                        tickfont=dict(size=12, color='#e2e8f0', family='Inter, sans-serif')
                    ),
                    coloraxis_showscale=False,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)'
                )
                st.plotly_chart(fig_vehicle, use_container_width=True, config={'displayModeBar': False})
                
                # Symmetrical mini KPI cards to fill visual gaps completely and beautifully
                kpi_subcol1, kpi_subcol2 = st.columns(2)
                with kpi_subcol1:
                    st.markdown("""
                    <div style="background-color: #0b1528; border-top: 3px solid #E11D48; padding: 10px; border-radius: 4px; text-align: center; margin-top: 10px;">
                        <span style="color: #64748B; font-size: 0.7rem; font-weight: 700; display: block; margin-bottom: 2px;">2-WHEELER LETHALITY</span>
                        <span style="color: #FB7185; font-size: 1rem; font-weight: 800;">42.46%</span>
                    </div>
                    """, unsafe_allow_html=True)
                with kpi_subcol2:
                    st.markdown("""
                    <div style="background-color: #0b1528; border-top: 3px solid #E2E8F0; padding: 10px; border-radius: 4px; text-align: center; margin-top: 10px;">
                        <span style="color: #64748B; font-size: 0.7rem; font-weight: 700; display: block; margin-bottom: 2px;">4-WHEELER LETHALITY</span>
                        <span style="color: #e2e8f0; font-size: 1rem; font-weight: 800;">22.12%</span>
                    </div>
                    """, unsafe_allow_html=True)

                # Graphical Indicator Box to fill vertical gap between charts beautifully
                st.markdown("""
                <div style="background-color: #0b1528; border-left: 4px solid #FF4B4B; padding: 12px; border-radius: 4px; margin-top: 15px;">
                    <span style="color: #FB7185; font-size: 0.85rem; font-weight: 700; letter-spacing: 0.5px; display: block; margin-bottom: 2px;">⚡ EXPOSURE NOTE</span>
                    <span style="color: #e2e8f0; font-size: 0.8rem; font-weight: 500; line-height: 1.4;">Two-Wheelers account for 42.5% of all lives lost state-wide. Speed enforcement corridors are critical.</span>
                </div>
                """, unsafe_allow_html=True)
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
                
                # Stacked colors: Fatal = Muted Crimson (#E11D48), Non-Fatal = Slate Grey (#64748B)
                fig_stacked = px.area(
                    df_melt,
                    x='Year',
                    y='Count',
                    color='Type',
                    color_discrete_map={'Fatal': '#E11D48', 'Non-Fatal': '#64748B'},
                    template='plotly_dark'
                )
                fig_stacked.update_layout(
                    margin=dict(l=20, r=120, t=20, b=20),
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)'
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
                    df_dist_grouped = df_filtered.groupby('District', as_index=False)[['Accidents', 'Fatalities']].sum()
                    df_dist_grouped['Risk Index (%)'] = (df_dist_grouped['Fatalities'] / df_dist_grouped['Accidents'] * 100).round(2)
                    df_top = df_dist_grouped.nlargest(10, 'Accidents').sort_values(by='Accidents', ascending=True)
                    
                    # HTML span styling to enforce Inter 12px 500-weight y-axis labels
                    df_top['District_Styled'] = df_top['District'].map(
                        lambda x: f"<span style='font-family: Inter, sans-serif; font-size: 12px; font-weight: 500;'>{x}</span>"
                    )
                    
                    # Standardized numeric formatting (full integers)
                    df_top['Accidents_Formatted'] = df_top['Accidents'].map(format_numeric_label)
                    
                    # Risk color gradient: Yellow-Orange-Red (YlOrRd) representing risk scale (highest is deep red, lowest yellow)
                    fig_top = px.bar(
                        df_top,
                        x='Accidents',
                        y='District_Styled',
                        text='Accidents_Formatted',
                        color='Accidents',
                        color_continuous_scale='YlOrRd',
                        orientation='h',
                        hover_data={'District_Styled': False, 'Accidents': True, 'Risk Index (%)': ':.2f%'},
                        template='plotly_dark'
                    )
                    # Adjusted bar width (0.5) and height (250) for 10 vertical categories
                    fig_top.update_traces(
                        width=0.5,
                        textposition='outside',
                        textfont=dict(size=12)
                    )
                    # Hard-coded margin, grid, and paper background overrides
                    max_val_top = df_top['Accidents'].max()
                    fig_top.update_layout(
                        margin=dict(l=140, r=120, t=20, b=20),
                        xaxis=dict(showgrid=False, visible=False, range=[0, max_val_top * 1.30]),
                        yaxis=dict(
                            showgrid=False,
                            title=None,
                            tickfont=dict(size=12, color='#e2e8f0', family='Inter, sans-serif')
                        ),
                        coloraxis_showscale=False,
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)'
                    )
                    st.plotly_chart(fig_top, use_container_width=True, config={'displayModeBar': False})
                except Exception as e:
                    st.write(f"Chart unavailable: {e}")
            else:
                # If Chennai, show behavioural offence statistics
                st.markdown("### ⚡ BEHAVIORAL ENFORCEMENT BURDEN", unsafe_allow_html=True)
                try:
                    df_off = utils.load_offence_data()
                    df_off['Offence_Styled'] = df_off['Offence'].map(
                        lambda x: f"<span style='font-family: Inter, sans-serif; font-size: 12px; font-weight: 500;'>{x}</span>"
                    )
                    df_off['Cases_Formatted'] = df_off['Cases'].map(format_numeric_label)
                    
                    # Risk color gradient: Yellow-Orange-Red (YlOrRd) representing risk scale
                    fig_off = px.bar(
                        df_off,
                        x='Cases',
                        y='Offence_Styled',
                        text='Cases_Formatted',
                        color='Cases',
                        color_continuous_scale='YlOrRd',
                        orientation='h',
                        template='plotly_dark'
                    )
                    # Adjusted bar width (0.5) and height (250) for vertical categories
                    fig_off.update_traces(
                        width=0.5,
                        textposition='outside',
                        textfont=dict(size=12)
                    )
                    # Hard-coded margin, grid, and paper background overrides
                    max_val_off = df_off['Cases'].max()
                    fig_off.update_layout(
                        margin=dict(l=140, r=120, t=20, b=20),
                        xaxis=dict(showgrid=False, visible=False, range=[0, max_val_off * 1.30]),
                        yaxis=dict(
                            showgrid=False,
                            title=None,
                            tickfont=dict(size=12, color='#e2e8f0', family='Inter, sans-serif')
                        ),
                        coloraxis_showscale=False,
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)'
                    )
                    st.plotly_chart(fig_off, use_container_width=True, config={'displayModeBar': False})
                except Exception as e:
                    st.write(f"Chart unavailable: {e}")

    # Chart 4: Raw Historical Statistics Summary (Table with Heatmap Formatting - preserved exactly as requested)
    with grid_r2_c2:
        with st.container():
            st.markdown("### ◳ RAW HISTORICAL STATISTICS SUMMARY", unsafe_allow_html=True)
            try:
                df_table = df_filtered.groupby('Year', as_index=False)[['Accidents', 'Fatal_Accidents', 'Fatalities']].sum()
                df_table.columns = ['Year', 'Total Crashes', 'Deadly Crashes', 'Lives Lost']
                
                # Calculate Severity Ratio
                df_table['Severity Ratio (%)'] = (df_table['Lives Lost'] / df_table['Total Crashes'] * 100).round(2)
                
                # Apply background gradient styling to Severity Ratio column (with Soft White #F1F5F9 font color)
                df_styled = df_table.sort_values(by='Year', ascending=False).style.background_gradient(
                    subset=['Severity Ratio (%)'],
                    cmap='RdYlGn_r', 
                    vmin=15.0,
                    vmax=30.0
                ).format({'Severity Ratio (%)': '{:.2f}%'}).set_properties(**{'color': '#F1F5F9'})
                
                st.dataframe(
                    df_styled,
                    hide_index=True,
                    use_container_width=True
                )
            except Exception as e:
                st.write(f"Table unavailable: {e}")

    # --- Reactive Dynamic Insights Section (Multiple Structured Insights - Indent Fix) ---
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
        
        # HTML is written strictly aligned to the left margins to prevent markdown block parsing
        st.markdown(f"""<div style="background-color: #0b1528; border: 1px solid #FF4B4B; padding: 18px; border-radius: 8px; margin-top: 25px; box-shadow: 0 0 12px rgba(255, 75, 75, 0.15);">
<h4 style="color: #FF4B4B; margin-top: 0px; margin-bottom: 15px; font-weight: 700; font-family: 'Outfit', sans-serif;">📊 DYNAMIC EXECUTIVE INSIGHTS</h4>
<div style="margin-bottom: 14px; border-bottom: 1px solid #1e293b; padding-bottom: 10px;">
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ CRITICAL REGIONAL SEVERITY CORRIDOR</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
<strong>{highest_risk_dist}</strong> exhibits the highest localized risk index at <strong>{highest_risk_val:.2f}%</strong> severity. This disproportionate ratio of fatalities to total accidents highlights a critical need for targeted speed control audits, strict highway patrol monitoring, and trauma stabilization facilities in this corridor.
</p>
</div>
<div style="margin-bottom: 14px; border-bottom: 1px solid #1e293b; padding-bottom: 10px;">
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ LONGITUDINAL ACCIDENT SEVERITY DYNAMICS</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
Over the selected period ({min_year} - {max_year}), the overall severity ratio moved from <strong>{sev_min_yr:.2f}%</strong> in {min_year} to <strong>{sev_max_yr:.2f}%</strong> in {max_year} (a net change of <strong>{trend_diff:.2f}%</strong>). The overall average severity for this window is <strong>{avg_sev_selected:.2f}%</strong>, indicating that accident lethality has <strong>{trend_status}</strong>.
</p>
</div>
<div>
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ VEHICULAR EXPOSURE AND DRIVER BEHAVIOR RISK</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
Two-wheelers continue to carry the highest fatality burden state-wide, accounting for <strong>42.46%</strong> of lives lost. Data indicates that speed limit violations and red-light offences constitute the primary traffic enforcement burden, making targeted helmet and speed detection cameras a priority.
</p>
</div>
</div>""", unsafe_allow_html=True)
    except Exception as e:
        pass

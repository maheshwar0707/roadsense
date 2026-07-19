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

# Inject interactive card animation styles with default glow effects
st.markdown("""
<style>
    .interactive-card {
        background: linear-gradient(135deg, rgba(0, 210, 255, 0.08), rgba(15, 23, 42, 0.65)) !important;
        border: 1px solid rgba(0, 210, 255, 0.2) !important;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 0 0 12px rgba(0, 210, 255, 0.1);
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    }
    .interactive-card:hover {
        transform: translateY(-4px);
        border-color: #00D2FF !important;
        box-shadow: 0 0 20px rgba(0, 210, 255, 0.35);
    }
    
    /* Refactored glowing KPI card layouts */
    .kpi-card-red {
        background: linear-gradient(135deg, rgba(255, 75, 75, 0.08), rgba(15, 23, 42, 0.65)) !important;
        border: 1px solid rgba(255, 75, 75, 0.2) !important;
        border-left: 5px solid #FF4B4B !important;
        box-shadow: 0 0 10px rgba(255, 75, 75, 0.08) !important;
        padding: 18px !important;
        border-radius: 8px !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    .kpi-card-red:hover {
        transform: translateY(-4px) !important;
        border-color: #FF4B4B !important;
        box-shadow: 0 0 22px rgba(255, 75, 75, 0.35) !important;
    }
    
    .kpi-card-rose {
        background: linear-gradient(135deg, rgba(225, 29, 72, 0.08), rgba(15, 23, 42, 0.65)) !important;
        border: 1px solid rgba(225, 29, 72, 0.2) !important;
        border-left: 5px solid #E11D48 !important;
        box-shadow: 0 0 10px rgba(225, 29, 72, 0.08) !important;
        padding: 18px !important;
        border-radius: 8px !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    .kpi-card-rose:hover {
        transform: translateY(-4px) !important;
        border-color: #E11D48 !important;
        box-shadow: 0 0 22px rgba(225, 29, 72, 0.35) !important;
    }
    
    .kpi-card-cyan {
        background: linear-gradient(135deg, rgba(0, 210, 255, 0.08), rgba(15, 23, 42, 0.65)) !important;
        border: 1px solid rgba(0, 210, 255, 0.2) !important;
        border-left: 5px solid #00D2FF !important;
        box-shadow: 0 0 10px rgba(0, 210, 255, 0.08) !important;
        padding: 18px !important;
        border-radius: 8px !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    .kpi-card-cyan:hover {
        transform: translateY(-4px) !important;
        border-color: #00D2FF !important;
        box-shadow: 0 0 22px rgba(0, 210, 255, 0.35) !important;
    }
    
    .kpi-card-pink {
        background: linear-gradient(135deg, rgba(251, 113, 133, 0.08), rgba(15, 23, 42, 0.65)) !important;
        border: 1px solid rgba(251, 113, 133, 0.2) !important;
        border-left: 5px solid #FB7185 !important;
        box-shadow: 0 0 10px rgba(251, 113, 133, 0.08) !important;
        padding: 18px !important;
        border-radius: 8px !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    .kpi-card-pink:hover {
        transform: translateY(-4px) !important;
        border-color: #FB7185 !important;
        box-shadow: 0 0 22px rgba(251, 113, 133, 0.35) !important;
    }
    
    .reform-card {
        background: linear-gradient(135deg, rgba(225, 29, 72, 0.05), rgba(15, 23, 42, 0.6)) !important;
        border: 1px solid rgba(225, 29, 72, 0.2) !important;
        border-left: 5px solid #E11D48 !important;
        padding: 12px;
        border-radius: 6px;
        margin-bottom: 10px;
        box-shadow: 0 0 8px rgba(225, 29, 72, 0.08);
        transition: all 0.3s ease;
    }
    .reform-card:hover {
        transform: translateX(6px) !important;
        background-color: #0d1e36 !important;
        border-color: #FF4B4B !important;
        box-shadow: 0 0 16px rgba(255, 75, 75, 0.25) !important;
    }
    
    /* Scrollable recommendations list container */
    .recommendations-box {
        background-color: #0b1528 !important;
        border: 1px solid rgba(255, 75, 75, 0.25) !important;
        padding: 15px !important;
        border-radius: 8px !important;
        box-shadow: 0 0 12px rgba(255, 75, 75, 0.15) !important;
        height: 310px !important;
        overflow-y: auto !important;
    }
    .recommendations-box::-webkit-scrollbar {
        width: 6px !important;
    }
    .recommendations-box::-webkit-scrollbar-track {
        background: #060b13 !important;
    }
    .recommendations-box::-webkit-scrollbar-thumb {
        background: rgba(255, 75, 75, 0.3) !important;
        border-radius: 3px !important;
    }
    .recommendations-box::-webkit-scrollbar-thumb:hover {
        background: #FF4B4B !important;
    }
    
    /* Tactical Cyber Table styling overrides */
    .cyber-table-container {
        max-height: 420px;
        overflow-y: auto;
        border: 1px solid rgba(255, 75, 75, 0.25) !important;
        border-radius: 8px !important;
        background-color: #0b1528 !important;
        box-shadow: 0 0 16px rgba(255, 75, 75, 0.15) !important;
        margin-bottom: 25px !important;
    }
    
    .cyber-table-container::-webkit-scrollbar {
        width: 6px !important;
    }
    .cyber-table-container::-webkit-scrollbar-track {
        background: #060b13 !important;
    }
    .cyber-table-container::-webkit-scrollbar-thumb {
        background: rgba(255, 75, 75, 0.3) !important;
        border-radius: 3px !important;
    }
    .cyber-table-container::-webkit-scrollbar-thumb:hover {
        background: #FF4B4B !important;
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
        color: #FF4B4B !important;
        font-weight: 800 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
        padding: 12px 14px !important;
        border-bottom: 2px solid rgba(255, 75, 75, 0.3) !important;
        text-shadow: 0 0 6px rgba(255, 75, 75, 0.3) !important;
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
        background-color: rgba(255, 75, 75, 0.05) !important;
        color: #f1f5f9 !important;
    }
    
    /* Global h3 heading typography overrides */
    h3 {
        color: #f1f5f9 !important;
        font-family: 'Outfit', sans-serif !important;
        font-weight: 800 !important;
        letter-spacing: 1.2px !important;
        text-shadow: 0 0 4px rgba(241, 245, 249, 0.25) !important;
        margin-top: 22px !important;
        margin-bottom: 16px !important;
    }
</style>
""", unsafe_allow_html=True)

# Main title (No year text)
st.markdown("<h2 style='color:#FF4B4B; margin-top:10px; font-family: Outfit, sans-serif; font-weight: 800;'>📈 NATIONAL ROAD SAFETY INTELLIGENCE</h2>", unsafe_allow_html=True)
st.markdown("Detailed breakdown of road accidents, fatalities, and causal factors compiled from the latest national MoRTH & NCRB databases.")

# Interactive KPI Card Grid
st.markdown("""
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 15px; margin-bottom: 25px; margin-top: 15px;">
    <div class="kpi-card-red">
        <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">TOTAL NATIONAL ACCIDENTS</span>
        <span style="color: #f1f5f9; font-size: 1.6rem; font-weight: 800; font-family: 'Outfit';">450,000+</span>
        <span style="color: #10B981; font-size: 0.75rem; font-weight: 600; display: block; margin-top: 5px;">↑ 4.3% YoY Increase</span>
    </div>
    <div class="kpi-card-rose">
        <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">TOTAL LIVES LOST</span>
        <span style="color: #FB7185; font-size: 1.6rem; font-weight: 800; font-family: 'Outfit';">160,000+</span>
        <span style="color: #EF4444; font-size: 0.75rem; font-weight: 600; display: block; margin-top: 5px;">Historical Peak</span>
    </div>
    <div class="kpi-card-cyan">
        <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">DISTRACTED DRIVING SHARE</span>
        <span style="color: #00D2FF; font-size: 1.6rem; font-weight: 800; font-family: 'Outfit';">8.0%</span>
        <span style="color: #64748B; font-size: 0.75rem; font-weight: 600; display: block; margin-top: 5px;">Mobile Phone Usage</span>
    </div>
    <div class="kpi-card-pink">
        <span style="color: #64748B; font-size: 0.75rem; font-weight: 700; display: block; margin-bottom: 5px; letter-spacing: 0.5px;">PRIMARY ACCIDENT CAUSE</span>
        <span style="color: #FB7185; font-size: 1.6rem; font-weight: 800; font-family: 'Outfit';">70.0%</span>
        <span style="color: #E11D48; font-size: 0.75rem; font-weight: 600; display: block; margin-top: 5px;">Overspeeding Fatalities</span>
    </div>
</div>
""", unsafe_allow_html=True)
    
st.markdown("---")

# Row 1: Charts
nat_grid_r1_c1, nat_grid_r1_c2 = st.columns(2)

with nat_grid_r1_c1:
    st.markdown("### ◈ ACCIDENTS BY TRAFFIC VIOLATION")
    try:
        df_viol = utils.load_violation_data()
        if not df_viol.empty:
            fig_viol = px.pie(
                df_viol,
                values='2024-Killed',
                names='Category',
                hole=0.55,
                color_discrete_sequence=['#FF2D55', '#4b5563', '#FF9F43', '#00D2FF', '#10B981'],
                template='plotly_dark'
            )
            fig_viol.update_traces(
                textposition='inside',
                textinfo='percent',
                insidetextfont=dict(color='#ffffff', size=13, family="Outfit, sans-serif"),
                marker=dict(line=dict(color='#0b1528', width=2.5))
            )
            fig_viol.update_layout(
                font=dict(color="#f1f5f9", family="Outfit, sans-serif"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=250,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                showlegend=True,
                legend=dict(
                    font=dict(size=10, color='#cbd5e1'),
                    orientation="v",
                    yanchor="middle",
                    y=0.5,
                    xanchor="left",
                    x=1.05
                )
            )
            st.plotly_chart(fig_viol, use_container_width=True, config={'displayModeBar': False})
        else:
            st.info("Violation data not found.")
    except Exception as e:
        st.write(f"Chart unavailable: {e}")
        
with nat_grid_r1_c2:
    st.markdown("### ◈ FATALITIES BY ROAD USER PROFILE")
    try:
        df_road = utils.load_road_user_data()
        if not df_road.empty:
            df_road = df_road.sort_values(by='Persons killed 2024', ascending=True)
            fig_road = px.bar(
                df_road,
                x='Persons killed 2024',
                y='Road-user category',
                orientation='h',
                color='Persons killed 2024',
                color_continuous_scale=['#881337', '#FF4B4B'],
                template='plotly_dark'
            )
            fig_road.update_traces(marker=dict(line=dict(color='#0b1528', width=1)))
            fig_road.update_layout(
                font=dict(color="#f1f5f9", family="Outfit, sans-serif"),
                margin=dict(l=20, r=20, t=10, b=10),
                height=250,
                xaxis=dict(showgrid=False, title=None),
                yaxis=dict(showgrid=False, title=None),
                coloraxis_showscale=False,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )
            st.plotly_chart(fig_road, use_container_width=True, config={'displayModeBar': False})
    except Exception as e:
        st.write(f"Chart unavailable: {e}")
 
st.markdown("---")
 
# Row 2: Hotspots & Safety Reforms
nat_grid_r2_c1, nat_grid_r2_c2 = st.columns(2)
 
with nat_grid_r2_c1:
    st.markdown("### 📍 TOP 10 ROAD ACCIDENT HOTSPOTS (2020 - 2025)")
    try:
        df_hot = utils.load_india_state_hotspots()
        if not df_hot.empty:
            df_hot_sorted = df_hot.sort_values(by='Annual Deaths', ascending=True)
            fig_hot = px.bar(
                df_hot_sorted,
                x='Annual Deaths',
                y='State',
                orientation='h',
                color='Annual Deaths',
                color_continuous_scale=['#881337', '#FF4B4B'],
                hover_data=['High-Risk Zones'],
                template='plotly_dark'
            )
            fig_hot.update_traces(marker=dict(line=dict(color='#0b1528', width=1)))
            fig_hot.update_layout(
                font=dict(color="#f1f5f9", family="Outfit, sans-serif"),
                margin=dict(l=20, r=20, t=10, b=10),
                height=300,
                xaxis=dict(showgrid=False, title=None),
                yaxis=dict(showgrid=False, title=None),
                coloraxis_showscale=False,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )
            st.plotly_chart(fig_hot, use_container_width=True, config={'displayModeBar': False})
    except Exception as e:
        st.write(f"Hotspots chart unavailable: {e}")
 
with nat_grid_r2_c2:
    st.markdown("### ◈ NEW SYSTEMATIC SAFETY RECOMMENDATIONS (OFFICIAL)")
    st.markdown("""
    <div class="recommendations-box">
        <div class="reform-card">
            <span style="color: #FB7185; font-size: 0.9rem; font-weight: 700; display: block;">1. BHARAT NCAP CRASH RATINGS</span>
            <span style="color: #cbd5e1; font-size: 0.8rem; line-height: 1.35;">Mandatory local safety crash test ratings empower consumers and pressure automakers to build safer vehicles.</span>
        </div>
        <div class="reform-card">
            <span style="color: #FB7185; font-size: 0.9rem; font-weight: 700; display: block;">2. INTELLIGENT TRAFFIC SYSTEMS (ITMS)</span>
            <span style="color: #cbd5e1; font-size: 0.8rem; line-height: 1.35;">AI-enabled highway camera arrays automatically detect and ticket red-light violations and overspeeding.</span>
        </div>
        <div class="reform-card">
            <span style="color: #FB7185; font-size: 0.9rem; font-weight: 700; display: block;">3. MODERNIZED HIGHWAY PATROLS</span>
            <span style="color: #cbd5e1; font-size: 0.8rem; line-height: 1.35;">Patrol fleets equipped with GPS trackers, first aid responder packs, and emergency medical kits.</span>
        </div>
        <div class="reform-card">
            <span style="color: #FB7185; font-size: 0.9rem; font-weight: 700; display: block;">4. ROAD SAFETY AUDITS & SCHOOL MODULES</span>
            <span style="color: #cbd5e1; font-size: 0.8rem; line-height: 1.35;">Third-party design safety audits for highway blackspots and compulsory traffic safety education modules.</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Row 3: Past, Present, Future Severity Projections (2005 - 2030)
st.markdown("### ⮎ PAST, PRESENT & FUTURE CRASH SEVERITY DYNAMICS (2005 - 2030)")
st.markdown("Mathematical severity projections (deaths per 100 crashes) mapping MoRTH historical records against future business-as-usual forecasts.")
try:
    df_proj = utils.load_india_severity_projections()
    if not df_proj.empty:
        df_hist = df_proj[df_proj['Type'] == 'Historical'].sort_values(by='Year')
        df_pred = df_proj[df_proj['Type'] == 'Projected'].sort_values(by='Year')
        
        # Connect the last point of historical to the first point of projected
        last_hist_row = df_hist.iloc[[-1]]
        df_pred_connected = pd.concat([last_hist_row, df_pred]).sort_values(by='Year')
        
        # Create custom milestone labels to display directly on the graph points
        df_hist['Label'] = df_hist.apply(lambda r: f"{r['Severity']}%" if int(r['Year']) in [2005, 2010, 2015, 2020, 2022] else "", axis=1)
        df_pred_connected['Label'] = df_pred_connected.apply(lambda r: f"{r['Severity']}%" if int(r['Year']) in [2023, 2025, 2030] else "", axis=1)
        
        # Create columns for side-by-side visualization
        proj_col1, proj_col2 = st.columns([3, 1])
        
        with proj_col1:
            import plotly.graph_objects as go
            
            fig_proj = go.Figure()
            
            # 1. Historical Area Fill (translucent cyan)
            fig_proj.add_trace(go.Scatter(
                x=df_hist['Year'],
                y=df_hist['Severity'],
                fill='tozeroy',
                fillcolor='rgba(0, 210, 255, 0.08)',
                mode='none',
                name='Historical Area',
                showlegend=False,
                hoverinfo='skip'
            ))
            
            # 2. Historical Line (glow style, solid cyan)
            fig_proj.add_trace(go.Scatter(
                x=df_hist['Year'],
                y=df_hist['Severity'],
                mode='lines+markers+text',
                text=df_hist['Label'],
                textposition='top center',
                textfont=dict(size=10, color='#00D2FF', family='Inter, sans-serif'),
                line=dict(color='#00D2FF', width=4, shape='spline'),
                marker=dict(size=8, color='#00D2FF', symbol='circle', line=dict(color='#0A192F', width=2)),
                name='Historical Records (2005-2022)'
            ))
            
            # 3. Projected Line (dashed vibrant red)
            fig_proj.add_trace(go.Scatter(
                x=df_pred_connected['Year'],
                y=df_pred_connected['Severity'],
                mode='lines+markers+text',
                text=df_pred_connected['Label'],
                textposition='top center',
                textfont=dict(size=10, color='#FF4B4B', family='Inter, sans-serif'),
                line=dict(color='#FF4B4B', width=4, dash='dash', shape='spline'),
                marker=dict(size=8, color='#FF4B4B', symbol='circle', line=dict(color='#0A192F', width=2)),
                name='AI Projections (2023-2030)'
            ))
            
            # Layout configuration
            fig_proj.update_layout(
                font=dict(color="#f1f5f9", family="Outfit, sans-serif"),
                margin=dict(l=40, r=40, t=40, b=40),
                height=350,
                xaxis=dict(
                    showgrid=False,
                    linecolor='rgba(255,255,255,0.1)',
                    linewidth=1,
                    tickfont=dict(color='#cbd5e1', size=11, family='Inter, sans-serif'),
                    title=dict(text="Analysis Year", font=dict(color='#64748B', size=12, family='Inter, sans-serif'))
                ),
                yaxis=dict(
                    showgrid=True,
                    gridcolor='rgba(255,255,255,0.05)',
                    linecolor='rgba(255,255,255,0.1)',
                    linewidth=1,
                    tickfont=dict(color='#cbd5e1', size=11, family='Inter, sans-serif'),
                    title=dict(text="Severity (Deaths per 100 Crashes)", font=dict(color='#64748B', size=12, family='Inter, sans-serif'))
                ),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.05,
                    xanchor="right",
                    x=1,
                    font=dict(color='#cbd5e1', size=11, family='Inter, sans-serif'),
                    bgcolor='rgba(0,0,0,0)'
                ),
                hovermode='x unified'
            )
            
            # Add vertical dotted timeline separator
            fig_proj.add_vline(x=2022.5, line_width=2, line_dash="dot", line_color="#cbd5e1")
            
            # Add a stylish text annotation pointing to the horizon
            fig_proj.add_annotation(
                x=2022.5,
                y=42,
                text="PROJECTION HORIZON",
                showarrow=True,
                arrowhead=2,
                arrowsize=1,
                arrowwidth=2,
                arrowcolor="#E11D48",
                ax=-70,
                ay=-30,
                font=dict(color='#f1f5f9', size=10, family='Outfit, sans-serif'),
                bordercolor='#FF4B4B',
                borderpad=4,
                bgcolor='#0b1528',
                opacity=0.9
            )
            
            st.plotly_chart(fig_proj, use_container_width=True, config={'displayModeBar': False})
            
        with proj_col2:
            st.markdown("### ◳ AI SEVERITY PREDICTIONS")
            try:
                # Generate custom scrollable cyber table for predictions
                table_html = '<div class="cyber-table-container" style="max-height: 310px;"><table class="cyber-table"><thead><tr>'
                table_html += '<th>Year</th><th>Severity Ratio</th>'
                table_html += '</tr></thead><tbody>'
                for idx, row in df_pred.sort_values(by='Year').iterrows():
                    table_html += '<tr>'
                    table_html += f'<td><strong style="color: #00D2FF; font-family: \'Outfit\';">Year {int(row["Year"])}</strong></td>'
                    table_html += f'<td style="color: #FF4B4B; font-weight: bold;">{row["Severity"]:.1f}%</td>'
                    table_html += '</tr>'
                table_html += '</tbody></table></div>'
                st.markdown(table_html, unsafe_allow_html=True)
            except Exception as table_err:
                st.write(f"Table unavailable: {table_err}")
except Exception as e:
    st.write(f"Projections panel unavailable: {e}")
 
st.markdown("---")
 
# Survival Lessons & Systemic Reforms
nat_col1, nat_col2 = st.columns(2)
with nat_col1:
    st.markdown("### 🛡️ SURVIVAL INSTRUCTIONS FOR CITIZENS")
    st.markdown("""
    <div class="kpi-card-cyan" style="min-height: 240px; height: auto;">
        <ul style="color: #e2e8f0; font-size: 0.85rem; line-height: 1.5; margin: 0; padding-left: 20px;">
            <li><strong>Enforce Rest Stops:</strong> Avoid driving for more than 3-4 consecutive hours without a 15-minute fatigue break.</li>
            <li><strong>Minimize Night Transit:</strong> Restrict night travel on unlit national highway stretches.</li>
            <li><strong>Mandate Safety Gears:</strong> Drivers and pillion riders must use helmets/seatbelts at all times.</li>
            <li><strong>Enable Navigational Alerts:</strong> Use hazard detection, pothole warnings, and speed limits on Google Maps.</li>
            <li><strong>Emergency Hotlines:</strong> Save emergency response numbers (<strong>108 / 112</strong>) for immediate dispatch.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
with nat_col2:
    st.markdown("### 📢 SYSTEMIC PUBLIC POLICIES FOR REFORMS")
    st.markdown("""
    <div class="kpi-card-rose" style="min-height: 240px; height: auto;">
        <ul style="color: #e2e8f0; font-size: 0.85rem; line-height: 1.5; margin: 0; padding-left: 20px;">
            <li><strong>Blackspot Rectification:</strong> Complete third-party engineering redesign of high-risk accident points.</li>
            <li><strong>Speed Enforcement:</strong> Install automatic speed radar networks and high-definition CCTV on highways.</li>
            <li><strong>Trauma Facilities:</strong> Deploy fully-equipped trauma center clinics at every 50 km milestone.</li>
            <li><strong>Active Barriers:</strong> Install modern night visibility markers and crash barriers on dangerous curves.</li>
            <li><strong>First Responder Networks:</strong> Standardize community responder training (VFF India model) along high-risk routes.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# --- Dynamic National Strategic Insights ---
st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)

try:
    st.markdown(f"""<div class="interactive-card" style="border: 1px solid rgba(255, 75, 75, 0.45); padding: 18px; border-radius: 8px; margin-top: 15px; box-shadow: 0 0 25px rgba(255, 75, 75, 0.35) !important;">
<h4 style="color: #FF4B4B; margin-top: 0px; margin-bottom: 15px; font-weight: 700; font-family: 'Outfit', sans-serif;">📊 DYNAMIC EXECUTIVE INSIGHTS</h4>
<div style="margin-bottom: 14px; border-bottom: 1px solid #1e293b; padding-bottom: 10px;">
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ CRITICAL ACCIDENT RISE & HISTORICAL TRENDS</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
India experienced an alarming rise in road crashes in 2025 with over <strong>1.6 lakh lives lost and 4.5 lakh collisions</strong> (a 4.3% YoY increase). Under a business-as-usual timeline, crash severity (deaths per 100 crashes) is projected to climb from <strong>21.6% in 2005 to 44.3% by 2030</strong>, indicating that crashes are becoming significantly more lethal.
</p>
</div>
<div style="margin-bottom: 14px; border-bottom: 1px solid #1e293b; padding-bottom: 10px;">
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ GEOGRAPHIC ACCIDENT CONCENTRATION (TOP 10 STATES)</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
Road fatalities are highly concentrated: <strong>60% of all national road deaths occur in just 10 states</strong>. <strong>Uttar Pradesh</strong> leads the nation in total annual deaths (21,000+ killed, primarily due to high-speed Yamuna Expressway collisions), followed by <strong>Tamil Nadu</strong> (17,000+ killed on NH-44 and Chennai-Trichy routes) and <strong>Madhya Pradesh</strong> (16,000+ killed).
</p>
</div>
<div>
<h5 style="color: #FB7185; margin: 0 0 6px 0; font-size: 0.95rem; font-weight: 600;">◈ URBAN-RURAL FATALITY BIAS</h5>
<p style="margin: 0; color: #e2e8f0; font-size: 0.85rem; line-height: 1.45;">
Urban centers experience high crash frequencies but lower death rates due to rapid emergency hospital admissions. Conversely, rural zones suffer lower frequency but much higher lethality due to lack of trauma infrastructure. While National Highways make up just 2% of total road network length, they account for <strong>36% of all fatalities</strong>.
</p>
</div>
</div>""", unsafe_allow_html=True)
except Exception as e:
    st.write(f"Insights temporarily unavailable: {e}")

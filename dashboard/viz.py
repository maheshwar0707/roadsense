import folium
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Magenta/Pink colorway theme palette
MAGENTA_THEME = ['#E91E63', '#EC407A', '#F48FB1', '#FFD700', '#00FF66', '#8892B0']

def create_base_map(df: pd.DataFrame) -> folium.Map:
    """
    Generates a base Folium Map centered on Chennai with OpenStreetMap tiles.
    """
    m = folium.Map(
        location=[13.0827, 80.2707],
        zoom_start=12,
        tiles='OpenStreetMap'
    )
    return m

def render_map(df: pd.DataFrame) -> folium.Map:
    """
    Plots CircleMarkers for each accident on a Chennai-centered base map.
    """
    m = folium.Map(
        location=[13.0827, 80.2707],
        zoom_start=11,
        tiles='OpenStreetMap'
    )
    
    # Plot only valid coordinates
    df_valid = df.dropna(subset=['Latitude', 'Longitude'])
    for idx, row in df_valid.head(200).iterrows():
        folium.CircleMarker(
            location=[row['Latitude'], row['Longitude']],
            radius=3,
            color='#E91E63',
            fill=True,
            fill_color='#E91E63',
            fill_opacity=0.75
        ).add_to(m)
        
    return m

def plot_monthly_trail(df: pd.DataFrame) -> px.line:
    """
    Plots a monthly line chart 'Monthly Trail' using Magenta/Pink.
    """
    df_copy = df.copy()
    try:
        df_copy['Month'] = pd.to_datetime(df_copy['Date'], errors='coerce').dt.strftime('%b')
    except Exception:
        df_copy['Month'] = 'Jan'
        
    months_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    month_counts = df_copy.groupby('Month').size().reindex(months_order).fillna(0).reset_index(name='Accidents')
    
    fig = px.line(
        month_counts,
        x='Month',
        y='Accidents',
        markers=True,
        color_discrete_sequence=['#E91E63']
    )
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white', family='Outfit', size=11),
        xaxis=dict(
            title=dict(text='Month', font=dict(color='white')),
            tickfont=dict(color='white'),
            showgrid=False
        ),
        yaxis=dict(
            title=dict(text='Accidents Count', font=dict(color='white')),
            tickfont=dict(color='white'),
            gridcolor='rgba(255,255,255,0.05)'
        ),
        margin=dict(l=10, r=10, t=30, b=10)
    )
    return fig

def plot_casualties_by_road_type(df: pd.DataFrame) -> px.bar:
    """
    Plots a horizontal bar chart of casualties sum grouped by Road Type.
    """
    df_copy = df.copy()
    if 'Road_Type' not in df_copy.columns:
        df_copy['Road_Type'] = 'Single carriageway'
    if 'Number_of_Casualties' not in df_copy.columns:
        df_copy['Number_of_Casualties'] = 1
        
    road_counts = df_copy.groupby('Road_Type')['Number_of_Casualties'].sum().reset_index(name='Casualties')
    road_counts = road_counts.sort_values(by='Casualties', ascending=True)
    
    fig = px.bar(
        road_counts,
        x='Casualties',
        y='Road_Type',
        orientation='h',
        color_discrete_sequence=['#EC407A']
    )
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white', family='Outfit', size=11),
        xaxis=dict(
            title=dict(text='Casualties', font=dict(color='white')),
            tickfont=dict(color='white'),
            showgrid=False,
            gridcolor='rgba(255,255,255,0.05)'
        ),
        yaxis=dict(
            title=dict(text='Road Type', font=dict(color='white')),
            tickfont=dict(color='white'),
            showgrid=False
        ),
        margin=dict(l=10, r=10, t=30, b=10)
    )
    return fig

def plot_urban_vs_rural(df: pd.DataFrame) -> px.pie:
    """
    Plots a Donut chart for Urban vs Rural accidents.
    """
    df_copy = df.copy()
    if 'Urban_or_Rural_Area' not in df_copy.columns:
        df_copy['Urban_or_Rural_Area'] = 1
        
    area_labels = {1: "Urban", 2: "Rural", 3: "Unallocated"}
    df_copy['Area'] = df_copy['Urban_or_Rural_Area'].map(area_labels).fillna("Other")
    ur_counts = df_copy['Area'].value_counts().reset_index()
    ur_counts.columns = ['Area', 'Count']
    
    fig = px.pie(
        ur_counts,
        names='Area',
        values='Count',
        hole=0.5,
        color_discrete_sequence=MAGENTA_THEME
    )
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='#0E1117',
        font=dict(color='white', family='Outfit', size=11),
        margin=dict(l=10, r=10, t=30, b=10),
        legend=dict(orientation="h", y=-0.1, x=0.5, xanchor="center")
    )
    return fig

def plot_light_conditions(df: pd.DataFrame) -> px.pie:
    """
    Plots a Donut chart for Light Conditions.
    """
    df_copy = df.copy()
    if 'Light_Conditions' not in df_copy.columns:
        df_copy['Light_Conditions'] = 'Daylight'
        
    light_counts = df_copy['Light_Conditions'].value_counts().reset_index()
    light_counts.columns = ['Light', 'Count']
    
    fig = px.pie(
        light_counts,
        names='Light',
        values='Count',
        hole=0.5,
        color_discrete_sequence=MAGENTA_THEME
    )
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='#0E1117',
        font=dict(color='white', family='Outfit', size=11),
        margin=dict(l=10, r=10, t=30, b=10),
        legend=dict(orientation="h", y=-0.1, x=0.5, xanchor="center")
    )
    return fig

def plot_historical_trends(df):
    # Simple, clean area chart
    fig = px.area(df, x='Year', y='Total_Accidents', title='Historical Trend')
    fig.update_layout(template='plotly_dark')
    return fig

def plot_risk_gauge(risk_value: float) -> go.Figure:
    """
    Generates a Plotly gauge chart for the simulated risk index.
    """
    if risk_value < 35:
        bar_color = "#00FF66"
    elif risk_value <= 70:
        bar_color = "#FFD700"
    else:
        bar_color = "#E91E63"
        
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_value,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Simulated Risk Index", 'font': {'color': 'white', 'family': 'Outfit', 'size': 16}},
        number={'suffix': "%", 'font': {'color': 'white', 'family': 'Outfit', 'size': 24}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "white"},
            'bar': {'color': bar_color},
            'bgcolor': "rgba(0,0,0,0)",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 35], 'color': 'rgba(0, 255, 102, 0.15)'},
                {'range': [35, 70], 'color': 'rgba(255, 215, 0, 0.15)'},
                {'range': [70, 100], 'color': 'rgba(233, 30, 99, 0.15)'}
            ],
            'threshold': {
                'line': {'color': "white", 'width': 4},
                'thickness': 0.75,
                'value': risk_value
            }
        }
    ))
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font={'color': 'white', 'family': 'Outfit'},
        height=280,
        margin=dict(l=30, r=30, t=50, b=20)
    )
    return fig

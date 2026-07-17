import pandas as pd
import streamlit as st
import os

@st.cache_data
def load_data():
    """
    Ingests and processes the Tamil Nadu district-level accident dataset.
    Generates representative mock data matching the exact columns requested.
    """
    districts = ['Chennai', 'Coimbatore', 'Madurai', 'Trichy', 'Salem', 'Tirunelveli', 'Vellore', 'Erode', 'Thanjavur', 'Kanchipuram']
    lats = [13.0827, 11.0168, 9.9252, 10.7905, 11.6643, 8.7139, 12.9165, 11.3410, 10.7870, 12.8342]
    lons = [80.2707, 76.9558, 78.1198, 78.7047, 78.1460, 77.7567, 79.1325, 77.7172, 79.1378, 79.7036]
    
    data = []
    import random
    random.seed(42)
    for i, dist in enumerate(districts):
        # 2020
        total_20 = random.randint(1200, 4800)
        fatal_20 = int(total_20 * random.uniform(0.2, 0.35))
        non_fatal_20 = total_20 - fatal_20
        
        # 2021
        total_21 = int(total_20 * random.uniform(0.9, 1.15))
        fatal_21 = int(total_21 * random.uniform(0.2, 0.35))
        non_fatal_21 = total_21 - fatal_21
        
        # Vehicle split 2021 deaths (sum equals fatal_21 approximately)
        w2 = int(fatal_21 * 0.40)
        lorries = int(fatal_21 * 0.25)
        buses = int(fatal_21 * 0.15)
        cars = int(fatal_21 * 0.15)
        others = fatal_21 - (w2 + lorries + buses + cars)
        
        data.append({
            'district': dist,
            'latitude': lats[i],
            'longitude': lons[i],
            'total_accidents_2020': total_20,
            'total_accidents_2021': total_21,
            'fatal_accidents_2020': fatal_20,
            '2021_fatal': fatal_21,
            'non_fatal_accidents_2020': non_fatal_20,
            'non_fatal_accidents_2021': non_fatal_21,
            'death_by_twowheelers_2021': w2,
            'death_by_lorries_2021': lorries,
            'death_by_buses_2021': buses,
            'death_by_carsjeeps_2021': cars,
            'death_by_others_2021': others
        })
        
    df = pd.DataFrame(data)
    df['total_accidents'] = df['total_accidents_2020'] + df['total_accidents_2021']
    return df

def get_filtered_data(district_name):
    """
    Returns filtered dataset context.
    If input is "All", returns the full DataFrame.
    If input is a district name, filters by the district column.
    """
    df = load_data()
    if district_name == "All" or not district_name:
        return df
    else:
        return df[df['district'] == district_name]

def apply_custom_css():
    """
    Applies custom CSS overrides to Streamlit to enforce a tight, high-contrast Dark theme.
    """
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
        
        /* Global Base CSS */
        .stApp {
            background-color: #0A192F;
            color: #e2e8f0;
            font-family: 'Outfit', 'Inter', sans-serif;
        }
        
        /* Sidebar layout styling */
        [data-testid="stSidebar"] {
            background-color: #0d1e36 !important;
            border-right: 2px solid #FF4B4B;
        }
        
        /* Tighten page margins and remove unnecessary padding */
        div.block-container {
            padding-top: 1.5rem !important;
            padding-bottom: 1.5rem !important;
            max-width: 95% !important;
        }
        
        /* Neon glow container overrides */
        div[data-testid="stVerticalBlock"] > div:has(div[data-testid="stContainer"]) {
            border: 1px solid rgba(255, 75, 75, 0.3) !important;
            box-shadow: 0 0 10px rgba(255, 75, 75, 0.15) !important;
            border-radius: 8px !important;
            padding: 12px !important;
            background-color: #0b1528 !important;
        }
        
        /* Sidebar selectbox alignment adjustments */
        [data-testid="stSidebar"] div.element-container {
            margin-top: 0px !important;
            margin-bottom: 5px !important;
        }
    </style>
    """, unsafe_allow_html=True)

def calculate_predictive_risk(inputs: dict) -> float:
    """
    Calculates the accident risk index safely using the command center weights model.
    """
    try:
        speed_score = {'Low': 30, 'Medium': 60, 'High': 90}.get(inputs.get('Speed', 'Medium'), 60)
        time_score = {'Morning': 30, 'Afternoon': 40, 'Evening': 70, 'Night': 90}.get(inputs.get('Time', 'Morning'), 40)
        weather_score = {'Clear': 10, 'Rainy': 50, 'Foggy': 80, 'Snowy': 100}.get(inputs.get('Weather', 'Clear'), 10)
        vehicle_score = {'Car': 40, 'Bike': 85, 'Truck': 75, 'Bus': 50}.get(inputs.get('Vehicle', 'Car'), 40)
        area_score = {'Urban': 80, 'Rural': 55, 'Highway': 70}.get(inputs.get('Area', 'Highway'), 70)
        age_score = {'18-25': 80, '26-40': 40, '41-60': 50, '60+': 70}.get(inputs.get('Age', '26-40'), 50)
        gender_score = {'Male': 60, 'Female': 40, 'Other': 50}.get(inputs.get('Gender', 'Male'), 50)

        # Weighted calculation summing to 1.0 weight
        total_risk = (
            (speed_score * 0.20) +
            (weather_score * 0.15) +
            (time_score * 0.15) +
            (vehicle_score * 0.15) +
            (area_score * 0.15) +
            (age_score * 0.10) +
            (gender_score * 0.10)
        )
        return float(total_risk)
    except Exception as e:
        return 45.0

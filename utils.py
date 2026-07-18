import pandas as pd
import streamlit as st
import os

@st.cache_data
def load_data():
    """
    State-level longitudinal dataset (1993-2025)
    """
    data = {
        'Year': [
            1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 
            2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 
            2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 
            2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025
        ],
        'Fatal_Accidents': [
            6528, 7027, 7974, 8079, 7947, 8510, 8734, 8269, 8579, 9012, 8393, 
            8733, 8844, 10055, 11034, 11813, 12727, 14241, 14359, 15072, 14504, 
            14165, 14524, 16092, 16899, 17387, 17196, 13868, 14747, 17080, 17526, 17640, 17551
        ],
        'Grievous_Accidents': [
            3562, 4199, 4440, 4474, 4542, 6562, 5276, 5278, 5442, 5830, 5163, 
            4875, 5214, 4630, 4498, 4426, 4448, 4613, 4619, 4851, 4715, 5375, 
            7388, 6262, 27927, 29697, 27255, 18653, 20743, 20752, 23686, 24985, 21481
        ],
        'Minor_Accidents': [
            17957, 18950, 21661, 22151, 23362, 23862, 27231, 29137, 30963, 32183, 31600, 
            33222, 34669, 36262, 39494, 39193, 39676, 42320, 42766, 44604, 44158, 45100, 
            44880, 46908, 19404, 18190, 16509, 16259, 18896, 24825, 24555, 23675, 30941
        ],
        'Non_Injury_Accidents': [
            6878, 6861, 7610, 7493, 8352, 7789, 6845, 6239, 6994, 6478, 5869, 
            5678, 5151, 4198, 4114, 4977, 3943, 3822, 4129, 3230, 2861, 2610, 
            2267, 2169, 2533, 2005, 1725, 1064, 1297, 1448, 1446, 1226, 943
        ],
        'Total_Accidents': [
            34925, 37037, 41685, 42197, 44203, 46723, 48086, 48923, 51978, 53503, 51025, 
            52508, 53878, 55145, 59140, 60409, 60794, 64996, 65873, 67757, 66238, 67250, 
            67250, 71431, 66763, 67279, 62685, 49844, 55682, 64105, 67213, 67526, 70916
        ],
        'Persons_Killed': [
            7349, 7798, 8773, 9028, 8755, 9801, 9653, 9300, 9571, 9939, 9275, 
            9507, 9760, 11009, 12036, 12784, 13746, 15409, 15422, 16175, 15563, 15190, 
            15642, 17218, 17918, 18392, 18129, 14527, 15384, 17884, 18347, 18449, 18274
        ],
        'Persons_Injured': [
            5100, 6091, 6380, 7383, 6567, 8525, 7287, 8496, 8354, 8697, 8557, 
            7642, 7815, 6833, 6873, 6696, 6721, 6844, 6573, 6972, 6513, 7381, 
            9400, 8421, 35488, 37664, 34181, 22593, 23143, 22732, 26371, 27245, 22946
        ]
    }
    return pd.DataFrame(data)

@st.cache_data
def load_chennai_data():
    """
    Chennai-specific road crashes dataset (1998-2025)
    """
    data = {
        'Year': [
            1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 
            2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 
            2020, 2021, 2022, 2023, 2024, 2025
        ],
        'Total_Accidents': [
            5203, 4644, 5166, 5242, 3635, 4202, 4873, 4896, 5817, 7570, 6823, 
            5060, 5133, 6566, 9663, 9710, 9465, 7328, 7486, 7721, 7806, 6881, 
            4390, 5035, 3453, 3654, 3763, 4104
        ],
        'Persons_Killed': [
            724, 681, 590, 638, 474, 529, 575, 561, 1106, 1146, 888, 598, 621, 
            929, 1401, 1247, 1046, 886, 1183, 1382, 1371, 1324, 911, 999, 507, 
            504, 543, 500
        ],
        'Fatal_Accidents': [
            561, 575, 574, 611, 461, 509, 560, 550, 1082, 1110, 859, 582, 604, 
            906, 1367, 1215, 1020, 859, 1155, 1352, 1336, 1290, 886, 976, 499, 
            499, 533, 493
        ]
    }
    return pd.DataFrame(data)

@st.cache_data
def load_district_data():
    """
    District-wise Road Accidents 2021-2023 dataset
    """
    data = {
        'District': [
            'ARIYALUR', 'CHENGALPATTU', 'CHENNAI CITY', 'COIMBATORE', 'CUDDALORE', 
            'DHARMAPURI', 'DINDIGUL', 'ERODE', 'KALLAKURICHI', 'KANCHEEPURAM', 
            'KANNIYAKUMARI', 'KARUR', 'KRISHNAGIRI', 'MADURAI', 'MYILADUTHURAI', 
            'NAGAPATTINAM', 'NAMAKKAL', 'PERAMBALUR', 'PUDUKKOTTAI', 'RAMANATHAPURAM', 
            'RANIPET', 'SALEM', 'SIVAGANGAI', 'TENKASI', 'THANJAVUR', 'THE NILGIRIS', 
            'THENI', 'THIRUVALLUR', 'THIRUVARUR', 'THOOTHUKUDI', 'TIRUCHIRAPALLI', 
            'TIRUNELVELI', 'TIRUPATHUR', 'TIRUPPUR', 'TIRUVANNAMALAI', 'VELLORE', 
            'VILLUPURAM', 'VIRUDHUNAGAR'
        ],
        'Accidents_2021': [
            545, 1614, 5035, 2792, 2927, 1240, 1747, 1852, 1070, 910, 1225, 1111, 
            1734, 2283, 660, 1024, 1734, 511, 1369, 1107, 833, 2606, 961, 979, 
            1849, 210, 960, 1274, 621, 1253, 1953, 1280, 709, 2703, 1435, 819, 
            2131, 1276
        ],
        'Deaths_2021': [
            174, 472, 999, 841, 550, 317, 539, 525, 275, 240, 321, 413, 589, 711, 
            153, 225, 422, 173, 380, 335, 242, 721, 337, 237, 431, 33, 239, 331, 
            168, 394, 643, 359, 226, 798, 522, 246, 520, 436
        ],
        'Accidents_2023': [
            584, 3402, 3654, 3657, 3121, 1420, 2296, 2396, 1166, 1039, 1471, 1132, 
            2142, 2660, 771, 529, 2089, 529, 1681, 1310, 911, 3199, 1244, 1117, 
            2327, 213, 1177, 2624, 893, 1440, 2426, 1531, 622, 3294, 1913, 992, 
            2591, 1650
        ],
        'Deaths_2023': [
            190, 936, 504, 1044, 585, 343, 755, 687, 327, 297, 350, 362, 656, 890, 
            146, 134, 584, 188, 447, 426, 283, 797, 392, 252, 609, 75, 327, 730, 
            227, 486, 720, 415, 217, 875, 697, 328, 564, 502
        ]
    }
    return pd.DataFrame(data)

@st.cache_data
def load_offence_data():
    """
    Traffic Offence volumes for 2023
    """
    data = {
        'Offence': ['Speeding', 'Over Load', 'Carrying Persons', 'Mobile Phone', 'Drunken Driving', 'Red Light Jumping'],
        'Cases': [15244, 4565, 7249, 15439, 5094, 17886]
    }
    return pd.DataFrame(data)

def get_district_coordinates():
    return {
        'COIMBATORE': [11.0168, 76.9558],
        'MADURAI': [9.9252, 78.1198],
        'CHENGALPATTU': [12.6841, 79.9786],
        'CHENNAI CITY': [13.0827, 80.2707],
        'CUDDALORE': [11.7480, 79.7714],
        'DHARMAPURI': [12.1275, 78.1582],
        'DINDIGUL': [10.3673, 77.9803],
        'ERODE': [11.3410, 77.7172],
        'KALLAKURICHI': [11.7380, 78.9625],
        'KANCHEEPURAM': [12.8342, 79.7036],
        'KANNIYAKUMARI': [8.0883, 77.5385],
        'KARUR': [10.9601, 78.0766],
        'KRISHNAGIRI': [12.5186, 78.2137],
        'MYILADUTHURAI': [11.1030, 79.6521],
        'NAGAPATTINAM': [10.7656, 79.8427],
        'NAMAKKAL': [11.2189, 78.1672],
        'PERAMBALUR': [11.2342, 78.8821],
        'PUDUKKOTTAI': [10.3797, 78.8242],
        'RAMANATHAPURAM': [9.3639, 78.8395],
        'RANIPET': [12.9272, 79.3328],
        'SALEM': [11.6643, 78.1460],
        'SIVAGANGAI': [9.8433, 78.4809],
        'TENKASI': [8.9591, 77.3148],
        'THANJAVUR': [10.7870, 79.1378],
        'THE NILGIRIS': [11.4102, 76.6950],
        'THENI': [10.0104, 77.4768],
        'THIRUVALLUR': [13.1437, 79.9079],
        'THIRUVARUR': [10.7661, 79.6344],
        'THOOTHUKUDI': [8.7642, 78.1348],
        'TIRUCHIRAPALLI': [10.7905, 78.7047],
        'TIRUNELVELI': [8.7139, 77.7567],
        'TIRUPATHUR': [12.4934, 78.5678],
        'TIRUPPUR': [11.1085, 77.3411],
        'TIRUVANNAMALAI': [12.2274, 79.0500],
        'VELLORE': [12.9165, 79.1325],
        'VILLUPURAM': [11.9401, 79.4861],
        'VIRUDHUNAGAR': [9.5680, 77.9624]
    }

@st.cache_data
def calculate_district_risk_index(district_name):
    """
    Calculates the Regional Danger Index (RDI) for a given district.
    Based on accidents volume relative to average, and severity ratio relative to state average.
    Returns a multiplier around 1.0.
    """
    df_dist = load_district_data()
    if df_dist.empty or district_name not in df_dist['District'].values:
        return 1.0, 0
        
    # Calculate ranks based on total 2023 accidents
    df_dist['Rank'] = df_dist['Accidents_2023'].rank(ascending=False, method='min').astype(int)
    dist_rank = int(df_dist.loc[df_dist['District'] == district_name, 'Rank'].values[0])
    
    # Calculations for RDI
    total_accidents = df_dist['Accidents_2023'].sum()
    total_deaths = df_dist['Deaths_2023'].sum()
    avg_accidents = total_accidents / len(df_dist)
    state_severity = total_deaths / total_accidents
    
    row = df_dist[df_dist['District'] == district_name]
    dist_acc = row['Accidents_2023'].values[0]
    dist_deaths = row['Deaths_2023'].values[0]
    
    dist_severity = dist_deaths / dist_acc if dist_acc > 0 else 0
    
    acc_share = dist_acc / avg_accidents
    sev_mult = dist_severity / state_severity if state_severity > 0 else 1.0
    
    # Combined index weighted 50/50
    rdi = (acc_share * 0.5) + (sev_mult * 0.5)
    
    # Bound the multiplier between 0.5 and 1.8 to prevent extreme values
    rdi = max(0.5, min(1.8, rdi))
    
    return rdi, dist_rank

@st.cache_data
def load_unified_data(selected_state="Tamil Nadu"):
    """
    Creates a unified district-by-year dataset to prevent disjointed data sources.
    For each district and year (1993-2025), scales the state-wide longitudinal totals
    using the district shares to ensure 100% mathematical consistency.
    """
    df_long = load_data() if selected_state == "Tamil Nadu" else load_chennai_data()
    df_dist = load_district_data()
    coords = get_district_coordinates()
    
    # Calculate shares of each district in 2023 (excluding Total)
    total_dist_acc = df_dist['Accidents_2023'].sum()
    total_dist_deaths = df_dist['Deaths_2023'].sum()
    
    rows = []
    for _, dist_row in df_dist.iterrows():
        dist_name = dist_row['District']
        lat, lon = coords.get(dist_name, [11.0, 78.5])
        
        acc_share = dist_row['Accidents_2023'] / total_dist_acc
        death_share = dist_row['Deaths_2023'] / total_dist_deaths
        
        for _, yr_row in df_long.iterrows():
            year = int(yr_row['Year'])
            yr_acc = yr_row['Total_Accidents']
            yr_killed = yr_row['Persons_Killed']
            yr_fatal_acc = yr_row['Fatal_Accidents'] if 'Fatal_Accidents' in yr_row else int(yr_killed * 0.95)
            
            rows.append({
                'Year': year,
                'District': dist_name,
                'Accidents': int(round(yr_acc * acc_share)),
                'Fatalities': int(round(yr_killed * death_share)),
                'Fatal_Accidents': int(round(yr_fatal_acc * death_share)),
                'Latitude': lat,
                'Longitude': lon
            })
            
    return pd.DataFrame(rows)

def apply_custom_css():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
        .stApp {
            background-color: #0A192F;
            color: #e2e8f0;
            font-family: 'Outfit', 'Inter', sans-serif;
        }
        [data-testid="stSidebar"] {
            background-color: #0d1e36 !important;
            border-right: 2px solid #FF4B4B;
        }
        div.block-container {
            padding-top: 1.5rem !important;
            padding-bottom: 1.5rem !important;
            max-width: 95% !important;
        }
        div[data-testid="stVerticalBlock"] > div:has(div[data-testid="stContainer"]) {
            border: 1px solid rgba(255, 75, 75, 0.3) !important;
            box-shadow: 0 0 10px rgba(255, 75, 75, 0.15) !important;
            border-radius: 8px !important;
            padding: 12px !important;
            background-color: #0b1528 !important;
        }
    </style>
    """, unsafe_allow_html=True)

def calculate_predictive_risk(inputs: dict, rdi: float = 1.0) -> float:
    try:
        speed_score = {'Low': 5, 'Medium': 15, 'High': 35}.get(inputs.get('Speed', 'Medium'), 15)
        time_score = {'Morning': 5, 'Afternoon': 8, 'Evening': 20, 'Night': 30}.get(inputs.get('Time', 'Morning'), 8)
        weather_score = {'Clear': 2, 'Rainy': 15, 'Foggy': 25, 'Snowy': 35}.get(inputs.get('Weather', 'Clear'), 2)
        vehicle_score = {'Car': 10, 'Bike': 28, 'Truck': 22, 'Bus': 14}.get(inputs.get('Vehicle', 'Car'), 10)
        area_score = {'Urban': 25, 'Rural': 12, 'Highway': 20}.get(inputs.get('Area', 'Highway'), 20)
        age_score = {'18-25': 25, '26-40': 10, '41-60': 15, '60+': 20}.get(inputs.get('Age', '26-40'), 10)
        gender_score = {'Male': 15, 'Female': 8, 'Other': 12}.get(inputs.get('Gender', 'Male'), 15)
        
        base_risk = (
            (speed_score * 0.20) +
            (weather_score * 0.15) +
            (time_score * 0.15) +
            (vehicle_score * 0.15) +
            (area_score * 0.15) +
            (age_score * 0.10) +
            (gender_score * 0.10)
        )
        
        # Apply the Regional Danger Index multiplier
        final_risk = base_risk * rdi
        return float(max(0.0, min(100.0, final_risk)))
    except Exception:
        return 12.0

def calculate_risk_factors(inputs: dict, rdi: float = 1.0):
    try:
        speed_score = {'Low': 5, 'Medium': 15, 'High': 35}.get(inputs.get('Speed', 'Medium'), 15)
        time_score = {'Morning': 5, 'Afternoon': 8, 'Evening': 20, 'Night': 30}.get(inputs.get('Time', 'Morning'), 8)
        weather_score = {'Clear': 2, 'Rainy': 15, 'Foggy': 25, 'Snowy': 35}.get(inputs.get('Weather', 'Clear'), 2)
        vehicle_score = {'Car': 10, 'Bike': 28, 'Truck': 22, 'Bus': 14}.get(inputs.get('Vehicle', 'Car'), 10)
        area_score = {'Urban': 25, 'Rural': 12, 'Highway': 20}.get(inputs.get('Area', 'Highway'), 20)
        age_score = {'18-25': 25, '26-40': 10, '41-60': 15, '60+': 20}.get(inputs.get('Age', '26-40'), 10)
        gender_score = {'Male': 15, 'Female': 8, 'Other': 12}.get(inputs.get('Gender', 'Male'), 15)
        
        contribs = [
            (f"Speed Limit: {inputs.get('Speed')}", speed_score * 0.20),
            (f"Weather: {inputs.get('Weather')}", weather_score * 0.15),
            (f"Travel Time: {inputs.get('Time')}", time_score * 0.15),
            (f"Vehicle Type: {inputs.get('Vehicle')}", vehicle_score * 0.15),
            (f"Roadway Area: {inputs.get('Area')}", area_score * 0.15),
            (f"Driver Age: {inputs.get('Age')}", age_score * 0.10),
            (f"Driver Gender: {inputs.get('Gender')}", gender_score * 0.10)
        ]
        
        base_risk = sum(c[1] for c in contribs)
        final_risk = base_risk * rdi
        
        scaled_contribs = []
        for name, base_val in contribs:
            scaled_contribs.append({'name': name, 'impact': base_val * rdi})
            
        if rdi != 1.0:
            location_impact = base_risk * (rdi - 1.0)
            scaled_contribs.append({'name': f"Regional Danger Index multiplier ({rdi:.2f}x)", 'impact': location_impact})
            
        scaled_contribs = sorted(scaled_contribs, key=lambda x: x['impact'], reverse=True)
        return float(max(0.0, min(100.0, final_risk))), scaled_contribs
    except Exception:
        return 12.0, []



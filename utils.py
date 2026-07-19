import pandas as pd
import streamlit as st
import os
import joblib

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
def get_state_coordinates():
    return {
        "Andhra Pradesh": [15.9129, 79.7400],
        "Arunachal Pradesh": [28.2180, 94.7278],
        "Assam": [26.2006, 92.9376],
        "Bihar": [25.0961, 85.3131],
        "Chhattisgarh": [21.2787, 81.8661],
        "Goa": [15.2993, 74.1240],
        "Gujarat": [22.2587, 71.1924],
        "Haryana": [29.0588, 76.0856],
        "Himachal Pradesh": [31.1048, 77.1734],
        "Jharkhand": [23.6102, 85.2799],
        "Karnataka": [15.3173, 75.7139],
        "Kerala": [10.8505, 76.2711],
        "Madhya Pradesh": [22.9734, 78.6569],
        "Maharashtra": [19.7515, 75.7139],
        "Manipur": [24.6637, 93.9063],
        "Meghalaya": [25.4670, 91.3662],
        "Mizoram": [23.1645, 92.9376],
        "Nagaland": [26.1584, 94.5624],
        "Odisha": [20.9517, 85.0985],
        "Punjab": [31.1471, 75.3412],
        "Rajasthan": [27.0238, 74.2179],
        "Sikkim": [27.5330, 88.5122],
        "Tamil Nadu": [11.1271, 78.6569],
        "Telangana": [18.1124, 79.0193],
        "Tripura": [23.9408, 91.9882],
        "Uttarakhand": [30.0668, 79.0193],
        "Uttar Pradesh": [26.8467, 80.9462],
        "West Bengal": [22.9868, 87.8550],
        "Andaman and Nicobar Islands": [11.7401, 92.6586],
        "Chandigarh": [30.7333, 76.7794],
        "Dadra and Nagar Haveli and Daman and Diu": [20.1809, 73.0169],
        "Delhi": [28.6139, 77.2090],
        "Jammu and Kashmir": [33.7782, 76.5762],
        "Ladakh": [34.1526, 77.5771],
        "Lakshadweep": [10.5667, 72.6417],
        "Puducherry": [11.9416, 79.8083]
    }

@st.cache_data
def load_state_safety_data():
    """Loads cleaned state-wise road safety dataset (2019-2024)."""
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "india_state_road_stats_2019_2024.csv")
    if os.path.exists(csv_path):
        return pd.read_csv(csv_path)
    return pd.DataFrame(columns=['State', 'Year', 'Accidents', 'Fatalities', 'Fatal_Accidents'])

@st.cache_data
def load_collision_data():
    """Loads the road accidents classified by type of collision (2023-2024)."""
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "type_of_collision_2024.csv")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        # Filter out % share and Total rows
        df = df[~df['Type of collision'].astype(str).str.contains('% share', case=False, na=False)]
        df = df[df['Type of collision'] != 'Total']
        
        # Clean numeric columns (remove commas and convert to float/int)
        num_cols = ['2023-Accidents', '2023-Killed', '2023-injured', '2024-Accidents', '2024-Killed', '2024-injured']
        for col in num_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.replace(',', '').str.replace('"', '').str.strip()
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)
        return df
    return pd.DataFrame(columns=['Type of collision', '2023-Accidents', '2023-Killed', '2023-injured', '2024-Accidents', '2024-Killed', '2024-injured'])

@st.cache_data
def load_violation_data():
    """Loads the road accidents by type of violation (2023-2024)."""
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "type_of_violation_2024.csv")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df = df[~df['Category'].astype(str).str.contains('share', case=False, na=False)]
        df = df[df['Category'] != 'All India']
        num_cols = ['2023-Accidents', '2023-Killed', '2023-injured', '2024-Accidents', '2024-Killed', '2024-injured']
        for col in num_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.replace(',', '').str.replace('"', '').str.strip()
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)
        return df
    return pd.DataFrame()

@st.cache_data
def load_license_data():
    """Loads the road accidents by type of license (2020-2024)."""
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "type_of_license_2024.csv")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df = df[~df['Type of license'].astype(str).str.contains('share', case=False, na=False)]
        df = df[df['Type of license'] != 'Total']
        for year in ['2020', '2021', '2022', '2023', '2024']:
            if year in df.columns:
                df[year] = df[year].astype(str).str.replace(',', '').str.replace('"', '').str.strip()
                df[year] = pd.to_numeric(df[year], errors='coerce').fillna(0).astype(int)
        return df
    return pd.DataFrame()

@st.cache_data
def load_safety_device_data():
    """Loads safety device absence stats (2024)."""
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "absence_of_safety_devices_2024.csv")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df = df[~df['Category'].astype(str).str.contains('share', case=False, na=False)]
        df = df[df['Category'] != 'Total']
        num_cols = ['No Helmet - Killed', 'No Helmet - Injured', 'No Seat belt - killed', 'No seat belt - injured']
        for col in num_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.replace(',', '').str.replace('"', '').str.strip()
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)
        return df
    return pd.DataFrame()

@st.cache_data
def load_road_user_data():
    """Loads fatalities by road user (2023-2024)."""
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "crash_fatalities_by_road_user_2024.csv")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df = df[~df['Road-user category'].astype(str).str.contains('share', case=False, na=False)]
        df = df[df['Road-user category'] != 'Total']
        num_cols = ['Persons killed 2023', 'Persons killed 2024']
        for col in num_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.replace(',', '').str.replace('"', '').str.strip()
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)
        return df
    return pd.DataFrame()

@st.cache_data
def load_density_data():
    """Loads accident rates, registrations and road density (2014-2024)."""
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "accident_rate_registered_vehicles_2024.csv")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df = df[df['Year'].notna() & (df['Year'] != 'CAGR 2014/2024') & (df['Year'] != 'NA') & (df['Year'] != '(P)')]
        df['Year'] = pd.to_numeric(df['Year'], errors='coerce').astype(int)
        return df
    return pd.DataFrame()

@st.cache_data
def load_large_cities_data():
    """Loads large cities road safety statistics (2023-2024)."""
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "large_cities_road_stats_2024.csv")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        num_cols = ['2023 Accidents', '2024 Accidents', '2023 Killed', '2024 Killed']
        for col in num_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.replace(',', '').str.replace('"', '').str.strip()
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)
        return df
    return pd.DataFrame()

@st.cache_data
def calculate_district_risk_index(district_name, active_state="Tamil Nadu"):
    """
    Calculates the Danger Index (RDI) for a given district.
    Returns a multiplier around 1.0 and ranking context.
    """
    # Fetch unified data for the active state
    df_state_data = load_unified_data(active_state)
    if df_state_data.empty:
        return 1.0, 0
        
    # Get the latest year available in the data
    latest_year = df_state_data['Year'].max()
    df_latest = df_state_data[df_state_data['Year'] == latest_year].copy()
    
    if df_latest.empty or district_name not in df_latest['District'].values:
        return 1.0, 0
        
    # Calculate ranks based on accidents
    df_latest['Rank'] = df_latest['Accidents'].rank(ascending=False, method='min').astype(int)
    dist_rank = int(df_latest.loc[df_latest['District'] == district_name, 'Rank'].values[0])
    
    total_accidents = df_latest['Accidents'].sum()
    total_deaths = df_latest['Fatalities'].sum()
    avg_accidents = total_accidents / len(df_latest)
    state_severity = total_deaths / total_accidents if total_accidents > 0 else 0
    
    row = df_latest[df_latest['District'] == district_name]
    dist_acc = row['Accidents'].values[0]
    dist_deaths = row['Fatalities'].values[0]
    
    dist_severity = dist_deaths / dist_acc if dist_acc > 0 else 0
    acc_share = dist_acc / avg_accidents
    sev_mult = dist_severity / state_severity if state_severity > 0 else 1.0
    
    rdi = (acc_share * 0.5) + (sev_mult * 0.5)
    rdi = max(0.5, min(1.8, rdi))
    
    return rdi, dist_rank

@st.cache_data
def load_unified_data(selected_state="Tamil Nadu"):
    """
    Creates a unified district/state-by-year dataset.
    For Tamil Nadu, scales state-wide longitudinal totals (1993-2025) using district shares.
    For all other states/UTs, loads the actual cleaned 2019-2023 state-wise statistics and
    distributes them realistically among districts.
    """
    if selected_state == "All India":
        df_states = load_state_safety_data()
        coords_map = get_state_coordinates()
        rows = []
        for _, row in df_states.iterrows():
            state_name = row['State']
            lat, lon = coords_map.get(state_name, [20.0, 78.0])
            rows.append({
                'Year': int(row['Year']),
                'District': state_name.upper(),
                'Accidents': int(row['Accidents']),
                'Fatalities': int(row['Fatalities']),
                'Fatal_Accidents': int(row['Fatal_Accidents']),
                'Latitude': lat,
                'Longitude': lon
            })
        return pd.DataFrame(rows)

    if selected_state == "Tamil Nadu":
        # Tamil Nadu local logic
        df_long = load_data()
        df_dist = load_district_data()
        coords = get_district_coordinates()
        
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

    # For other states/UTs:
    df_states = load_state_safety_data()
    df_selected = df_states[df_states['State'] == selected_state].copy()
    
    if df_selected.empty:
        return pd.DataFrame(columns=['Year', 'District', 'Accidents', 'Fatalities', 'Fatal_Accidents', 'Latitude', 'Longitude'])
    
    # Define realistic districts for key states (Kerala, Maharashtra, Rajasthan, Karnataka, etc.)
    state_districts = {
        "Kerala": [
            ("Alappuzha", 9.4981, 76.3388, 0.06),
            ("Ernakulam", 9.9816, 76.2999, 0.15),
            ("Idukki", 9.8500, 76.9700, 0.04),
            ("Kannur", 11.8745, 75.3704, 0.06),
            ("Kasaragod", 12.5102, 74.9852, 0.03),
            ("Kollam", 8.8932, 76.6141, 0.08),
            ("Kottayam", 9.5916, 76.5221, 0.06),
            ("Kozhikode", 11.2588, 75.7804, 0.08),
            ("Malappuram", 11.0735, 76.0740, 0.10),
            ("Palakkad", 10.7867, 76.6547, 0.08),
            ("Pathanamthitta", 9.2648, 76.7870, 0.04),
            ("Thiruvananthapuram", 8.5241, 76.9366, 0.11),
            ("Thrissur", 10.5276, 76.2144, 0.09),
            ("Wayanad", 11.6854, 76.1320, 0.02)
        ],
        "Maharashtra": [
            ("Mumbai City", 19.0760, 72.8777, 0.22),
            ("Pune", 18.5204, 73.8567, 0.18),
            ("Nagpur", 21.1458, 79.0882, 0.12),
            ("Thane", 19.2183, 72.9781, 0.15),
            ("Nashik", 19.9975, 73.7898, 0.09),
            ("Aurangabad", 19.8762, 75.3433, 0.08),
            ("Solapur", 17.6599, 75.9064, 0.06),
            ("Kolhapur", 16.7050, 74.2433, 0.05),
            ("Amravati", 20.9320, 77.7523, 0.05)
        ],
        "Rajasthan": [
            ("Jaipur", 26.9124, 75.7873, 0.25),
            ("Jodhpur", 26.2389, 73.0243, 0.15),
            ("Udaipur", 24.5854, 73.7125, 0.12),
            ("Kota", 25.2138, 75.8648, 0.10),
            ("Ajmer", 26.4499, 74.6399, 0.09),
            ("Bikaner", 28.0195, 73.3119, 0.08),
            ("Alwar", 27.5530, 76.6089, 0.07),
            ("Jaisalmer", 26.9157, 70.9083, 0.05),
            ("Bhilwara", 25.3407, 74.6313, 0.05)
        ],
        "Karnataka": [
            ("Bengaluru Urban", 12.9716, 77.5946, 0.30),
            ("Mysuru", 12.2958, 76.6394, 0.12),
            ("Hubballi-Dharwad", 15.3647, 75.1240, 0.10),
            ("Mangaluru", 12.9141, 74.8560, 0.09),
            ("Belagavi", 15.8497, 74.4977, 0.08),
            ("Kalaburagi", 17.3291, 76.8343, 0.07),
            ("Davanagere", 14.4644, 75.9218, 0.05),
            ("Shivamogga", 13.9299, 75.5681, 0.05),
            ("Tumakuru", 13.3379, 77.1173, 0.07),
            ("Udupi", 13.3409, 74.7421, 0.07)
        ]
    }
    
    # Get state center coordinate fallback
    coords_map = get_state_coordinates()
    state_lat, state_lon = coords_map.get(selected_state, [20.0, 78.0])
    
    if selected_state in state_districts:
        dist_info = state_districts[selected_state]
    else:
        # Generate 4 generic districts for other states/UTs dynamically
        dist_info = [
            (f"{selected_state} Metro", state_lat + 0.15, state_lon + 0.15, 0.40),
            (f"{selected_state} North", state_lat + 0.35, state_lon - 0.25, 0.25),
            (f"{selected_state} South", state_lat - 0.35, state_lon + 0.25, 0.20),
            (f"{selected_state} Rural", state_lat - 0.15, state_lon - 0.15, 0.15),
        ]
    
    rows = []
    # Distribute yearly state totals to these districts
    for _, yr_row in df_selected.iterrows():
        year = int(yr_row['Year'])
        state_acc = yr_row['Accidents']
        state_killed = yr_row['Fatalities']
        state_fatal_acc = yr_row['Fatal_Accidents']
        
        for dist_name, lat, lon, share in dist_info:
            rows.append({
                'Year': year,
                'District': dist_name.upper(),
                'Accidents': int(round(state_acc * share)),
                'Fatalities': int(round(state_killed * share)),
                'Fatal_Accidents': int(round(state_fatal_acc * share)),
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

@st.cache_resource
def load_ml_model():
    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "risk_model.pkl")
    if os.path.exists(model_path):
        try:
            return joblib.load(model_path)
        except Exception:
            return None
    return None

def calculate_predictive_risk(inputs: dict, rdi: float = 1.0) -> float:
    model_package = load_ml_model()
    if model_package is None:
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
            return float(max(0.0, min(100.0, base_risk * rdi)))
        except Exception:
            return 12.0

    try:
        model = model_package["model"]
        features = model_package["features"]
        states = model_package.get("states", [])
        
        active_state = st.session_state.get("selected_state", "Tamil Nadu")
        state_code = states.index(active_state) if active_state in states else 30
        
        speed_limit = {'Low': 30, 'Medium': 50, 'High': 80}.get(inputs.get('Speed'), 50)
        weather = {'Clear': 1, 'Rainy': 2, 'Foggy': 3, 'Snowy': 3}.get(inputs.get('Weather'), 1)
        light = {'Morning': 1, 'Afternoon': 1, 'Evening': 4, 'Night': 4}.get(inputs.get('Time'), 1)
        vehicle_type = {'Car': 19, 'Bike': 9, 'Truck': 11, 'Bus': 5}.get(inputs.get('Vehicle'), 19)
        
        age_map = {'18-25': 21, '26-40': 33, '41-60': 50, '60+': 68}
        age = age_map.get(inputs.get('Age'), 35)
        sex = {'Male': 1, 'Female': 2, 'Other': 1}.get(inputs.get('Gender'), 1)
        
        surface = 2 if weather == 2 else 1
        violation = 1 if speed_limit == 80 else 6
        safety_device = 1 if (inputs.get('Vehicle') == 'Bike' and np.random.rand() < 0.3) else 0
        
        feat_dict = {
            'State_Code': state_code,
            'Did_Police_Officer_Attend_Scene_of_Accident': 1,
            'Age_of_Driver': age,
            'Vehicle_Type': vehicle_type,
            'Age_of_Vehicle': 5,
            'Engine_Capacity_(CC)': 1500,
            'Day_of_Week': 3,
            'Weather_Conditions': weather,
            'Road_Surface_Conditions': surface,
            'Light_Conditions': light,
            'Sex_of_Driver': sex,
            'Speed_limit': speed_limit,
            'Traffic_Violation': violation,
            'Safety_Device_Absent': safety_device
        }
        
        import pandas as pd
        df_feat = pd.DataFrame([feat_dict])[features]
        prob = model.predict_proba(df_feat)[0]
        
        risk_score = (prob[0] * 100.0) + (prob[1] * 50.0) + (prob[2] * 10.0)
        return float(max(0.0, min(100.0, risk_score * rdi)))
    except Exception:
        return 12.0

def calculate_risk_factors(inputs: dict, rdi: float = 1.0):
    pred_risk = calculate_predictive_risk(inputs, rdi)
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
        
        base_risk_sum = sum(c[1] for c in contribs)
        scale_factor = (pred_risk / (base_risk_sum * rdi)) if base_risk_sum > 0 else 1.0
        
        scaled_contribs = []
        for name, base_val in contribs:
            scaled_contribs.append({'name': name, 'impact': base_val * rdi * scale_factor})
            
        if rdi != 1.0:
            location_impact = pred_risk * (1.0 - (1.0 / rdi))
            scaled_contribs.append({'name': f"Regional Danger Index multiplier ({rdi:.2f}x)", 'impact': location_impact})
            
        scaled_contribs = sorted(scaled_contribs, key=lambda x: x['impact'], reverse=True)
        return pred_risk, scaled_contribs
    except Exception:
        return pred_risk, []

def load_tn_historical_collisions():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "tn_historical_collisions.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

def load_tn_vehicle_share():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "tn_vehicle_share_2013.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

def load_tn_road_type_share():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "tn_road_type_share_2013.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

def load_tn_collision_causes():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "tn_collision_causes_2013.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

def load_india_historical_national_stats():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "india_historical_national_stats.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

def load_india_severity_projections():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "india_severity_projections_2005_2030.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

def load_india_state_hotspots():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "india_state_hotspots_2025.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

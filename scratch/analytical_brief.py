import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

def load_data_a():
    """
    Longitudinal Road Crash History (1993-2025)
    """
    data = {
        'Year': [
            '1993', '1994', '1995', '1996', '1997', '1998', '1999', '2000', 
            '2001', '2002', '2003', '2004', '2005', '2006', '2007', '2008', 
            '2009', '2010', '2011', '2012', '2013', '2014', '2015', '2016', 
            '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024(P)', '2025(P)'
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
        ],
        'Total_Persons_Involved': [
            39675, 42678, 47075, 47609, 49332, 52296, 51097, 62706, 63853, 65069, 64517, 
            66790, 71727, 75350, 83135, 83035, 84250, 90854, 89667, 94523, 91244, 92915, 
            95343, 99381, 86344, 88226, 81261, 62145, 71380, 85587, 90639, 89942, 94463
        ]
    }
    return pd.DataFrame(data)

def load_data_b():
    """
    District-wise performance report (Jan-June 2023)
    """
    data = {
        'District': [
            'COIMBATORE', 'MADURAI', 'CHENGALPATTU', 'TIRUPPUR', 'THIRUVALLUR', 'SALEM', 
            'KRISHNAGIRI', 'TIRUCHIRAPALLI', 'DINDIGUL', 'ERODE', 'TIRUVANNAMALAI', 
            'THANJAVUR', 'CUDDALORE', 'NAMAKKAL', 'VILLUPURAM', 'CHENNAI CITY', 
            'PUDUKKOTTAI', 'THOOTHUKUDI', 'VIRUDHUNAGAR', 'RAMANATHAPURAM', 
            'TIRUNELVELI', 'SIVAGANGAI', 'KANNIYAKUMARI', 'KARUR', 'DHARMAPURI', 
            'KANCHEEPURAM', 'THENI', 'KALLAKURICHI', 'VELLORE', 'RANIPET', 
            'TENKASI', 'THIRUVARUR', 'ARIYALUR', 'TIRUPATHUR', 'PERAMBALUR', 
            'MYILADUTHURAI', 'NAGAPATTINAM', 'THE NILGIRIS'
        ],
        'Deaths': [
            517, 422, 407, 394, 381, 378, 373, 361, 352, 343, 330, 300, 298, 269, 
            248, 241, 233, 225, 220, 219, 206, 183, 178, 177, 171, 150, 150, 146, 
            140, 138, 125, 120, 99, 90, 88, 68, 63, 34
        ],
        'Accidents': [
            1767, 1333, 1625, 1645, 1292, 1615, 1033, 1195, 1198, 1195, 926, 1159, 
            1613, 979, 1317, 1813, 907, 705, 822, 703, 745, 641, 709, 548, 648, 
            550, 557, 586, 514, 438, 561, 470, 279, 282, 295, 410, 279, 112
        ]
    }
    return pd.DataFrame(data)

def load_data_c():
    """
    Monthly traffic offense metrics (Jan-June 2023)
    """
    data = {
        'Month': ['Jan-23', 'Feb-23', 'Mar-23', 'Apr-23', 'May-23', 'June-23'],
        'Speeding': [882, 1279, 1290, 1303, 1146, 1157],
        'Over Load': [272, 428, 390, 318, 316, 338],
        'Carrying Persons': [569, 759, 781, 594, 606, 599],
        'Mobile Phone': [1000, 1189, 1142, 1207, 1119, 1091],
        'Drunken Driving': [380, 293, 458, 450, 299, 392],
        'Red Light Jumping': [1117, 1367, 1613, 1587, 1386, 1266]
    }
    return pd.DataFrame(data)

def plot_time_series(df):
    """
    Time-Series Chart: 32-year trend of Fatalities vs Total Accidents
    """
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df['Year'], y=df['Total_Accidents'],
        mode='lines+markers', name='Total Accidents',
        line=dict(color='#0096ff', width=3),
        marker=dict(size=6)
    ))
    fig.add_trace(go.Scatter(
        x=df['Year'], y=df['Persons_Killed'],
        mode='lines+markers', name='Fatalities',
        line=dict(color='#E91E63', width=3),
        marker=dict(size=6)
    ))
    fig.update_layout(
        title='32-Year Road Accidents vs. Fatalities Trend (1993-2025)',
        xaxis_title='Year',
        yaxis_title='Count',
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center")
    )
    return fig

def plot_risk_ranking(df):
    """
    Performance Ranking: Risk Index (Deaths/Accidents Ratio) per district
    """
    df_sorted = df.copy()
    df_sorted['Risk_Index'] = df_sorted['Deaths'] / df_sorted['Accidents']
    df_sorted = df_sorted.sort_values(by='Risk_Index', ascending=True)
    
    fig = px.bar(
        df_sorted,
        x='Risk_Index',
        y='District',
        orientation='h',
        color='Risk_Index',
        color_continuous_scale='Reds',
        title='District Risk Index (Deaths per Accident Ratio)',
        labels={'Risk_Index': 'Lethality Ratio (Deaths/Accidents)'},
        template='plotly_dark'
    )
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        coloraxis_showscale=False,
        height=700,
        margin=dict(l=150, r=10, t=50, b=10)
    )
    return fig

def plot_offense_heatmap(df):
    """
    Offense Impact Heatmap: traffic offenses month-by-month in 2023
    """
    df_melt = df.melt(id_vars=['Month'], var_name='Offense', value_name='Count')
    
    # Pivot for heatmap formatting
    df_pivot = df_melt.pivot(index='Offense', columns='Month', values='Count')
    # Order months logically
    df_pivot = df_pivot[['Jan-23', 'Feb-23', 'Mar-23', 'Apr-23', 'May-23', 'June-23']]
    
    fig = px.imshow(
        df_pivot,
        labels=dict(x="Month", y="Traffic Offense", color="Cases Enforced"),
        x=df_pivot.columns,
        y=df_pivot.index,
        color_continuous_scale='Viridis',
        title='Monthly Traffic Offenses Enforced (Jan-June 2023)',
        aspect="auto",
        template='plotly_dark'
    )
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=150, r=10, t=50, b=10)
    )
    return fig

# --- STREAMLIT PAGE INTERACTION RENDERER ---
def main():
    st.set_page_config(layout="wide")
    st.title("🚨 RoadSense Strategic Intelligence Brief")
    st.markdown("### Tamil Nadu Traffic Analytics & Public Safety Assessment")
    
    df_a = load_data_a()
    df_b = load_data_b()
    df_c = load_data_c()
    
    col1, col2 = st.columns([1.5, 1])
    with col1:
        st.plotly_chart(plot_time_series(df_a), use_container_width=True)
    with col2:
        st.plotly_chart(plot_offense_heatmap(df_c), use_container_width=True)
        
    st.plotly_chart(plot_risk_ranking(df_b), use_container_width=True)

if __name__ == "__main__":
    main()

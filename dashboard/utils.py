import os
import sys
import streamlit as st
import pandas as pd
import numpy as np

# Ensure project root is in path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

class MissingColumnsError(ValueError):
    """Custom exception raised when required data columns are missing."""
    pass

@st.cache_data(show_spinner=True, persist=False)
def get_data(file_path: str) -> pd.DataFrame:
    """
    Decoupled data loading function decorated with @st.cache_data.
    Reads a CSV from the specified path. Returns an empty DataFrame if unreachable.
    """
    try:
        if os.path.exists(file_path):
            return pd.read_csv(file_path)
        return pd.DataFrame()
    except Exception as e:
        print(f"Error in cached get_data function for {file_path}: {e}")
        return pd.DataFrame()

class DataLoader:
    """Class responsible for managing dataset loader pipelines and validation check rules."""

    def load_tn_crashes(self) -> pd.DataFrame:
        """
        Loads the Tamil Nadu Road Crashes dataset, cleans Year provisional markers,
        and validates that no missing values exist in Total_Accidents.
        """
        csv_path = os.path.join(project_root, "data", "tn_road_crashes.csv")
        df = get_data(csv_path)
        if df.empty:
            raise FileNotFoundError("Tamil Nadu road crashes dataset is missing or empty.")
            
        # Clean provisional markers (P) in Year column
        if 'Year' in df.columns:
            df['Year'] = df['Year'].astype(str).str.replace(r'\(P\)', '', regex=True).str.strip().astype(int)
            
        # Validation check for NaN or missing values in 'Total_Accidents'
        if 'Total_Accidents' in df.columns:
            if df['Total_Accidents'].isna().any():
                raise ValueError("Validation failed: NaN or missing values found in 'Total_Accidents' column.")
        else:
            raise MissingColumnsError("Validation failed: 'Total_Accidents' column is missing from the dataset.")
            
        return df

    def load_data(self) -> pd.DataFrame:
        """
        Loads the preprocessed dataset. Calls the decoupled cached get_data function.
        Includes merge fallbacks to join raw Accidents, Vehicles, and Casualties files if final_data.csv is empty.
        """
        processed_path = os.path.join(project_root, "data", "processed", "final_data.csv")
        
        # 1. Attempt cached load of processed dataset
        df_processed = get_data(processed_path)
        if not df_processed.empty:
            return df_processed
            
        # 2. Fallback: load raw datasets
        acc_path = os.path.join(project_root, "data", "Accidents.csv")
        veh_path = os.path.join(project_root, "data", "Vehicles.csv")
        cas_path = os.path.join(project_root, "data", "Casualties.csv")
        
        df_acc = get_data(acc_path)
        df_veh = get_data(veh_path)
        df_cas = get_data(cas_path)
        
        # Secondary fallback: load mock datasets
        if df_acc.empty or df_veh.empty or df_cas.empty:
            df_acc = get_data(os.path.join(project_root, "data", "accidents_mock.csv"))
            df_veh = get_data(os.path.join(project_root, "data", "vehicles_mock.csv"))
            df_cas = get_data(os.path.join(project_root, "data", "casualties_mock.csv"))
            
        if df_acc.empty or df_veh.empty or df_cas.empty:
            raise FileNotFoundError("All processed and raw dataset CSV files are unreachable or empty.")
            
        # Merge datasets
        df_merged = df_acc.set_index('Accident_Index').join(df_veh.set_index('Accident_Index'), how='inner', lsuffix='_acc', rsuffix='_veh')
        df_merged = df_merged.join(df_cas.set_index('Accident_Index'), how='inner', rsuffix='_cas')
        df_merged.reset_index(inplace=True)
        
        # Save processed copy to disk for subsequent direct cached reads
        try:
            os.makedirs(os.path.dirname(processed_path), exist_ok=True)
            df_merged.to_csv(processed_path, index=False)
        except Exception as ex:
            print(f"Failed to save processed CSV: {ex}")
            
        return df_merged

    def process_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Validates the columns of the DataFrame.
        Raises MissingColumnsError if required columns are missing.
        """
        required_cols = ['Latitude', 'Longitude', 'Accident_Severity', 'Time']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            raise MissingColumnsError(f"Data validation failed. Missing columns: {missing_cols}")
            
        df_processed = df.copy()
        
        # Add dynamic column enforcer schemas
        required_schemas = {
            'Hour': 12,
            'Is_Night': 0,
            'Risk_Zone': 'LOW RISK',
            'Cluster_ID': -1,
            'Accident_Index': 'UNKNOWN',
            'Local_Authority_(District)': 'District 1',
            'Location_Zone': 'Zone 1',
            'Number_of_Casualties': 1,
            'Date': '2026-01-01',
            'Road_Type': 'Single carriageway',
            'Urban_or_Rural_Area': 1,
            'Light_Conditions': 'Daylight',
            'Vehicle_Type': 9,
            'Weather_Conditions': 1,
            'Road_Surface_Conditions': 1
        }
        
        for col, default_val in required_schemas.items():
            if col not in df_processed.columns:
                df_processed[col] = default_val
                
        # Fill Location_Zone with Local_Authority_(District) if present
        if 'Local_Authority_(District)' in df.columns and 'Location_Zone' not in df.columns:
            df_processed['Location_Zone'] = df_processed['Local_Authority_(District)']
            
        # Apply standard Hour extraction defensively
        if 'Time' in df_processed.columns:
            try:
                time_series = pd.to_datetime(df_processed['Time'], format='%H:%M', errors='coerce')
                mask_naive = time_series.isna() & df_processed['Time'].notna()
                if mask_naive.any():
                    time_series.loc[mask_naive] = pd.to_datetime(df_processed['Time'].loc[mask_naive], format='%H:%M:%S', errors='coerce')
                df_processed['Hour'] = time_series.dt.hour.fillna(12).astype(int)
            except Exception:
                df_processed['Hour'] = 12
                
        # Fill night temp flag
        if 'Hour' in df_processed.columns:
            df_processed['Is_Night'] = ((df_processed['Hour'] >= 18) | (df_processed['Hour'] <= 6)).astype(int)
            
        if 'Accident_Severity' in df_processed.columns:
            df_processed['Risk_Zone'] = np.where(df_processed['Accident_Severity'] > 2, 'HIGH RISK', 'LOW RISK')
            
        return df_processed

def filter_data(df: pd.DataFrame, filters: dict) -> pd.DataFrame:
    """
    Filters the DataFrame based on a dictionary of user filters.
    """
    df_filtered = df.copy()
    for col, val in filters.items():
        if col in df_filtered.columns and val is not None:
            if isinstance(val, list):
                if val:
                    df_filtered = df_filtered[df_filtered[col].isin(val)]
            else:
                df_filtered = df_filtered[df_filtered[col] == val]
    return df_filtered

def generate_auto_insights(df: pd.DataFrame) -> list:
    """
    Generates 4 dynamic bullet points with statistical insights from the filtered data.
    """
    if df.empty:
        return [
            "📋 No accident data available for insights generation.",
            "📋 Ensure the active dataset contains valid accident logs.",
            "📋 System remains operational."
        ]
        
    insights = []
    total = len(df)
    
    # Insight 1: Nighttime accidents
    is_night_col = 'Is_Night' if 'Is_Night' in df.columns else None
    if is_night_col:
        night_count = len(df[df[is_night_col] == 1])
        night_pct = (night_count / total * 100)
        insights.append(f"🌙 {night_pct:.1f}% of accidents took place during nighttime hours (18:00 - 06:00).")
    else:
        insights.append("🌙 Nighttime vs daytime accident split requires an active 'Is_Night' column check.")
        
    # Insight 2: Severity distribution
    if 'Accident_Severity' in df.columns:
        fatal_severe = len(df[df['Accident_Severity'] <= 2])
        sev_pct = (fatal_severe / total * 100)
        insights.append(f"🚨 {sev_pct:.1f}% of documented incidents resulted in Fatal or Severe outcomes (Class 1 or 2).")
    else:
        insights.append("🚨 Severity outcome rates require active 'Accident_Severity' markers.")
        
    # Insight 3: Speed limit conditions
    if 'Speed_limit' in df.columns:
        high_speed = len(df[df['Speed_limit'] > 30])
        speed_pct = (high_speed / total * 100)
        insights.append(f"⚡ {speed_pct:.1f}% of accidents took place in speed limit zones above 30 MPH.")
    else:
        insights.append("⚡ Speed limit threshold rates require active 'Speed_limit' markers.")
        
    # Insight 4: Road Surface moisture
    if 'Road_Surface_Conditions' in df.columns:
        wet_count = len(df[df['Road_Surface_Conditions'].astype(str).str.contains('Wet|Damp', case=False, na=False)])
        wet_pct = (wet_count / total * 100)
        insights.append(f"🌧️ {wet_pct:.1f}% of recorded accidents occurred under Wet or Damp road surface profiles.")
    else:
        insights.append("🌧️ Road surface moisture rates require active 'Road_Surface_Conditions' labels.")
        
    return insights

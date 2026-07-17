import pandas as pd
import numpy as np
import os

def load_and_merge_data(accidents_path, vehicles_path, casualties_path):
    """
    Loads and merges the accidents, vehicles, and casualties datasets on Accident_Index.
    Verifies file size and handles empty files/headers gracefully.
    """
    datasets = [
        ("Accidents.csv", accidents_path),
        ("Vehicles.csv", vehicles_path),
        ("Casualties.csv", casualties_path)
    ]
    
    # 1. File size check to catch empty files before pandas parsing
    for name, path in datasets:
        if not os.path.exists(path):
            raise FileNotFoundError(
                f"Required dataset file '{name}' not found at path: {os.path.abspath(path)}."
            )
        if os.path.getsize(path) == 0:
            raise ValueError(f"ERROR: The file {name} is empty or has no header rows (0 bytes).")

    # 2. Robust pandas CSV loading
    try:
        print(f"Loading accidents from {accidents_path}...")
        accidents = pd.read_csv(
            accidents_path, 
            index_col='Accident_Index', 
            low_memory=False, 
            sep=',', 
            on_bad_lines='skip'
        )
        print("Accidents file loaded successfully.")
        print(f"Accidents Columns: {list(accidents.columns)}")
        print("Accidents Head:\n", accidents.head(2))
        
    except pd.errors.EmptyDataError:
        raise ValueError(f"ERROR: The file Accidents.csv is empty or has no header rows.")

    try:
        print(f"\nLoading vehicles from {vehicles_path}...")
        vehicles = pd.read_csv(
            vehicles_path, 
            index_col='Accident_Index', 
            low_memory=False, 
            sep=',', 
            on_bad_lines='skip'
        )
        print("Vehicles file loaded successfully.")
        print(f"Vehicles Columns: {list(vehicles.columns)}")
        print("Vehicles Head:\n", vehicles.head(2))
        
    except pd.errors.EmptyDataError:
        raise ValueError(f"ERROR: The file Vehicles.csv is empty or has no header rows.")

    try:
        print(f"\nLoading casualties from {casualties_path}...")
        casualties = pd.read_csv(
            casualties_path, 
            index_col='Accident_Index', 
            low_memory=False, 
            sep=',', 
            on_bad_lines='skip'
        )
        print("Casualties file loaded successfully.")
        print(f"Casualties Columns: {list(casualties.columns)}")
        print("Casualties Head:\n", casualties.head(2))
        
    except pd.errors.EmptyDataError:
        raise ValueError(f"ERROR: The file Casualties.csv is empty or has no header rows.")

    # 3. Merging datasets
    print("\nMerging accidents, vehicles, and casualties datasets...")
    df = accidents.join(vehicles, how='inner', lsuffix='_acc', rsuffix='_veh')
    df = df.join(casualties, how='inner', rsuffix='_cas')
    
    print(f"Successfully merged datasets. Merged shape: {df.shape}")
    return df

def clean_data(df, sample_limit=100000):
    """
    Cleans the merged dataframe:
    1. Replaces invalid values (-1) in key predictors with NaN.
    2. Drops rows with missing key predictors or target variables.
    3. Truncates/samples the dataset to sample_limit to prevent memory/performance issues.
    """
    predictors = [
        'Did_Police_Officer_Attend_Scene_of_Accident',
        'Age_of_Driver',
        'Vehicle_Type',
        'Age_of_Vehicle',
        'Engine_Capacity_(CC)',
        'Day_of_Week',
        'Weather_Conditions',
        'Road_Surface_Conditions',
        'Light_Conditions',
        'Sex_of_Driver',
        'Speed_limit'
    ]
    
    target = 'Accident_Severity'
    
    df_cleaned = df.copy()
    
    # Replace -1 (UK dataset missing value indicator) with NaN for predictors
    for col in predictors:
        if col in df_cleaned.columns:
            df_cleaned[col] = df_cleaned[col].replace(-1, np.nan)
            
    # Drop rows where critical predictors or target are NaN
    critical_cols = [col for col in predictors if col in df_cleaned.columns]
    if target in df_cleaned.columns:
        critical_cols.append(target)
        
    # Also keep Latitude and Longitude if present (needed for DBSCAN spatial clustering)
    for coord in ['Latitude', 'Longitude']:
        if coord in df_cleaned.columns:
            critical_cols.append(coord)
            
    df_cleaned = df_cleaned.dropna(subset=critical_cols)
    print(f"Shape after selective cleaning (retaining rows with valid predictors): {df_cleaned.shape}")
    
    # Sample down if size exceeds limit
    if len(df_cleaned) > sample_limit:
        print(f"Sampling dataset down from {len(df_cleaned)} to {sample_limit} rows for performance...")
        df_cleaned = df_cleaned.sample(n=sample_limit, random_state=42)
        
    return df_cleaned

def extract_features(df):
    """
    Feature engineering:
    Extracts temporal features like Hour and Is_Night from Time.
    """
    df_features = df.copy()
    
    if 'Time' in df_features.columns:
        time_series = pd.to_datetime(df_features['Time'], format='%H:%M', errors='coerce')
        mask_naive = time_series.isna() & df_features['Time'].notna()
        if mask_naive.any():
            time_series.loc[mask_naive] = pd.to_datetime(df_features['Time'].loc[mask_naive], format='%H:%M:%S', errors='coerce')
            
        df_features['Hour'] = time_series.dt.hour.fillna(12).astype(int)
        df_features['Is_Night'] = ((df_features['Hour'] >= 18) | (df_features['Hour'] <= 6)).astype(int)
    else:
        df_features['Hour'] = 12
        df_features['Is_Night'] = 0
        
    return df_features

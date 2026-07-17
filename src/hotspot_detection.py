import numpy as np
import pandas as pd
from sklearn.cluster import DBSCAN

def detect_spatial_hotspots(df, eps_km=0.5, min_samples=5):
    """
    Applies DBSCAN to Latitude and Longitude columns to identify spatial hotspot clusters.
    Assigns Cluster_ID and Risk_Zone to each coordinate.
    """
    if 'Latitude' not in df.columns or 'Longitude' not in df.columns:
        raise KeyError("DataFrame must contain 'Latitude' and 'Longitude' columns.")
        
    coords = df[['Latitude', 'Longitude']].dropna()
    if coords.empty:
        return pd.DataFrame(columns=list(df.columns) + ['Cluster_ID', 'Risk_Zone'])
        
    # Convert epsilon from km to radians for haversine metric
    kms_per_radian = 6371.0088
    epsilon = eps_km / kms_per_radian
    
    # Fit DBSCAN using haversine metric (requires coordinates in radians: lat, lon)
    db = DBSCAN(eps=epsilon, min_samples=min_samples, metric='haversine', algorithm='ball_tree')
    clusters = db.fit_predict(np.radians(coords[['Latitude', 'Longitude']].values))
    
    # Map results back to the dataframe
    coords['Cluster_ID'] = clusters
    
    # Calculate Risk Zone based on cluster size (density)
    # Cluster_ID == -1 is noise (Low Risk / No Hotspot)
    cluster_counts = coords[coords['Cluster_ID'] != -1]['Cluster_ID'].value_counts()
    
    risk_mapping = {}
    if not cluster_counts.empty:
        max_size = cluster_counts.max()
        min_size = cluster_counts.min()
        
        for cid, count in cluster_counts.items():
            # Classify risk zones by relative density
            if count >= max_size * 0.7:
                risk_mapping[cid] = "HIGH RISK"
            elif count >= max_size * 0.3:
                risk_mapping[cid] = "MEDIUM RISK"
            else:
                risk_mapping[cid] = "LOW RISK"
                
    risk_mapping[-1] = "NEGLIGIBLE RISK (NO HOTSPOT)"
    
    coords['Risk_Zone'] = coords['Cluster_ID'].map(risk_mapping)
    
    # Join the clustering output back to the main DataFrame
    df_out = df.copy()
    df_out = df_out.join(coords[['Cluster_ID', 'Risk_Zone']], how='left')
    df_out['Cluster_ID'] = df_out['Cluster_ID'].fillna(-1).astype(int)
    df_out['Risk_Zone'] = df_out['Risk_Zone'].fillna("NEGLIGIBLE RISK (NO HOTSPOT)")
    
    return df_out

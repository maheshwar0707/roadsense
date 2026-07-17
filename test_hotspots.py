import pandas as pd
from src.hotspot_detection import detect_hotspots, generate_map

def test_hotspot_pipeline():
    # Load your preprocessed data (replace with your path)
    df = pd.read_csv('data/processed/final_data.csv')
    
    # Run detection with min_samples=2 for testing
    print("Running DBSCAN clustering...")
    df_clustered = detect_hotspots(df, eps_km=0.5, min_samples=2)
    
    # Check results
    clusters = df_clustered['Cluster_ID'].unique()
    print(f"Clusters found: {clusters}")
    
    # Generate map
    generate_map(df_clustered)
    print("Test complete. Check dashboard/map.html.")

if __name__ == "__main__":
    test_hotspot_pipeline()
import sys
import os

# Robust Path Debugging: Ensure local project root is at the front of the Python search path.
# This prevents conflicts with other installed packages named 'src' and resolves ImportErrors.
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)
    sys.path.append(project_root)

import pandas as pd
import numpy as np

# File existence verification check in the root-level script to prevent silent failures
data_dir = os.path.join(project_root, "data")
accidents_path = os.path.join(data_dir, "Accidents.csv")
vehicles_path = os.path.join(data_dir, "Vehicles.csv")
casualties_path = os.path.join(data_dir, "Casualties.csv")

print("Preprocessing Pipeline Test initiated.")

# Validate CSV file existence
missing_files = []
for name, path in [("Accidents.csv", accidents_path), ("Vehicles.csv", vehicles_path), ("Casualties.csv", casualties_path)]:
    if not os.path.exists(path):
        missing_files.append(name)

if missing_files:
    print(f"\nERROR: Missing required dataset file(s): {', '.join(missing_files)}")
    print(f"Please verify that the datasets exist in the data directory: {os.path.abspath(data_dir)}")
    sys.exit(1)

# Perform clean import once paths are verified
try:
    from src.preprocessing import load_and_merge_data, clean_data, extract_features
except ImportError as e:
    print(f"\nERROR: Importing modules from 'src.preprocessing' failed. Details: {e}")
    print(f"Current sys.path configuration: {sys.path}")
    sys.exit(1)

def main():
    try:
        # Step 1: Load and merge data
        merged_df = load_and_merge_data(accidents_path, vehicles_path, casualties_path)
        print("Dataset successfully merged.")
        
        # Step 2: Clean data (applying the 100,000-row sampling limit)
        cleaned_df = clean_data(merged_df, sample_limit=100000)
        
        # Step 3: Feature extraction
        final_df = extract_features(cleaned_df)
        
        # Step 4: Summary output
        print(f"Final sampled DataFrame shape: {final_df.shape}.")
        print("Success: All preprocessing modules are functional.")
        
    except FileNotFoundError as e:
        print(f"\nERROR: File path error occurred during pipeline execution. Details: {e}")
        sys.exit(1)
    except KeyError as e:
        print(f"\nERROR: Column mismatch or missing key in dataset. Details: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nERROR: An unexpected error occurred during preprocessing. Details: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

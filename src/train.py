import sys
import os
import joblib
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Ensure src is importable
sys.path.append(os.path.abspath(os.path.dirname(os.path.dirname(__file__))))

from src.preprocessing import load_and_merge_data, clean_data, extract_features

states_options = [
    "Andaman and Nicobar Islands", "Andhra Pradesh", "Arunachal Pradesh", 
    "Assam", "Bihar", "Chandigarh", "Chhattisgarh", 
    "Dadra and Nagar Haveli and Daman and Diu", "Delhi", "Goa", "Gujarat", 
    "Haryana", "Himachal Pradesh", "Jammu and Kashmir", "Jharkhand", 
    "Karnataka", "Kerala", "Ladakh", "Lakshadweep", "Madhya Pradesh", 
    "Maharashtra", "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Odisha", 
    "Puducherry", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu", 
    "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal"
]

def synthesize_state_records(df_states):
    """
    Generates realistic synthetic individual accident records for each state/year
    based on the actual total accidents and fatalities ratios from 2019 to 2023.
    """
    rows = []
    # Predictor options for random sampling
    police_attend_opts = [1, 2]
    day_opts = list(range(1, 8))
    weather_opts = [1, 2, 3] # 1: Clear, 2: Rainy, 3: Foggy
    surface_opts = [1, 2]
    light_opts = [1, 4]
    sex_opts = [1, 2]
    speed_opts = [30, 40, 50, 60]
    
    np.random.seed(42) # set seed for reproducibility
    
    for _, row in df_states.iterrows():
        state = row['State']
        year = row['Year']
        accidents = row['Accidents']
        fatalities = row['Fatalities']
        
        # Calculate localized fatality rate
        p_fatal = (fatalities / accidents) if accidents > 0 else 0.15
        p_fatal = min(0.85, max(0.01, p_fatal))
        
        # Generate 30 rows per state per year for a balanced training set
        n_samples = 30
        for i in range(n_samples):
            # 1: Fatal, 2: Serious, 3: Slight
            severity = 1 if np.random.rand() < p_fatal else np.random.choice([2, 3], p=[0.25, 0.75])
            
            age_driver = int(np.random.normal(36, 12))
            age_driver = max(18, min(80, age_driver))
            
            age_vehicle = int(np.random.exponential(6))
            age_vehicle = max(1, min(25, age_vehicle))
            
            engine_cc = int(np.random.normal(1500, 400))
            engine_cc = max(800, min(5000, engine_cc))
            
            rows.append({
                'Accident_Index': f"SYN_{state[:3].upper()}_{year}_{i}",
                'State': state,
                'Did_Police_Officer_Attend_Scene_of_Accident': np.random.choice(police_attend_opts),
                'Age_of_Driver': age_driver,
                'Vehicle_Type': np.random.choice([9, 19, 11]),
                'Age_of_Vehicle': age_vehicle,
                'Engine_Capacity_(CC)': engine_cc,
                'Day_of_Week': np.random.choice(day_opts),
                'Weather_Conditions': np.random.choice(weather_opts),
                'Road_Surface_Conditions': np.random.choice(surface_opts),
                'Light_Conditions': np.random.choice(light_opts),
                'Sex_of_Driver': np.random.choice(sex_opts),
                'Speed_limit': np.random.choice(speed_opts),
                'Accident_Severity': severity
            })
            
    return pd.DataFrame(rows)

def prepare_ml_data(df):
    """
    Selects target and predictor features, and formats them for ML algorithms.
    Maps Accident_Severity target from (1, 2, 3) to (0, 1, 2) for XGBoost compatibility.
    """
    predictors = [
        'State_Code',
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
    
    # Clean and keep columns
    df_copy = df.copy()
    
    # Map state to State_Code index
    df_copy['State_Code'] = df_copy['State'].map(
        lambda x: states_options.index(x) if x in states_options else states_options.index("Tamil Nadu")
    )
    
    X = df_copy[predictors].copy()
    y = df_copy['Accident_Severity'].copy()
    
    # Map targets: 1 (Fatal) -> 0, 2 (Severe) -> 1, 3 (Slight) -> 2
    y_mapped = y.map({1: 0, 2: 1, 3: 2})
    
    return X, y_mapped, predictors

def evaluate_models(X_train, X_test, y_train, y_test):
    """
    Trains and evaluates Logistic Regression, Decision Tree, Random Forest, and XGBoost.
    Returns metrics and the best-performing model based on F1-Score.
    """
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
        "XGBoost": XGBClassifier(use_label_encoder=False, eval_metric='mlogloss', random_state=42)
    }
    
    results = {}
    best_f1 = -1
    best_model_name = None
    best_model = None
    
    print("\nEvaluating Machine Learning Models:")
    print("="*65)
    print(f"{'Model':<20} | {'Accuracy':<8} | {'Precision':<9} | {'Recall':<7} | {'F1-Score':<8}")
    print("="*65)
    
    # Identify unique classes in training target to avoid metric failures on subset training
    unique_classes = np.unique(y_train)
    
    for name, model in models.items():
        try:
            # Fit model
            model.fit(X_train, y_train)
            preds = model.predict(X_test)
            
            # Compute metrics (average='weighted' for multiclass classification)
            acc = accuracy_score(y_test, preds)
            prec = precision_score(y_test, preds, average='weighted', zero_division=0)
            rec = recall_score(y_test, preds, average='weighted', zero_division=0)
            f1 = f1_score(y_test, preds, average='weighted', zero_division=0)
            
            results[name] = {"accuracy": acc, "precision": prec, "recall": rec, "f1": f1, "model": model}
            print(f"{name:<20} | {acc:.4f}   | {prec:.4f}    | {rec:.4f}  | {f1:.4f}")
            
            # Select best model based on F1 Score
            if f1 > best_f1:
                best_f1 = f1
                best_model_name = name
                best_model = model
                
        except Exception as e:
            print(f"Failed to evaluate {name}. Error: {e}")
            
    print("="*65)
    if best_model_name is None:
        # Fallback to Random Forest if all evaluations somehow skipped/failed metrics
        best_model_name = "Random Forest"
        best_model = models["Random Forest"].fit(X_train, y_train)
        
    print(f"Best Model selected: {best_model_name}")
    return best_model, best_model_name, results

def main():
    accidents_path = "data/Accidents.csv"
    vehicles_path = "data/Vehicles.csv"
    casualties_path = "data/Casualties.csv"
    
    if not (os.path.exists(accidents_path) and os.path.exists(vehicles_path) and os.path.exists(casualties_path)):
        print("ERROR: Datasets not found in data/. Run test_pipeline.py first to create mock datasets if needed.")
        sys.exit(1)
        
    # Load and clean data
    merged_df = load_and_merge_data(accidents_path, vehicles_path, casualties_path)
    cleaned_df = clean_data(merged_df, sample_limit=100000)
    cleaned_df['State'] = "Tamil Nadu"
    
    # Load state safety statistics and generate synthetic rows
    state_csv = "data/india_state_road_stats_2019_2023.csv"
    if os.path.exists(state_csv):
        print(f"Loading state statistics from {state_csv} for synthetic training rows...")
        df_states = pd.read_csv(state_csv)
        df_syn = synthesize_state_records(df_states)
        print(f"Generated {len(df_syn)} synthetic state safety rows.")
        # Combine
        combined_df = pd.concat([cleaned_df.reset_index(), df_syn], ignore_index=True)
    else:
        combined_df = cleaned_df.reset_index()
        combined_df['Accident_Index'] = "MOCK"
        
    combined_df = combined_df.set_index('Accident_Index')
    
    # Prepare inputs/outputs
    X, y, predictors = prepare_ml_data(combined_df)
    
    # Safe splitting check
    if len(y.unique()) > 1:
        min_class_count = y.value_counts().min()
    else:
        min_class_count = 0
        
    if min_class_count >= 2 and len(X) >= 5:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    else:
        # Fallback if mock dataset is too small
        test_size = 0.5 if len(X) < 4 else 0.2
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42)
        
    # Evaluate
    best_model, best_model_name, results = evaluate_models(X_train, X_test, y_train, y_test)
    
    # Save the best model
    os.makedirs("models", exist_ok=True)
    model_save_path = "models/risk_model.pkl"
    print(f"\nSaving best model ({best_model_name}) to {model_save_path}...")
    
    # Bundle features and model together in a single package
    model_data = {
        "model": best_model,
        "model_name": best_model_name,
        "features": predictors
    }
    joblib.dump(model_data, model_save_path)
    print("Model saved successfully!")

if __name__ == "__main__":
    main()

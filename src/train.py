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

def prepare_ml_data(df):
    """
    Selects target and predictor features, and formats them for ML algorithms.
    Maps Accident_Severity target from (1, 2, 3) to (0, 1, 2) for XGBoost compatibility.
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
    
    # Clean and keep columns
    X = df[predictors].copy()
    y = df['Accident_Severity'].copy()
    
    # Map targets: 1 (Fatal) -> 0, 2 (Severe) -> 1, 3 (Slight) -> 2
    # Ensure XGBoost works with 0-indexed continuous integer targets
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
    
    # Prepare inputs/outputs
    X, y, predictors = prepare_ml_data(cleaned_df)
    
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

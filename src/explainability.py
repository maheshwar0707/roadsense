import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

try:
    import shap
    SHAP_AVAILABLE = True
except Exception as e:
    SHAP_AVAILABLE = False
    print(f"SHAP library is not available or blocked in this environment: {e}")

def get_shap_explanation(model_data, background_data, input_row):
    """
    Computes SHAP values explaining a single prediction.
    If SHAP is unavailable, returns a fallback dictionary containing local feature contributions.
    """
    model = model_data["model"]
    feature_names = model_data["features"]
    
    # Align inputs
    input_row_aligned = input_row[feature_names].copy()
    background_aligned = background_data[feature_names].copy()
    
    if not SHAP_AVAILABLE:
        # Fallback explanation: Calculate normalized local deviation from the background mean
        mean_vals = background_aligned.mean()
        std_vals = background_aligned.std().replace(0, 1.0) # avoid division by zero
        
        # Calculate deviation (z-score difference)
        deviations = (input_row_aligned.iloc[0] - mean_vals) / std_vals
        
        # Approximate relative contributions (mocking SHAP values)
        # E.g. speed higher than mean -> positive contributor; weather condition index higher -> positive
        contributions = deviations.to_dict()
        
        # Wrap in a fallback data structure
        fallback_explanation = {
            "is_shap": False,
            "contributions": contributions,
            "feature_names": feature_names,
            "input_values": input_row_aligned.iloc[0].to_dict()
        }
        return fallback_explanation

    # Standard SHAP execution
    try:
        explainer = shap.Explainer(model, background_aligned)
        shap_values = explainer(input_row_aligned)
        
        # Slice multidimensional Explanation object to 1D for class 0
        if len(shap_values.shape) == 3:
            shap_values = shap_values[0, :, 0]
        elif len(shap_values.shape) == 2:
            shap_values = shap_values[0]
    except Exception as e:
        print(f"Fallback to KernelExplainer due to explainer error: {e}")
        explainer = shap.KernelExplainer(model.predict_proba, background_aligned.mean().to_frame().T)
        shap_values = explainer.shap_values(input_row_aligned)
        
        if isinstance(shap_values, list):
            pred_class = int(model.predict(input_row_aligned)[0])
            pred_class = min(pred_class, len(shap_values) - 1)
            shap_values = shap_values[pred_class]
            
        shap_values = shap.Explanation(
            values=shap_values[0] if len(shap_values.shape) > 1 else shap_values, 
            base_values=explainer.expected_value[pred_class] if isinstance(explainer.expected_value, (list, np.ndarray)) else explainer.expected_value,
            data=input_row_aligned.values[0],
            feature_names=feature_names
        )
        
    return {
        "is_shap": True,
        "explanation": shap_values
    }

def plot_shap_waterfall(explanation_data, max_display=10):
    """
    Plots the waterfall explanation. Supports both real SHAP explanation and fallback deviations.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    
    if not explanation_data["is_shap"]:
        # Fallback local contribution bar chart
        contributions = explanation_data["contributions"]
        feature_names = explanation_data["feature_names"]
        input_vals = explanation_data["input_values"]
        
        # Sort features by absolute contribution
        sorted_features = sorted(feature_names, key=lambda f: abs(contributions[f]), reverse=True)[:max_display]
        y_pos = np.arange(len(sorted_features))
        
        widths = [contributions[f] for f in sorted_features]
        labels = [f"{f} = {input_vals[f]}" for f in sorted_features]
        
        # Colors: red for positive risk contributors, blue/cyan for negative/safety contributors
        colors = ['#ff0055' if w >= 0 else '#00f0ff' for w in widths]
        
        ax.barh(y_pos, widths, align='center', color=colors, alpha=0.85, height=0.6)
        ax.set_yticks(y_pos)
        ax.set_yticklabels(labels, fontsize=10, color='#e2e8f0')
        ax.invert_yaxis()  # top-down list
        
        # Styling
        ax.set_title("Local Feature Contribution (Deviation from Mean)", color='#e2e8f0', fontsize=12)
        ax.set_xlabel("Approximate Contribution Direction", color='#e2e8f0', fontsize=10)
        ax.tick_params(colors='#e2e8f0', labelsize=10)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color('rgba(255,255,255,0.1)')
        ax.spines['bottom'].set_color('rgba(255,255,255,0.1)')
        ax.grid(axis='x', color='rgba(255,255,255,0.05)', linestyle='--')
        ax.set_facecolor('#0E1117')
        fig.patch.set_facecolor('#0E1117')
        
        plt.tight_layout()
        return fig
        
    # Standard SHAP plotting
    shap.plots.waterfall(explanation_data["explanation"], max_display=max_display, show=False)
    fig.patch.set_facecolor('#0E1117')
    ax = plt.gca()
    ax.set_facecolor('#0E1117')
    ax.tick_params(colors='#e2e8f0')
    for text in ax.texts:
        text.set_color('#e2e8f0')
        
    plt.tight_layout()
    return fig

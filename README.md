# RoadSense AI: Intelligent Road Safety Analytics Platform

RoadSense AI is a next-generation predictive traffic intelligence system that transforms reactive traffic accident analysis into a proactive, preventative road safety dashboard. By leveraging spatial density clustering, machine learning, and explainable AI models, RoadSense AI helps municipal authorities and citizens detect danger areas, predict accident risks under custom weather/light conditions, and understand the underlying feature contributions.

---

## 🚀 Key Features

* **3D Spatial Hotspot Detection (DBSCAN)**: Grouping geographical lat/lon accident coordinates into clusters of High, Medium, and Low risk density, mapped using 3D PyDeck Hexagon overlays.
* **Intelligent Risk Scoring Engine**: Calculates a probability-weighted safety risk index (0–100) using trained machine learning models (comparing Logistic Regression, Decision Tree, Random Forest, and XGBoost).
* **Explainable AI (SHAP Contributions)**: Provides direct insights into why a prediction was made, highlighting which parameters (e.g. speed limit, weather, lighting) contributed positively or negatively to the computed risk margin.
* **Cinematic Dark-Mode Command Center**: A professional Streamlit dashboard featuring glassmorphism layout cards, neon accents, and interactive filtering.

---

## 📁 System Architecture

```text
RoadSense-AI/
├── dashboard/               # Streamlit application
│   └── app.py               # Main UI and visualization scripts
├── data/                    # Datasets (git-ignored)
│   ├── Accidents.csv        # Accidents dataset
│   ├── Vehicles.csv         # Vehicles dataset
│   └── Casualties.csv       # Casualties dataset
├── models/                  # Saved serializations
│   └── risk_model.pkl       # Best ML classifier serialization
├── notebooks/               # Jupyter notebooks for exploration
│   ├── 01_data_analysis.ipynb
│   └── final-1.ipynb        # Sanitized training notebook
├── src/                     # Source package
│   ├── __init__.py
│   ├── preprocessing.py     # Data pipeline and feature engineering
│   ├── hotspot_detection.py # DBSCAN clustering and risk mapping
│   ├── train.py             # ML model selection and training
│   └── explainability.py    # SHAP and local deviation explanations
├── test_pipeline.py         # Entry-point pipeline validator
├── requirements.txt         # Project requirements
└── README.md                # Project documentation
```

---

## 🛠️ Getting Started

### 1. Install Dependencies
Run the package manager setup from the workspace root:
```bash
pip install -r requirements.txt
```

### 2. Preprocess and Verify Data
To run the automated validation pipeline and check CSV formatting:
```bash
python test_pipeline.py
```

### 3. Compare Models & Train
Run the model selector script to train the classifiers, log metrics, and export the best model to the `/models` directory:
```bash
python src/train.py
```

### 4. Deploy the Dashboard
Launch the cinematic Streamlit application:
```bash
streamlit run dashboard/app.py
```

---

## 🛡️ Preventative Safety Mindset

RoadSense AI shifts safety policy from **mitigation** to **prevention**:
* **Predictive Simulation**: Safety planners can simulate high-risk environments (e.g., heavy rain + night + highway speeds) to anticipate severity index hikes and dispatch patrols.
* **Hotspot Mitigation**: Identified DBSCAN high-density zones indicate structural road layout changes (e.g. requiring a roundabout, traffic signals, or speed breakers) rather than driver errors alone.
* **AI Transparency**: Explainable feature deviation reports justify policy adjustments, speed limit reductions, and safety audits with data-backed reasoning.

# ROADSENSE: Intelligent Road Safety Analytics Platform

# ROADSENSE: Intelligent Road Safety Analytics Platform

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://roadsense-mahesh.streamlit.app/)


ROADSENSE is a next-generation predictive traffic intelligence system that transforms reactive traffic accident analysis into a proactive, preventative road safety dashboard. By leveraging spatial density clustering, machine learning, and explainable AI models, ROADSENSE helps municipal authorities and citizens detect danger areas, predict accident risks under custom weather/light conditions, and understand the underlying feature contributions.

---

## 🚀 Key Features

* **3D Spatial Hotspot Detection (DBSCAN)**: Grouping geographical lat/lon accident coordinates into clusters of High, Medium, and Low risk density, mapped using 3D PyDeck Hexagon overlays.
* **Intelligent Risk Scoring Engine**: Calculates a probability-weighted safety risk index (0–100) using trained machine learning models (comparing Logistic Regression, Decision Tree, Random Forest, and XGBoost).
* **Explainable AI (SHAP Contributions)**: Provides direct insights into why a prediction was made, highlighting which parameters (e.g. speed limit, weather, lighting) contributed positively or negatively to the computed risk margin.
* **Cinematic Dark-Mode Command Center**: A professional Streamlit dashboard featuring glassmorphism layout cards, neon accents, and interactive filtering.

---

## 📁 System Architecture

```text
ROADSENSE/
├── .streamlit/              # Streamlit configuration parameters (config.toml)
├── data/                    # Unified dataset registry
│   ├── Accidents.csv        # Primary accidents dataset (UK raw records)
│   ├── Vehicles.csv         # Primary vehicles dataset (UK raw records)
│   ├── Casualties.csv       # Primary casualties dataset (UK raw records)
│   ├── absence_of_safety_devices_2024.csv           # MoRTH India safety device absence stats
│   ├── accident_rate_registered_vehicles_2024.csv   # MoRTH India registration vs accident rates
│   ├── accident_records_extraordinary.csv           # Indian simulated accident records used in simulator
│   ├── crash_fatalities_by_road_user_2024.csv       # Fatalities by road user category (pedestrians, bikes)
│   ├── india_historical_national_stats.csv          # Indian historical national accident stats
│   ├── india_severity_projections_2005_2030.csv     # MoRTH severity projections (2005 - 2030)
│   ├── india_state_hotspots_2025.csv                # Indian top 10 accident hotspots directory
│   ├── india_state_road_stats_2019_2024.csv         # Indian states road safety performance indices
│   ├── large_cities_road_stats_2024.csv             # Metropolitan road safety statistics
│   ├── tn_collision_causes_2013.csv                 # Tamil Nadu collision causes statistics
│   ├── tn_historical_collisions.csv                 # Tamil Nadu historical collision statistics
│   ├── tn_road_type_share_2013.csv                  # Tamil Nadu road type distribution
│   ├── tn_vehicle_share_2013.csv                    # Tamil Nadu vehicle category distribution
│   ├── type_of_collision_2024.csv                   # MoRTH type of collision classifications
│   ├── type_of_license_2024.csv                     # MoRTH driver licensing accident shares
│   └── type_of_violation_2024.csv                   # MoRTH traffic violation accident shares
├── models/                  # Saved model serializations
│   ├── risk_model.pkl       # General accident risk model (SHAP explainer)
│   └── risk_model_individual.pkl # Indian simulator prediction model (Random Forest)
├── pages/                   # Streamlit sub-pages (Command modules)
│   ├── dashboard.py         # Regional road safety audit (DBSCAN + PyDeck Hexagon map)
│   ├── dashboard_summary.py # Main command center dashboard summary
│   ├── national_report.py   # National road safety intelligence (MoRTH cyber charts)
│   └── risk_predictor.py    # Risk predictor simulator (Multi-parameter simulation)
├── src/                     # Python source packages (data preprocessing & ML core)
│   ├── __init__.py
│   ├── preprocessing.py     # Data pipeline ingestion and merging
│   ├── hotspot_detection.py # DBSCAN density spatial clustering
│   ├── train.py             # Classifier model training and evaluation
│   └── explainability.py    # Local shapley risk factor deviation
├── tests/                   # Automated validation suite
│   └── test_pipeline.py     # Pipeline preprocess integrity validator
├── app.py                   # Main Streamlit entrance block
├── utils.py                 # Common helper utilities (CSS overlays, styling parameters, cached loaders)
├── requirements.txt         # Python package dependencies
└── README.md                # System architectural documentation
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
python tests/test_pipeline.py
```

### 3. Compare Models & Train
Run the model selector script to train the classifiers, log metrics, and export the best model to the `/models` directory:
```bash
python src/train.py
```

### 4. Deploy the Dashboard
Launch the cinematic Streamlit application:
```bash
streamlit run app.py
```

---

## 🛡️ Preventative Safety Mindset

ROADSENSE shifts safety policy from **mitigation** to **prevention**:
* **Predictive Simulation**: Safety planners can simulate high-risk environments (e.g., heavy rain + night + highway speeds) to anticipate severity index hikes and dispatch patrols.
* **Hotspot Mitigation**: Identified DBSCAN high-density zones indicate structural road layout changes (e.g. requiring a roundabout, traffic signals, or speed breakers) rather than driver errors alone.
* **AI Transparency**: Explainable feature deviation reports justify policy adjustments, speed limit reductions, and safety audits with data-backed reasoning.

# Intelligent Road Accident Risk Analysis Using Machine Learning, DBSCAN Hotspot Detection & Explainable SHAP

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn&logoColor=white) ![XGBoost](https://img.shields.io/badge/XGBoost-Model-189AB4) ![SHAP](https://img.shields.io/badge/SHAP-Explainable%20AI-8B5CF6) ![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)

**RoadSense** is an end-to-end **Machine Learning and Road Safety Analytics** system that locates accident hotspots and estimates accident risk. It combines **DBSCAN spatial clustering**, a **0–100 risk scoring engine** and **SHAP explanations** in an interactive **Streamlit** dashboard.

🔗 **Live app:** https://roadsense-mahesh.streamlit.app/

---

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Data Sources](#-data-sources)
- [Getting Started](#-getting-started)
- [Project Structure](#-project-structure)
- [Use Cases](#-use-cases)
- [Author](#-author)

---

## 🎯 Project Overview

RoadSense helps shift road safety from reacting to accidents towards preventing them. Users can explore high-density accident zones, simulate road conditions such as weather and lighting, and see which factors drive each predicted risk.

---

## 🚀 Key Features

| Feature | Description |
|---|---|
| **Hotspot detection** | DBSCAN clusters accident coordinates into high, medium and low density zones, shown on 3D PyDeck hexagon maps. |
| **Risk scoring** | A probability-weighted risk index from 0 to 100. Logistic Regression, Decision Tree, Random Forest and XGBoost models are compared. |
| **Explainable predictions** | SHAP contributions show how factors such as speed limit, weather and lighting raise or lower a predicted risk. |
| **Interactive dashboard** | A dark-themed Streamlit interface with filters, summary views, national reports and a risk simulator. |

---

## 🧰 Tech Stack

- **Language:** Python
- **Dashboard:** Streamlit
- **Machine learning:** scikit-learn, XGBoost
- **Clustering:** DBSCAN
- **Explainability:** SHAP
- **Mapping:** PyDeck

---

## 📊 Data Sources

| Group | Contents |
|---|---|
| UK accident records | Raw accident, vehicle and casualty data |
| MoRTH (India) statistics | National figures on violations, collision types, licensing, safety devices and fatalities |
| Indian state and city statistics | State performance indices, hotspot directory and metropolitan figures |
| Tamil Nadu statistics | Collision causes, historical trends, road types and vehicle shares |
| Simulated records | Simulated Indian accident records used by the risk simulator |

> **Note:** The risk simulator uses simulated Indian records. Its outputs are for demonstration and should not be the sole basis for real safety decisions.

---

## ⚡ Getting Started

### Prerequisites

- Python 3
- pip

### Installation

```bash
git clone <repository-url>
cd ROADSENSE
pip install -r requirements.txt
```

### Usage

1. **Validate the data pipeline**
   ```bash
   python tests/test_pipeline.py
   ```
2. **Train and compare the models.** The best model is saved to `models/`.
   ```bash
   python src/train.py
   ```
3. **Launch the dashboard**
   ```bash
   streamlit run app.py
   ```

---

## 📁 Project Structure

```text
ROADSENSE/
├── .streamlit/                  # Streamlit configuration
├── data/                        # UK, Indian and Tamil Nadu datasets
├── models/
│   ├── risk_model.pkl           # General accident risk model
│   └── risk_model_individual.pkl  # Indian simulator model (Random Forest)
├── pages/
│   ├── dashboard.py             # Regional audit and hotspot map
│   ├── dashboard_summary.py     # Main summary dashboard
│   ├── national_report.py       # National road safety charts
│   └── risk_predictor.py        # Multi-parameter risk simulator
├── src/
│   ├── preprocessing.py         # Data ingestion and merging
│   ├── hotspot_detection.py     # DBSCAN clustering
│   ├── train.py                 # Model training and evaluation
│   └── explainability.py        # SHAP-based risk factor analysis
├── tests/
│   └── test_pipeline.py         # Preprocessing validation
├── app.py                       # Application entry point
├── utils.py                     # Styling and cached loaders
├── requirements.txt
└── README.md
```

---

## 💡 Use Cases

- **Scenario simulation:** Test conditions such as heavy rain at night on a highway to help plan patrols.
- **Road design review:** Use high-density zones to identify locations that may need signals, roundabouts or speed breakers.
- **Policy support:** Use factor explanations to inform safety audits and speed limit reviews.

---

## 👤 Author

**Maheshwar Selvan**

[GitHub](https://github.com/maheshwar0707) · [LinkedIn](https://www.linkedin.com/in/maheshwar-selvan)

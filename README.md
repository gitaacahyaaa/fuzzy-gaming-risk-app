<div align="center">

# Student Gaming Risk Assessment

**Mamdani Fuzzy Inference System** for evaluating gaming addiction risk among university students.

[![Live Demo](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://fuzzy-gaming-risk-app.streamlit.app)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Fuzzy Logic](https://img.shields.io/badge/Fuzzy%20Logic-Mamdani-8A5CF6)

[Live Demo](https://fuzzy-gaming-risk-app.streamlit.app) · [Methodology](#methodology) · [Rule Base](#rule-base) · [Run Locally](#run-locally)

</div>

---

## Overview

Traditional rule-based evaluations rely on rigid binary thresholds that fail to capture gradual behavioral shifts. This project applies **Fuzzy Logic (Mamdani method)** to model uncertainty and graded transitions across behavioral indicators.

Given two inputs, the app produces:

- an interpretable **risk score** (`0–100`)
- a qualitative **diagnosis category** (Low, Moderate, High)
- **real-time membership function** visualizations

| Input | Range |
| :--- | :--- |
| Daily gaming duration | `0–12` hours/day |
| Academic and sleep disruption | `0–10` scale |

## Methodology

### 1. Fuzzification

| Variable | Range | Membership functions | Linguistic terms |
| :--- | :--- | :--- | :--- |
| Daily gaming duration | `0–12` h/day | `trapmf`, `trimf` | Low, Moderate, High |
| Academic and sleep disruption | `0–10` | `trapmf`, `trimf` | Mild, Moderate, Severe |
| Risk level (output) | `0–100` | `trapmf`, `trimf` | Low, Moderate, High |

### 2. Rule Base and Inference

Evaluates **9 `IF-THEN` Mamdani rules** combining gaming duration and disruption, using the minimum operator for `AND` and for implication.

### 3. Defuzzification

Aggregates the active output membership areas and computes a crisp risk score with the **Centroid** (center of gravity) method.

## Rule Base

| Rule | Gaming Duration | Disruption | Risk Level |
| :---: | :--- | :--- | :--- |
| 1 | Low | Mild | Low |
| 2 | Low | Moderate | Low |
| 3 | Low | Severe | Moderate |
| 4 | Moderate | Mild | Low |
| 5 | Moderate | Moderate | Moderate |
| 6 | Moderate | Severe | High |
| 7 | High | Mild | Moderate |
| 8 | High | Moderate | High |
| 9 | High | Severe | High |

## Tech Stack

| Layer | Tools |
| :--- | :--- |
| Language | Python 3.12 |
| Web framework | Streamlit |
| Fuzzy logic | `scikit-fuzzy`, `networkx`, `scipy`, `numpy` |
| Visualization | Matplotlib |

## Run Locally

```bash
git clone https://github.com/<your-username>/fuzzy-gaming-risk-app.git
cd fuzzy-gaming-risk-app

python -m venv .venv
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows

pip install -r requirements.txt
streamlit run app.py
```

The app runs at `http://localhost:8501`.

## Project Structure

```text
fuzzy-gaming-risk-app/
├── .streamlit/
│   └── config.toml     # Streamlit theme and settings
├── .gitignore
├── README.md
├── requirements.txt
├── fuzzy_engine.py     # Membership functions, rules, inference
└── app.py              # Streamlit interface
```

## Disclaimer

This project is for educational and demonstration purposes. It is **not a clinical or diagnostic tool**.

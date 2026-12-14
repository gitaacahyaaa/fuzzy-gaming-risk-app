# Student Gaming Risk Assessment (Mamdani Fuzzy Logic)

A clean, minimalist implementation of a **Mamdani Fuzzy Inference System** built with Python and Streamlit to evaluate gaming addiction risk levels among university students based on daily play duration and academic/sleep disruption.

## Core Components
- **Fuzzification:** Trapezoidal (`trapmf`) and triangular (`trimf`) membership functions for input and output variables.
- **Inference Engine:** 9 `IF-THEN` fuzzy rules evaluating combined behavioral indicators.
- **Defuzzification:** Crisp output score calculation (`0–100`) using the **Centroid** method.
- **Minimalist Interface:** Soft pastel Streamlit interface with real-time membership visualization.

## Project Structure
```text
fuzzy-game-risk-diagnosis/
├── .streamlit/
│   └── config.toml
├── .gitignore
├── README.md
├── requirements.txt
├── fuzzy_engine.py
└── app.py
```

## Run Locally (VS Code)
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

# Student Gaming Risk Assessment — Mamdani Fuzzy Inference System

A minimalist web application implementing a **Mamdani Fuzzy Inference System** built with Python and Streamlit to evaluate gaming addiction risk levels among university students based on daily play duration and academic/sleep disruption.

**Live Demo:** [https://fuzzy-gaming-risk-app.streamlit.app](https://fuzzy-gaming-risk-app.streamlit.app)

## Overview

Traditional rule-based evaluations rely on rigid binary thresholds that fail to capture gradual behavioral shifts. This project applies **Fuzzy Logic (Mamdani Method)** to model uncertainty and graded transitions across behavioral indicators, producing an interpretable risk score (`0–100`), a qualitative diagnosis category, and real-time membership function visualizations.

## Core Methodology

1. **Fuzzification**
   - **Daily Gaming Duration (`0–12` hours/day):** Modeled using trapezoidal (`trapmf`) and triangular (`trimf`) membership functions across `Low`, `Moderate`, and `High` linguistic terms.
   - **Academic & Sleep Disruption (`0–10` scale):** Modeled across `Mild`, `Moderate`, and `Severe` linguistic terms.
   - **Output Risk Level (`0–100` score):** Mapped across `Low`, `Moderate`, and `High` risk sets.
2. **Rule Base & Inference**
   - Evaluates **9 `IF-THEN` Mamdani rules** combining gaming duration and daily disruption using minimum (`AND`) implication.
3. **Defuzzification**
   - Aggregates active output membership areas and computes a crisp risk score via the **Centroid** (center of gravity) method.

## Rule Base Summary

| Rule | Daily Gaming Duration | Academic & Sleep Disruption | Output Risk Level |
| :--- | :--- | :--- | :--- |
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

- **Language:** Python 3.12
- **Web Framework:** Streamlit
- **Fuzzy Logic Engine:** `scikit-fuzzy`, `networkx`, `scipy`, `numpy`
- **Visualization:** Matplotlib

## Project Structure

```text
fuzzy-gaming-risk-app/
├── .streamlit/
│   └── config.toml
├── .gitignore
├── README.md
├── requirements.txt
├── fuzzy_engine.py
└── app.py

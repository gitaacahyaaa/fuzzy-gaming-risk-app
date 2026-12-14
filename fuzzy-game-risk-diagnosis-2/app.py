import streamlit as st
from fuzzy_engine import evaluate_risk, plot_output_membership

st.set_page_config(
    page_title="Student Gaming Risk Assessment",
    layout="centered"
)

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2.2rem;
        padding-bottom: 2.5rem;
        max-width: 760px;
    }
    .hero-card {
        background: linear-gradient(135deg, #F8E5E9 0%, #F3D6DD 100%);
        padding: 1.6rem 1.8rem;
        border-radius: 18px;
        border: 1px solid #EBD0D7;
        margin-bottom: 1.5rem;
    }
    .hero-title {
        font-size: 1.65rem;
        font-weight: 700;
        color: #3D2C35;
        margin: 0 0 0.35rem 0;
        letter-spacing: -0.01em;
    }
    .hero-subtitle {
        font-size: 0.92rem;
        color: #6B535F;
        margin: 0;
    }
    .metric-card {
        background-color: #FFFFFF;
        border: 1px solid #EDD8DE;
        border-radius: 16px;
        padding: 1.15rem 1.3rem;
        box-shadow: 0 4px 14px rgba(180, 120, 138, 0.06);
        margin-bottom: 0.9rem;
    }
    .metric-label {
        font-size: 0.76rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #8A6F7C;
        margin-bottom: 0.3rem;
    }
    .metric-value {
        font-size: 1.45rem;
        font-weight: 700;
        color: #3D2C35;
    }
    .rec-box {
        background-color: #FDF2F5;
        border: 1px solid #E7C4CE;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        color: #4A3540;
        font-size: 0.92rem;
        line-height: 1.55;
        margin-bottom: 1.2rem;
    }
    div.stButton > button {
        border-radius: 12px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        border: none;
        box-shadow: 0 4px 12px rgba(212, 140, 156, 0.25);
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">Student Gaming Risk Assessment</div>
        <p class="hero-subtitle">Mamdani Fuzzy Inference System — Artificial Intelligence Course Project</p>
    </div>
    """,
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)
with col1:
    daily_hours = st.slider(
        "Daily Gaming Duration (Hours / Day)",
        min_value=0.0,
        max_value=12.0,
        value=4.5,
        step=0.5,
        help="Average daily gaming time in the past week."
    )

with col2:
    disruption_score = st.slider(
        "Academic & Sleep Disruption (0 - 10)",
        min_value=0.0,
        max_value=10.0,
        value=5.0,
        step=0.5,
        help="Frequency of delayed assignments or lost sleep."
    )

if st.button("Evaluate Risk Level", type="primary", use_container_width=True):
    score, category, recommendation, risk_sim, risk = evaluate_risk(daily_hours, disruption_score)

    st.markdown("### Fuzzy Mamdani Analysis Result")
    m1, m2 = st.columns(2)
    with m1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Defuzzified Score (0–100)</div>
                <div class="metric-value">{score:.2f}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with m2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Diagnosis Category</div>
                <div class="metric-value">{category}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        f'<div class="rec-box"><strong>Recommendation:</strong> {recommendation}</div>',
        unsafe_allow_html=True
    )

    fig = plot_output_membership(risk, risk_sim)
    st.pyplot(fig)

with st.expander("View Fuzzy Rule Base Details"):
    st.markdown(
        """
        The inference engine evaluates **9 Mamdani IF-THEN rules** with **Centroid defuzzification**:
        1. **IF** Duration is Low **AND** Disruption is Mild **THEN** Risk is Low
        2. **IF** Duration is Low **AND** Disruption is Moderate **THEN** Risk is Low
        3. **IF** Duration is Low **AND** Disruption is Severe **THEN** Risk is Moderate
        4. **IF** Duration is Moderate **AND** Disruption is Mild **THEN** Risk is Low
        5. **IF** Duration is Moderate **AND** Disruption is Moderate **THEN** Risk is Moderate
        6. **IF** Duration is Moderate **AND** Disruption is Severe **THEN** Risk is High
        7. **IF** Duration is High **AND** Disruption is Mild **THEN** Risk is Moderate
        8. **IF** Duration is High **AND** Disruption is Moderate **THEN** Risk is High
        9. **IF** Duration is High **AND** Disruption is Severe **THEN** Risk is High
        """
    )

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt


def build_fuzzy_system():
    # 1. Define Input & Output Variables (Universe of Discourse)
    duration = ctrl.Antecedent(np.arange(0, 13, 0.1), 'gaming_duration')        # 0 - 12 hours/day
    disruption = ctrl.Antecedent(np.arange(0, 11, 0.1), 'activity_disruption') # Scale 0 - 10
    risk = ctrl.Consequent(np.arange(0, 101, 1), 'risk_level')                 # Score 0 - 100

    # 2. Fuzzification (Membership Functions)
    # Input 1: Daily Gaming Duration (hours/day)
    duration['low'] = fuzz.trapmf(duration.universe, [0, 0, 2, 4])
    duration['moderate'] = fuzz.trimf(duration.universe, [3, 5.5, 8])
    duration['high'] = fuzz.trapmf(duration.universe, [7, 9, 12, 12])

    # Input 2: Academic & Sleep Disruption (0 - 10)
    disruption['mild'] = fuzz.trapmf(disruption.universe, [0, 0, 2.5, 4.5])
    disruption['moderate'] = fuzz.trimf(disruption.universe, [3.5, 5.5, 7.5])
    disruption['severe'] = fuzz.trapmf(disruption.universe, [6.5, 8.5, 10, 10])

    # Output: Addiction Risk Level (0 - 100)
    risk['low'] = fuzz.trapmf(risk.universe, [0, 0, 25, 45])
    risk['moderate'] = fuzz.trimf(risk.universe, [35, 55, 75])
    risk['high'] = fuzz.trapmf(risk.universe, [65, 80, 100, 100])

    # 3. Rule Base (9 IF-THEN Rules)
    rules = [
        ctrl.Rule(duration['low'] & disruption['mild'], risk['low']),
        ctrl.Rule(duration['low'] & disruption['moderate'], risk['low']),
        ctrl.Rule(duration['low'] & disruption['severe'], risk['moderate']),
        ctrl.Rule(duration['moderate'] & disruption['mild'], risk['low']),
        ctrl.Rule(duration['moderate'] & disruption['moderate'], risk['moderate']),
        ctrl.Rule(duration['moderate'] & disruption['severe'], risk['high']),
        ctrl.Rule(duration['high'] & disruption['mild'], risk['moderate']),
        ctrl.Rule(duration['high'] & disruption['moderate'], risk['high']),
        ctrl.Rule(duration['high'] & disruption['severe'], risk['high']),
    ]

    # 4. Control System & Simulation
    risk_ctrl = ctrl.ControlSystem(rules)
    risk_sim = ctrl.ControlSystemSimulation(risk_ctrl)

    return risk_sim, duration, disruption, risk


def evaluate_risk(daily_hours: float, disruption_score: float):
    risk_sim, duration, disruption, risk = build_fuzzy_system()

    risk_sim.input['gaming_duration'] = daily_hours
    risk_sim.input['activity_disruption'] = disruption_score

    # 5. Inference & Defuzzification (Centroid)
    risk_sim.compute()
    final_score = float(risk_sim.output['risk_level'])

    if final_score < 40:
        category = "Low Risk (Balanced)"
        recommendation = (
            "Gaming habits remain well balanced. Maintain a healthy routine between "
            "academics, rest, and leisure."
        )
    elif final_score < 70:
        category = "Moderate Risk (Mindful)"
        recommendation = (
            "Gaming patterns are showing mild daily friction. Consider setting a daily "
            "play limit of 2–3 hours and stabilizing sleep routines."
        )
    else:
        category = "High Risk (Action Needed)"
        recommendation = (
            "High gaming intensity is significantly affecting sleep or coursework. "
            "Implement a structured schedule and gradual digital detox."
        )

    return final_score, category, recommendation, risk_sim, risk


def plot_output_membership(risk, risk_sim):
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    fig.patch.set_facecolor('#FFF9FA')
    ax.set_facecolor('#FFFFFF')

    palette = {
        'low': '#8BB89F',
        'moderate': '#E5B567',
        'high': '#D48C9C',
    }

    for label, mf in risk.terms.items():
        color = palette.get(label, '#888888')
        ax.plot(risk.universe, mf.mf, label=label.capitalize(), linewidth=2.2, color=color)
        ax.fill_between(risk.universe, 0, mf.mf, color=color, alpha=0.18)

    result = risk_sim.output['risk_level']
    ax.axvline(
        result,
        color='#3D2C35',
        linestyle='--',
        linewidth=1.6,
        label=f'Centroid ({result:.2f})'
    )

    ax.set_title(
        "Output Membership Functions & Centroid Defuzzification",
        fontsize=11,
        fontweight='bold',
        color='#3D2C35',
        pad=10
    )
    ax.set_xlabel("Risk Level Score (0 - 100)", fontsize=9.5, color='#5C4752')
    ax.set_ylabel("Degree of Membership (μ)", fontsize=9.5, color='#5C4752')
    ax.tick_params(colors='#5C4752', labelsize=8.5)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#E6D3D8')
    ax.spines['bottom'].set_color('#E6D3D8')
    ax.legend(loc="upper left", frameon=True, facecolor='#FFF9FA', edgecolor='#E6D3D8', fontsize=8.5)
    ax.grid(alpha=0.25, color='#D8BFC6')
    plt.tight_layout()
    return fig

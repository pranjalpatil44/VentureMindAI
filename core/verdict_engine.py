#scope
from core.risk_engine import calculate_risk_score
from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


def generate_final_verdict(state):

    if state.verdict_report:
        return state.verdict_report

    score, risk_level = calculate_risk_score(state)

    prompt = f"""
Startup Idea:
{state.selected_opportunity}

Risk Score: {score}
Risk Level: {risk_level}

Provide structured investment verdict:
1. Verdict
2. Strengths
3. Risks
4. Recommendation
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.6,
    )

    report = response.choices[0].message.content

    state.verdict_report = report

    return report
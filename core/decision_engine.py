from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


def generate_decision_report(state):

    if not state.selected_opportunity_full:
        return "No venture selected."

    venture = state.selected_opportunity_full
    simulation = state.simulation_results

    prompt = f"""
You are an elite venture capital decision system.

Based on this startup concept and 6-month projection, provide:

1. Final Go or No-Go verdict
2. Strategic score out of 100
3. Capital intensity rating (Low, Medium, High)
4. Market strength analysis
5. Execution complexity assessment
6. Key risks
7. 6-month strategic roadmap
8. Investment recommendation summary

Startup Concept:
{venture}

Simulation Results:
{simulation}

Write in clean professional report style.
No markdown.
No asterisks.
No bullet symbols.
Clear section headers.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1200,
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Decision engine error: {e}"
from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


def generate_differentiation(state):

    if not state.selected_opportunity_full:
        return "No opportunity selected."

    idea = state.selected_opportunity_full
    venture_model = state.venture_model

   
    # Mode-Specific Focus
    

    if venture_model in ["Physical Product", "Local Service"]:
        mode_focus = """
Focus on:
- Brand differentiation strength
- Cost structure sustainability
- Supply chain risks
- Production scalability
- Demand volatility
"""
    elif venture_model in ["Digital Product / SaaS", "Marketplace / Platform"]:
        mode_focus = """
Focus on:
- Unit economics viability
- Customer acquisition cost risk
- Scalability constraints
- Competitive defensibility
- Network effects
"""
    else:
        mode_focus = """
Focus on:
- Operational complexity
- Margin stacking risk
- Tech dependency vulnerability
- Cross-layer coordination risk
"""

    
    # Prompt
  

    prompt = f"""
You are a sharp venture operator.

Analyze this concept critically.

Title: {idea.get("Title")}
Core Insight: {idea.get("Core Insight")}
Revenue Model: {idea.get("Revenue Model")}
Execution Complexity: {idea.get("Execution Complexity (Low/Medium/High)")}

{mode_focus}

Provide structured output:

Core Strategic Risk:
Weakest Assumption:
How To Strengthen Differentiation:
Profit Optimization Strategy:
Moat Development Strategy:
90-Day Execution Plan:
Long-Term Viability Assessment:

Plain text only.
No markdown.
No asterisks.
Be specific.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=1200,
    )

    return response.choices[0].message.content
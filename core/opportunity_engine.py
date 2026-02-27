from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


def build_bias_context(state):

    industry = (state.industry or "").lower()
    sub = (state.sub_domain or "").lower()
    model = (state.venture_model or "").lower()
    customer = (state.customer_type or "").lower()

    bias = ""

   
    # FOOD LOGIC example
   
    if "food" in industry:

        if "physical" in model and "b2c" in customer:
            bias = """
Bias toward productized, scalable food brands:
- Packaged specialty foods
- Premium niche desserts
- Functional foods
- Branded D2C products
"""

        elif "marketplace" in model:
            bias = """
Bias toward platform-based food concepts:
- Restaurant discovery tech
- Cloud kitchen infrastructure
- Farm distribution networks
- AI-based demand forecasting
"""

   
    # SAAS LOGIC example
   
    elif "saas" in industry or "software" in industry:

        if "b2b" in customer:
            bias = """
Bias toward automation and AI tools:
- Workflow automation SaaS
- AI copilots
- Internal productivity tools
"""

        else:
            bias = """
Bias toward consumer apps:
- Creator tools
- Subscription platforms
- AI consumer utilities
"""

    
    # DEFAULT 

    else:
        bias = f"""
Bias ideas toward this sub-domain specifically:
{sub}
"""

    return bias


def generate_opportunities(state, refinement=None):

    bias_context = build_bias_context(state)

    prompt = f"""
You are an elite venture ideation engine.

Founder Profile:
Industry: {state.industry}
Sub-Domain: {state.sub_domain}
Venture Model: {state.venture_model}
Customer Type: {state.customer_type}
Market Scope: {state.market_scope}

Strategic Bias Instructions:
{bias_context}

Additional Direction:
{refinement if refinement else "None"}

Generate exactly 5 venture ideas.

Each idea must follow this structure EXACTLY:

IDEA X:
Business Name:
Tagline:
Core Problem:
Strategic Insight:
Unique Differentiator:
Target Customer:
Revenue Model:
Scalability Potential:
Execution Difficulty (Low/Medium/High):

No markdown.
No extra commentary.
Only structured output.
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
        return f"ERROR: {str(e)}"
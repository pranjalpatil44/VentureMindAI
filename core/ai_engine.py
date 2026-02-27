from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


def generate_mentor_response(state, user_message):

    # Uses only last 2 messages for lightweight memory
    history = "\n".join(state.mentor_history[-2:]) if hasattr(state, "mentor_history") else ""

    # Extracts only essential venture info not full dictionary
    venture_data = getattr(state, "selected_opportunity_full", None)

    if venture_data and isinstance(venture_data, dict):
        venture_block = f"""
Venture Name: {venture_data.get("Business Name", "N/A")}
Target Customer: {venture_data.get("Target Customer", "N/A")}
Revenue Model: {venture_data.get("Revenue Model", "N/A")}
Differentiator: {venture_data.get("Unique Differentiator", "N/A")}
"""
    else:
        venture_block = "No venture selected yet."

    prompt = f"""
You are a senior startup advisor.

If the user asks about a general concept (like MVP, CAC, LTV, PMF):
1. Explain it clearly in simple terms.
2. Then apply it to their venture if available.

Founder Context:
Budget: {getattr(state, 'budget', 'Unknown')}
Industry: {getattr(state, 'industry', 'Unknown')}
Experience: {getattr(state, 'experience', 'Unknown')}
Hours Available: {getattr(state, 'hours', 'Unknown')}
Market Scope: {getattr(state, 'market_scope', 'Unknown')}

{venture_block}

Recent Context:
{history}

User Question:
{user_message}

Provide practical, structured, concise advice.
No markdown.
No asterisks.
Avoid repeating previous explanations.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4,       
            max_tokens=400          
        )

        reply = response.choices[0].message.content.strip()

    except Exception as e:
        reply = f"AI Mentor Error: {str(e)}"

    # IMPORTANT:
    # This function ONLY returns text.
    # It does NOT modify state.

    return reply
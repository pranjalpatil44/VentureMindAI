#Scope
def calculate_risk_score(state):

    price = float(state.price or 0)
    cost = float(state.cost or 0)
    fixed = float(state.fixed_cost or 0)
    customers = int(state.customers or 0)

    margin = price - cost

    if price <= 0 or margin <= 0:
        margin_score = 0
    else:
        margin_score = min((margin / price) * 100, 100)

    if margin > 0:
        break_even_units = fixed / margin
        if break_even_units < 100:
            break_even_score = 90
        elif break_even_units < 500:
            break_even_score = 70
        else:
            break_even_score = 40
    else:
        break_even_score = 0

    # Time commitment
    if state.hours >= 30:
        time_score = 90
    elif state.hours >= 15:
        time_score = 70
    else:
        time_score = 40

    # Budget mapping
    budget_map = {
        "Low": 40,
        "Medium": 70,
        "High": 90
    }
    budget_score = budget_map.get(state.budget, 70)

    # Customer validation
    if customers >= 100:
        customer_score = 90
    elif customers >= 20:
        customer_score = 70
    else:
        customer_score = 40

    final_score = (
        margin_score * 0.25 +
        break_even_score * 0.20 +
        time_score * 0.15 +
        budget_score * 0.15 +
        customer_score * 0.25
    )

    if final_score >= 75:
        risk_level = "Low Risk"
    elif final_score >= 50:
        risk_level = "Moderate Risk"
    else:
        risk_level = "High Risk"

    state.risk_score = round(final_score, 2)
    state.risk_level = risk_level

    return state.risk_score, state.risk_level
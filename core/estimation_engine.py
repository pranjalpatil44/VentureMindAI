def estimate_financials(state):

    industry_price_map = {
        "Tech": 2000,
        "Food": 300,
        "Fashion": 1200,
        "Education": 1500,
        "Health": 1800,
    }

    base_price = industry_price_map.get(state.industry, 1000)

    if state.business_type == "Service":
        margin_ratio = 0.7
    elif state.business_type == "Product":
        margin_ratio = 0.4
    else:
        margin_ratio = 0.55

    estimated_cost = base_price * (1 - margin_ratio)

    if state.budget == "Low":
        fixed_cost = 5000
        starting_customers = 10
    elif state.budget == "Medium":
        fixed_cost = 15000
        starting_customers = 25
    else:
        fixed_cost = 40000
        starting_customers = 60

    if state.hours < 10:
        starting_customers *= 0.7
    elif state.hours > 30:
        starting_customers *= 1.3

    return {
        "price": round(base_price, 2),
        "cost": round(estimated_cost, 2),
        "fixed_cost": round(fixed_cost, 2),
        "customers": int(starting_customers)
    }
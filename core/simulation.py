def run_simulation(state):

  
    # SAFE BUDGET
    
    try:
        budget = float(state.budget)
    except:
        budget = 100000  # fallback

   
    # VENTURE DATA
  
    venture = getattr(state, "selected_opportunity_full", {})

    revenue_model = venture.get("Revenue Model", "").lower()
    target_customer = venture.get("Target Customer", "").lower()

   
    # DYNAMIC INDUSTRY LOGIC
    

    # Pricing power
    if "premium" in revenue_model or "luxury" in target_customer:
        price_multiplier = 1.4
    elif "subscription" in revenue_model:
        price_multiplier = 0.9
    else:
        price_multiplier = 1.0

    base_price = max(budget * 0.03, 500)
    state.price = base_price * price_multiplier

    # Cost structure
    state.fixed_cost = budget * 0.25
    state.variable_cost = state.price * 0.35

    # Growth logic
    if "online" in revenue_model:
        state.growth_rate = 0.20
    else:
        state.growth_rate = 0.12

    state.churn_rate = 0.05

    state.initial_customers = max(int(budget / 20000), 15)

    customers = state.initial_customers
    cumulative_profit = 0
    results = []

   
    # 6-MONTH PROJECTION
   
    for month in range(1, 7):

        customers = int(customers * (1 + state.growth_rate))
        churned = int(customers * state.churn_rate)
        customers -= churned

        revenue = customers * state.price
        variable_total = customers * state.variable_cost
        total_cost = state.fixed_cost + variable_total

        profit = revenue - total_cost
        cumulative_profit += profit

        results.append({
            "month": month,
            "customers": customers,
            "revenue": int(revenue),
            "profit": int(profit),
            "cumulative_profit": int(cumulative_profit)
        })

    state.simulation_results = results
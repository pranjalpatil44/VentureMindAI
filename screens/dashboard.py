import flet as ft


def build_dashboard_screen(page, state):

    results = getattr(state, "simulation_results", [])

    if not results:
        return ft.Container(
            padding=40,
            content=ft.Text("Run simulation first.")
        )

    venture = state.selected_opportunity_full.get("Business Name", "-")
    budget = float(state.budget)

    final_revenue = results[-1]["revenue"]
    cumulative_profit = results[-1]["cumulative_profit"]
    total_revenue = sum(r["revenue"] for r in results)
    final_customers = results[-1]["customers"]

    break_even = next(
        (r["month"] for r in results if r["profit"] > 0),
        "Not Achieved"
    )

    margin = (cumulative_profit / total_revenue * 100) if total_revenue else 0
    contribution_margin = (
        ((state.price - state.variable_cost) / state.price) * 100
        if state.price else 0
    )

   
    # KPI GRID (STRUCTURED)
   

    def kpi(title, value):
        return ft.Container(
            padding=18,
            border_radius=12,
            bgcolor="#F8FAFC",
            expand=True,
            content=ft.Column([
                ft.Text(title, size=12, color="#64748B"),
                ft.Text(str(value), size=22, weight="bold")
            ])
        )

    kpi_grid = ft.Column([
        ft.Row([
            kpi("Venture", venture),
            kpi("Budget", f"₹{int(budget)}"),
            kpi("6M Revenue", f"₹{int(total_revenue)}"),
        ], spacing=15),

        ft.Row([
            kpi("Cumulative Profit", f"₹{int(cumulative_profit)}"),
            kpi("Profit Margin", f"{margin:.1f}%"),
            kpi("Break-even Month", break_even),
        ], spacing=15),

        ft.Row([
            kpi("Final Customers", final_customers),
            kpi("Contribution Margin", f"{contribution_margin:.1f}%"),
            kpi("Price per Customer", f"₹{int(state.price)}"),
        ], spacing=15),
    ], spacing=15)

   
    #  AXIS CHART 
   

    def professional_chart(title, key, color):

        max_val = max(abs(r[key]) for r in results)
        if max_val == 0:
            max_val = 1

        scale = [0,
                 int(max_val * 0.25),
                 int(max_val * 0.5),
                 int(max_val * 0.75),
                 int(max_val)]

        y_labels = ft.Column(
            [
                ft.Text(str(v), size=10)
                for v in reversed(scale)
            ],
            height=220,
            alignment="space_between"
        )

        bars = []

        for r in results:
            val = r[key]
            height = (abs(val) / max_val) * 220

            bar_color = (
                "#16A34A" if key == "profit" and val >= 0
                else "#DC2626" if key == "profit"
                else color
            )

            bars.append(
                ft.Column(
                    [
                        ft.Container(
                            width=28,
                            height=height,
                            bgcolor=bar_color,
                            border_radius=6
                        ),
                        ft.Text(f"M{r['month']}", size=11)
                    ],
                    alignment="end",
                    horizontal_alignment="center"
                )
            )

        chart_area = ft.Row(
            [
                y_labels,
                ft.Row(
                    bars,
                    spacing=20,
                    alignment="end"
                )
            ],
            spacing=20
        )

        return ft.Container(
            padding=20,
            border_radius=12,
            bgcolor="#FFFFFF",
            content=ft.Column([
                ft.Text(title, size=18, weight="bold"),
                ft.Text(
                    f"This chart illustrates monthly {key} performance across 6 months.",
                    size=12,
                    color="#64748B"
                ),
                chart_area
            ], spacing=12)
        )

    revenue_chart = professional_chart("Revenue Trend (₹)", "revenue", "#3B82F6")
    profit_chart = professional_chart("Profit Trend (₹)", "profit", "#3B82F6")
    customer_chart = professional_chart("Customer Growth", "customers", "#F59E0B")

   
    # UNIT ECONOMICS PANEL
   

    unit_panel = ft.Container(
        padding=20,
        border_radius=12,
        bgcolor="#F1F5F9",
        content=ft.Column([
            ft.Text("Unit Economics & Cost Structure", size=18, weight="bold"),
            ft.Text(f"Price per Customer: ₹{int(state.price)}"),
            ft.Text(f"Variable Cost per Customer: ₹{int(state.variable_cost)}"),
            ft.Text(f"Fixed Monthly Cost: ₹{int(state.fixed_cost)}"),
            ft.Text(f"Contribution Margin: {contribution_margin:.1f}%"),
            ft.Text(
                "Higher contribution margin accelerates break-even and scalability."
            ),
        ], spacing=6)
    )

    
    # STRATEGIC HEALTH
  

    if cumulative_profit < 0:
        health = "High Risk – Business not profitable."
    elif margin < 15:
        health = "Low Margin – Cost optimization required."
    elif margin < 30:
        health = "Moderate Stability – Scaling cautiously."
    else:
        health = "Strong Scaling – Healthy profitability."

    insight_panel = ft.Container(
        padding=20,
        border_radius=12,
        bgcolor="#E0F2FE",
        content=ft.Column([
            ft.Text("Strategic Interpretation", size=18, weight="bold"),
            ft.Text(f"Financial Health Status: {health}"),
            ft.Text(
                "Revenue growth reflects acquisition efficiency and pricing leverage."
            ),
            ft.Text(
                "Profit trajectory shows fixed-cost absorption strength."
            ),
            ft.Text(
                "Improving retention or pricing power increases long-term margin."
            ),
        ], spacing=6)
    )

    
    # FINAL STRUCTURED LAYOUT
  

    return ft.Container(
        padding=40,
        expand=True,
        content=ft.Column(
            [
                ft.Text("Executive Strategic Dashboard", size=36, weight="bold"),
                ft.Divider(),
                kpi_grid,
                ft.Container(height=30),
                ft.Row(
                    [
                        revenue_chart,
                        profit_chart
                    ],
                    spacing=25
                ),
                ft.Container(height=25),
                customer_chart,
                ft.Container(height=25),
                unit_panel,
                ft.Container(height=25),
                insight_panel,
            ],
            scroll="auto",
            spacing=20
        )
    )
import flet as ft
from core.simulation import run_simulation


def build_simulation_screen(page, state, navigate):

    column = ft.Column(scroll="auto", expand=True, spacing=35)

    
    # HEADER
    

    title = ft.Text("Financial Simulation Engine", size=34, weight="bold")
    subtitle = ft.Text(
        "6-Month Revenue, Profitability & Break-Even Projection",
        color="#6B7280"
    )

    column.controls.extend([title, subtitle, ft.Divider()])

  
    # RUN SIMULATION BUTTON
 

    def run_clicked(e):
        run_simulation(state)
        navigate("simulation")

    run_button = ft.ElevatedButton(
        "Run Financial Simulation",
        bgcolor="#2563EB",
        color="white",
        on_click=run_clicked
    )

    column.controls.append(run_button)

    
    # TABLE SECTION (FIXED LAYOUT)
    

    if state.simulation_results:

        column.controls.append(ft.Container(height=25))

        header_row = ft.Row(
            [
                table_header("Month"),
                table_header("Customers"),
                table_header("Revenue"),
                table_header("Monthly Profit"),
                table_header("Cumulative Profit"),
            ],
            expand=True
        )

        column.controls.append(header_row)
        column.controls.append(ft.Divider())

        for row in state.simulation_results:

            data_row = ft.Row(
                [
                    table_cell(row["month"]),
                    table_cell(row["customers"]),
                    table_cell(f"₹{row['revenue']}"),
                    table_cell(
                        f"₹{row['profit']}",
                        color="green" if row["profit"] >= 0 else "red"
                    ),
                    table_cell(
                        f"₹{row['cumulative_profit']}",
                        color="green" if row["cumulative_profit"] >= 0 else "red"
                    ),
                ],
                expand=True
            )

            column.controls.append(data_row)

       
        # BREAK EVEN
      

        break_even_month = next(
            (r["month"] for r in state.simulation_results if r["profit"] > 0),
            None
        )

        column.controls.append(ft.Container(height=20))

        if break_even_month:
            column.controls.append(
                ft.Text(
                    f"Break-even achieved in Month {break_even_month}.",
                    size=16,
                    weight="bold",
                    color="green"
                )
            )
        else:
            column.controls.append(
                ft.Text(
                    "No break-even achieved within 6 months.",
                    size=16,
                    weight="bold",
                    color="red"
                )
            )

       
        # FACTORS AFFECTING THIS BUSINESS (DYNAMIC)
       

        venture_name = ""
        if hasattr(state, "selected_opportunity_full"):
            venture_name = state.selected_opportunity_full.get("Business Name", "")

        column.controls.append(ft.Container(height=30))

        analysis_panel = ft.Container(
            padding=30,
            border_radius=18,
            bgcolor="#F3F4F6",
            content=ft.Column(
                [
                    ft.Text(
                        f"Financial Risk Drivers for {venture_name or 'Selected Venture'}",
                        size=18,
                        weight="bold"
                    ),

                    factor_section(
                        "Customer Acquisition Rate",
                        "How it affects:",
                        "Higher acquisition accelerates revenue growth.",
                        "Why it matters for this business:",
                        "If marketing channels convert efficiently, scaling becomes predictable."
                    ),

                    factor_section(
                        "Customer Churn",
                        "How it affects:",
                        "High churn reduces lifetime value and weakens compounding growth.",
                        "Why it matters for this business:",
                        "Retention determines whether monthly growth compounds or stagnates."
                    ),

                    factor_section(
                        "Pricing Power",
                        "How it affects:",
                        "Higher pricing increases contribution margin.",
                        "Why it matters for this business:",
                        "Premium positioning allows faster break-even and stronger margins."
                    ),

                    factor_section(
                        "Fixed Cost Structure",
                        "How it affects:",
                        "High fixed costs delay profitability.",
                        "Why it matters for this business:",
                        "Lean operations allow earlier positive cash flow."
                    ),

                    factor_section(
                        "Variable Cost Efficiency",
                        "How it affects:",
                        "Lower variable cost improves gross margin.",
                        "Why it matters for this business:",
                        "Operational efficiency determines scalability."
                    ),

                    factor_section(
                        "Market Demand Volatility",
                        "How it affects:",
                        "Unstable demand increases financial uncertainty.",
                        "Why it matters for this business:",
                        "Seasonal or trend-driven markets affect revenue predictability."
                    ),

                    factor_section(
                        "Competitive Pressure",
                        "How it affects:",
                        "Pricing wars compress margins.",
                        "Why it matters for this business:",
                        "Strong differentiation protects profitability."
                    ),
                ],
                spacing=15
            )
        )

        column.controls.append(analysis_panel)

        
        # NAVIGATE TO DECISION ENGINE
        

        column.controls.append(ft.Container(height=25))

        decision_button = ft.ElevatedButton(
            "Proceed to Decision Engine",
            bgcolor="#111827",
            color="white",
            on_click=lambda e: navigate("decision")
        )

        column.controls.append(decision_button)

    return ft.Container(
        padding=40,
        expand=True,
        content=column
    )



# TABLE(RESPONSIVE)


def table_header(text):
    return ft.Container(
        expand=True,
        content=ft.Text(text, weight="bold")
    )


def table_cell(value, color="#111827"):
    return ft.Container(
        expand=True,
        content=ft.Text(str(value), color=color)
    )



# FACTOR SECTION


def factor_section(title, label1, text1, label2, text2):
    return ft.Column(
        [
            ft.Text(title, weight="bold"),
            ft.Text(label1, weight="bold", size=13),
            ft.Text(text1, size=13),
            ft.Text(label2, weight="bold", size=13),
            ft.Text(text2, size=13),
        ],
        spacing=4
    )
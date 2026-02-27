import flet as ft


def build_founder_screen(page, state, navigate):

    column = ft.Column(scroll="auto", spacing=25, expand=True)

    title = ft.Text("Founder Profile", size=32, weight="bold")
    column.controls.extend([title, ft.Divider()])

    name = ft.TextField(label="Founder Name", border_radius=12)

    industry = ft.TextField(
        label="Industry",
        hint_text="e.g. SaaS, Food, AI, Fashion, FinTech, Education...",
        border_radius=12,
    )

    sub_domain = ft.TextField(
        label="Specific Sub-Domain",
        hint_text="e.g. Subscription SaaS, Streetwear Brand, EdTech App, D2C Skincare...",
        border_radius=12,
    )

    venture_model = ft.Dropdown(
        label="Venture Model",
        options=[
            ft.dropdown.Option("Physical Product"),
            ft.dropdown.Option("Digital Product"),
            ft.dropdown.Option("Marketplace"),
            ft.dropdown.Option("Service"),
        ],
    )

    customer_type = ft.Dropdown(
        label="Customer Type",
        options=[
            ft.dropdown.Option("B2C"),
            ft.dropdown.Option("B2B"),
            ft.dropdown.Option("Hybrid"),
        ],
    )

    market_scope = ft.Dropdown(
        label="Market Scope",
        options=[
            ft.dropdown.Option("Local"),
            ft.dropdown.Option("National"),
            ft.dropdown.Option("Global"),
        ],
    )

    budget = ft.TextField(label="Initial Budget (₹)")
    hours = ft.TextField(label="Hours Per Week")
    experience = ft.Dropdown(
        label="Experience Level",
        options=[
            ft.dropdown.Option("Beginner"),
            ft.dropdown.Option("Intermediate"),
            ft.dropdown.Option("Advanced"),
        ],
    )

    def save_founder(e):

        if not sub_domain.value:
            page.snack_bar = ft.SnackBar(
                ft.Text("Sub-Domain is required."),
                open=True,
            )
            page.update()
            return

        state.name = name.value
        state.industry = industry.value
        state.sub_domain = sub_domain.value
        state.venture_model = venture_model.value
        state.customer_type = customer_type.value
        state.market_scope = market_scope.value
        state.budget = budget.value
        state.hours = hours.value
        state.experience = experience.value

        navigate("opportunity")

    save_button = ft.Button(
        content=ft.Text("Save & Continue"),
        style=ft.ButtonStyle(bgcolor="#2563EB", color="white"),
        on_click=save_founder,
    )

    column.controls.extend([
        name,
        industry,
        sub_domain,
        venture_model,
        customer_type,
        market_scope,
        budget,
        hours,
        experience,
        save_button
    ])

    return ft.Container(padding=40, expand=True, content=column)
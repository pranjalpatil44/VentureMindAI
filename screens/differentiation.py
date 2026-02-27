import flet as ft
from core.differentiation_engine import generate_differentiation


def build_differentiation_screen(page, state, navigate):

    column = ft.Column(scroll="auto", expand=True, spacing=25)

    title = ft.Text("Differentiation Engine", size=34, weight="bold")
    subtitle = ft.Text("Strategic Competitive Positioning Analysis", color="#6B7280")

    column.controls.extend([title, subtitle, ft.Divider()])

    if not state.selected_opportunity_full:
        column.controls.append(ft.Text("No venture selected.", color="red"))
        return ft.Container(padding=40, content=column)

    venture = state.selected_opportunity_full
    name = venture.get("Business Name", "Selected Venture")

    header = ft.Container(
        padding=30,
        border_radius=18,
        bgcolor="#111827",
        content=ft.Column([
            ft.Text(name, size=26, weight="bold", color="white"),
            ft.Text("Competitive Differentiation Report", color="#9CA3AF")
        ])
    )

    column.controls.append(header)

    raw_analysis = generate_differentiation(state)

    # Remove markdowns 
    clean_text = raw_analysis.replace("**", "")

    analysis_card = ft.Container(
        padding=30,
        border_radius=18,
        bgcolor="#F9FAFB",
        content=ft.Text(clean_text, size=14, color="#111827")
    )

    column.controls.append(analysis_card)

    next_button = ft.Button(
        content=ft.Text("Proceed to Simulation"),
        style=ft.ButtonStyle(bgcolor="#2563EB", color="white"),
        on_click=lambda e: navigate("simulation")
    )

    column.controls.append(next_button)

    return ft.Container(padding=40, expand=True, content=column)
import flet as ft
from core.decision_engine import generate_decision_report


def build_decision_screen(page, state, navigate):

    column = ft.Column(scroll="auto", expand=True, spacing=25)

    title = ft.Text("Decision Intelligence Engine", size=34, weight="bold")
    subtitle = ft.Text(
        "Strategic Investment Evaluation & Venture Verdict",
        color="#6B7280"
    )

    column.controls.extend([title, subtitle, ft.Divider()])

    if not state.selected_opportunity_full:
        column.controls.append(ft.Text("No venture selected.", color="red"))
        return ft.Container(padding=40, content=column)

    report = generate_decision_report(state).replace("**", "")

    report_card = ft.Container(
        padding=30,
        border_radius=18,
        bgcolor="#F9FAFB",
        content=ft.Text(report, size=14)
    )

    column.controls.append(report_card)

    # NEW BUTTON
    dashboard_button = ft.Button(
        content=ft.Text("Go to Executive Dashboard"),
        style=ft.ButtonStyle(bgcolor="#111827", color="white"),
        on_click=lambda e: navigate("dashboard")
    )

    column.controls.append(dashboard_button)

    return ft.Container(padding=40, expand=True, content=column)
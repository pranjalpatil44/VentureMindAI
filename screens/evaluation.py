import flet as ft
from core.evaluation_engine import evaluate_venture


def build_evaluation_screen(page, state):

    column = ft.Column(scroll="auto", spacing=20)

    title = ft.Text("Venture Evaluation Engine", size=30, weight="bold")
    column.controls.append(title)
    column.controls.append(ft.Divider())

    output_text = ft.Text(value="", selectable=True)

    def run_evaluation(e):
        result = evaluate_venture(state)
        state.simulation_result = result
        output_text.value = result
        page.update()

    column.controls.append(
        ft.ElevatedButton(
            "Run Viability Evaluation",
            on_click=run_evaluation,
            bgcolor="#7C3AED",
            color="white"
        )
    )

    column.controls.append(output_text)

    return ft.Container(padding=40, expand=True, content=column)
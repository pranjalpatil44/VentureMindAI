import flet as ft
from core.evaluation_engine import evaluate_venture
from core.decision_engine import interpret_viability


def build_evaluation_screen(page, state):

    column = ft.Column(scroll="auto", spacing=20, expand=True)

    title = ft.Text("Venture Evaluation Engine", size=30, weight="bold")
    column.controls.append(title)
    column.controls.append(ft.Divider())

    output_text = ft.Text(value="", selectable=True)
    verdict_text = ft.Text(weight="bold", size=16)

    score_section = ft.Column(spacing=10)

    def build_score_bar(label, value):
        return ft.Column([
            ft.Text(f"{label}: {value}/10"),
            ft.ProgressBar(value=value / 10, width=400)
        ])

    def run_evaluation(e):

        if not state.selected_opportunity_full:
            page.snack_bar = ft.SnackBar(
                ft.Text("Please select an idea first."),
                open=True
            )
            page.update()
            return

        # Clear previous scores
        score_section.controls.clear()

        result_text = evaluate_venture(state)
        scores = state.evaluation_scores

        verdict = interpret_viability(scores["OverallIndex"])

        output_text.value = result_text

        verdict_text.value = (
            f"Computed Overall Index: {scores['OverallIndex']}/100\n"
            f"Confidence Estimate: {scores['Confidence']}%\n\n"
            f"AI Verdict:\n{verdict}"
        )

        score_section.controls.append(build_score_bar("Feasibility", scores["Feasibility"]))
        score_section.controls.append(build_score_bar("Scalability", scores["Scalability"]))
        score_section.controls.append(build_score_bar("Risk", scores["Risk"]))
        score_section.controls.append(build_score_bar("Alignment", scores["Alignment"]))
        score_section.controls.append(build_score_bar("Capital Efficiency", scores["Capital"]))

        page.update()

    run_button = ft.ElevatedButton(
        "Run Viability Evaluation",
        on_click=run_evaluation,
        bgcolor="#7C3AED",
        color="white"
    )

    column.controls.append(run_button)
    column.controls.append(ft.Divider())
    column.controls.append(output_text)
    column.controls.append(ft.Container(height=10))
    column.controls.append(verdict_text)
    column.controls.append(ft.Container(height=20))
    column.controls.append(score_section)

    return ft.Container(padding=40, expand=True, content=column)
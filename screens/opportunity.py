import flet as ft
import re
from core.opportunity_engine import generate_opportunities


def build_opportunity_screen(page, state, navigate):

    column = ft.Column(scroll="auto", expand=True, spacing=25)

   
    # HEADER
  

    title = ft.Text(
        "Opportunity Engine",
        size=34,
        weight="bold"
    )

    subtitle = ft.Text(
        "AI-Powered Venture Idea Generation",
        color="#6B7280"
    )

    column.controls.extend([title, subtitle, ft.Divider()])

   
    # INPUT FIELD
   

    direction_input = ft.TextField(
        hint_text="Refine or pivot direction (niche, pricing, target segment, model shift...)",
        border_radius=12,
        expand=True,
    )

    column.controls.append(direction_input)

    
    # GENERATE BUTTON (UNDER INPUT)
   

    def generate_clicked(e):
        page.snack_bar = ft.SnackBar(
            ft.Text("Generating ideas..."),
            open=True
        )

        result = generate_opportunities(state)
        state.generated_opportunities = result

        render_ideas(result)

    generate_button = ft.Button(
        content=ft.Text("Generate Ideas"),
        style=ft.ButtonStyle(
            bgcolor="#2563EB",
            color="white",
        ),
        on_click=generate_clicked,
    )

    column.controls.append(generate_button)

    
    # IDEA RENDER FUNCTION
   

    def render_ideas(result):

        # Reset layout 
        column.controls = [
            title,
            subtitle,
            ft.Divider(),
            direction_input,
            generate_button,
        ]

        if not result or "IDEA" not in result:
            column.controls.append(
                ft.Text(
                    "AI did not return structured ideas.",
                    color="red"
                )
            )
            page.update()
            return

        ideas = re.split(r"\bIDEA\s+\d+:", result)

        for idea_text in ideas:
            idea_text = idea_text.strip()
            if not idea_text:
                continue

            lines = idea_text.split("\n")
            idea_data = {}

            for line in lines:
                if ":" in line:
                    key, value = line.split(":", 1)
                    idea_data[key.strip()] = value.strip()

            business_name = idea_data.get("Business Name")
            if not business_name:
                continue

            def select_venture(e, data=idea_data):
                state.selected_opportunity_full = data
                navigate("differentiation")

            card = ft.Container(
                padding=25,
                border_radius=18,
                bgcolor="white",
                shadow=ft.BoxShadow(
                    blur_radius=12,
                    color="#00000020",
                    offset=ft.Offset(0, 4),
                ),
                content=ft.Column(
                    [
                        ft.Text(
                            business_name,
                            size=22,
                            weight="bold"
                        ),

                        ft.Text(
                            idea_data.get("Tagline", ""),
                            italic=True,
                            color="#6B7280"
                        ),

                        ft.Divider(),

                        section("Core Problem", idea_data.get("Core Problem")),
                        section("Strategic Insight", idea_data.get("Strategic Insight")),
                        section("Unique Differentiator", idea_data.get("Unique Differentiator")),
                        section("Target Customer", idea_data.get("Target Customer")),
                        section("Revenue Model", idea_data.get("Revenue Model")),

                        ft.Container(height=10),

                        ft.Button(
                            content=ft.Text("Select This Venture"),
                            style=ft.ButtonStyle(
                                bgcolor="#111827",
                                color="white"
                            ),
                            on_click=select_venture
                        ),
                    ],
                    spacing=6
                )
            )

            column.controls.append(card)

       
        # REGENERATE BUTTON (AFTER IDEAS)
        

        column.controls.append(ft.Container(height=15))

        def regenerate_clicked(e):
            page.snack_bar = ft.SnackBar(
                ft.Text("Regenerating ideas..."),
                open=True
            )

            result = generate_opportunities(
                state,
                direction_input.value
            )

            state.generated_opportunities = result
            render_ideas(result)

        regenerate_button = ft.Button(
            content=ft.Text("Regenerate Ideas"),
            style=ft.ButtonStyle(
                bgcolor="#0F172A",
                color="white"
            ),
            on_click=regenerate_clicked
        )

        column.controls.append(regenerate_button)

        page.update()

   
    # SECTION HELPER
   

    def section(title_text, content_text):
        return ft.Column(
            [
                ft.Text(title_text, weight="bold", size=14),
                ft.Text(content_text or "-", size=13, color="#374151"),
            ],
            spacing=3
        )

    return ft.Container(
        padding=40,
        expand=True,
        content=column
    )
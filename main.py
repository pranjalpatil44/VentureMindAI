import flet as ft
from core.state import AppState

from screens.founder import build_founder_screen
from screens.opportunity import build_opportunity_screen
from screens.differentiation import build_differentiation_screen
from screens.simulation import build_simulation_screen
from screens.decision import build_decision_screen
from screens.dashboard import build_dashboard_screen
from screens.mentor_panel import build_mentor_panel  # ✅ IMPORT REAL PANEL


def main(page: ft.Page):

   
    # PAGE CONFIG
    

    page.title = "VentureMind AI"
    page.window_width = 1500
    page.window_height = 900
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.spacing = 0

    state = AppState()

   
    # MAIN CONTENT AREA
    

    content_area = ft.Container(expand=True, padding=40)

    
    # REAL AI MENTOR PANEL
 

    mentor_panel = build_mentor_panel(page, state)

   
    # NAVIGATION FUNCTION
  

    def change_screen(screen_name):
        content_area.content = screens[screen_name]()
        page.update()

   
    # SCREENS DICTIONARY
  

    screens = {
        "dashboard": lambda: build_dashboard_screen(page, state),
        "founder": lambda: build_founder_screen(page, state, change_screen),
        "opportunity": lambda: build_opportunity_screen(page, state, change_screen),
        "differentiation": lambda: build_differentiation_screen(page, state, change_screen),
        "simulation": lambda: build_simulation_screen(page, state, change_screen),
        "decision": lambda: build_decision_screen(page, state, change_screen),
    }

   
    # SIDEBAR
   

    sidebar = ft.Container(
        width=250,
        bgcolor="#F9FAFB",
        padding=20,
        content=ft.Column(
            [
                ft.Text("VentureMind AI", size=22, weight="bold"),
                ft.Divider(),
                ft.TextButton("Founder Profile", on_click=lambda e: change_screen("founder")),
                ft.TextButton("Opportunity Engine", on_click=lambda e: change_screen("opportunity")),
                ft.TextButton("Differentiation Engine", on_click=lambda e: change_screen("differentiation")),
                ft.TextButton("Simulation Engine", on_click=lambda e: change_screen("simulation")),
                ft.TextButton("Decision Engine", on_click=lambda e: change_screen("decision")),
                ft.TextButton("Dashboard", on_click=lambda e: change_screen("dashboard")),
            ],
            spacing=10,
        ),
    )

   
    # MAIN LAYOUT
  

    layout = ft.Row(
        [
            sidebar,
            content_area,
            mentor_panel,  # REAL AI PANEL USED HERE
        ],
        expand=True,
    )

    page.add(layout)

    # Default screen
    change_screen("founder")


ft.run(main)

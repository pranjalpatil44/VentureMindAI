import flet as ft


def build_sidebar(page, state, content_area, screens):

    active_button = {"ref": None}
    nav_buttons = []

    # Screen Change Handler
    
    def change_screen(key, button):
        content_area.content = screens[key]()
        page.update()

        
        # Reset previous button style
        if active_button["ref"]:
            active_button["ref"].bgcolor = "transparent"
            active_button["ref"].content.color = "#475569"

        # Highlight current button
        button.bgcolor = "#E0E7FF"
        button.content.color = "#1D4ED8"

        active_button["ref"] = button

        page.update()

    # Create Navigation Button 
    def nav_button(label, screen_key):

        btn = ft.Container(
            content=ft.Text(label, size=14, weight="w500", color="#475569"),
            padding=12,
            border_radius=20,
            bgcolor="transparent",
            on_click=lambda e: change_screen(screen_key, btn),
        )

        nav_buttons.append(btn)
        return btn

    # Sidebar Layout
    sidebar = ft.Container(
        width=260,
        bgcolor="white",
        padding=25,
        content=ft.Column(
            [
                ft.Text("VentureMind AI", size=20, weight="bold"),
                ft.Divider(),

                nav_button("Founder Profile", "founder"),
                nav_button("Opportunity Engine", "opportunity"),
                nav_button("Differentiation Engine", "differentiation"),
                nav_button("Simulation Engine", "simulation"),
                nav_button("Decision Engine", "decision"),
                nav_button("Dashboard", "dashboard"),
            ],
            spacing=10,
            scroll="auto",
        )
    )

    return sidebar, nav_buttons
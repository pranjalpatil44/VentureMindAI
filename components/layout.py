import flet as ft

def build_layout(sidebar, content_area, mentor_panel):
    return ft.Row(
        [
            sidebar,
            content_area,
            mentor_panel
        ],
        expand=True
    )
import os
import main

import flet as ft

ft.app(
    target=main.main,
    view=ft.WEB_BROWSER,
    port=int(os.environ.get("PORT", 8000))
)
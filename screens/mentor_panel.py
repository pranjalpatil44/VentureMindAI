import flet as ft
import threading
from core.ai_engine import generate_mentor_response


def build_mentor_panel(page, state):

    if not hasattr(state, "mentor_history"):
        state.mentor_history = []

    # ------------------------
    # CHAT DISPLAY
    # ------------------------

    chat_display = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        spacing=10,
    )

    # ------------------------
    # RENDER CHAT
    # ------------------------

    def render_chat():
        chat_display.controls.clear()

        for message in state.mentor_history:

            is_user = message.startswith("User:")
            clean_text = message.replace("User: ", "").replace("AI: ", "")

            bubble = ft.Container(
                content=ft.Text(
                    clean_text,
                    size=13,
                    selectable=True,
                    expand=True,
                ),
                bgcolor="#2563EB" if is_user else "#E5E7EB",
                padding=12,
                border_radius=12,
                expand=True,  # VERY IMPORTANT
            )

            chat_display.controls.append(
                ft.Row(
                    [bubble],
                    alignment=ft.MainAxisAlignment.END if is_user else ft.MainAxisAlignment.START,
                    expand=True,  # VERY IMPORTANT
                )
            )

        page.update()

    # ------------------------
    # INPUT
    # ------------------------

    mentor_input = ft.TextField(
        hint_text="Ask your AI mentor anything...",
        expand=True,
        border_radius=20,
    )

    send_button = ft.ElevatedButton(
        "Send",
        bgcolor="#1E40AF",
        color="white",
    )

    # ------------------------
    # BACKGROUND AI CALL
    # ------------------------

    def get_ai_response(user_text, thinking_index):
        try:
            reply = generate_mentor_response(state, user_text)
        except Exception as e:
            reply = f"Error: {str(e)}"

        # Replace thinking line
        state.mentor_history[thinking_index] = f"AI: {reply}"

        send_button.disabled = False
        render_chat()

    # ------------------------
    # SEND
    # ------------------------

    def send_message(e):

        user_text = mentor_input.value.strip()

        if not user_text:
            return

        mentor_input.value = ""

        # Append user
        state.mentor_history.append(f"User: {user_text}")

        # Append thinking
        state.mentor_history.append("AI: Thinking...")
        thinking_index = len(state.mentor_history) - 1

        send_button.disabled = True
        render_chat()

        threading.Thread(
            target=get_ai_response,
            args=(user_text, thinking_index),
        ).start()

    mentor_input.on_submit = send_message
    send_button.on_click = send_message

    render_chat()

    return ft.Container(
        width=420,
        padding=20,
        bgcolor="#F3F4F6",
        content=ft.Column(
            [
                ft.Text("AI Business Mentor", size=18, weight="bold"),
                ft.Divider(),
                chat_display,
                ft.Row(
                    [
                        mentor_input,
                        send_button,
                    ],
                    spacing=10,
                ),
            ],
            expand=True,
        ),
    )
#scope
import flet as ft
import threading
from core.ai_engine import generate_mentor_response


def build_mentor_panel(page, state):

    if not hasattr(state, "mentor_history"):
        state.mentor_history = []

   
    # CHAT DISPLAY
 

    chat_display = ft.Column(
        scroll="auto",
        expand=True,
        spacing=10,
    )

    
    # RENDER CHAT
  

    def render_chat():
        chat_display.controls.clear()

        for message in state.mentor_history:

            if message.startswith("User:"):
                bubble = ft.Container(
                    content=ft.Text(
                        message.replace("User: ", ""),
                        size=13,
                        color="white",
                    ),
                    bgcolor="#2563EB",
                    padding=12,
                    border_radius=15,
                )

                chat_display.controls.append(
                    ft.Row([bubble], alignment="end")
                )

            elif message.startswith("AI:"):
                bubble = ft.Container(
                    content=ft.Text(
                        message.replace("AI: ", ""),
                        size=13,
                        color="#111827",
                    ),
                    bgcolor="#E5E7EB",
                    padding=12,
                    border_radius=15,
                )

                chat_display.controls.append(
                    ft.Row([bubble], alignment="start")
                )

        page.update()

   
    # INPUT
   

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

   
    # BACKGROUND AI CALL
   

    def get_ai_response(user_text):

        try:
            reply = generate_mentor_response(state, user_text)
        except Exception as e:
            reply = f"Error: {str(e)}"

        state.mentor_history.append(f"AI: {reply}")
        render_chat()

        send_button.disabled = False
        page.update()

    # SEND HANDLER
    

    def send_message(e):

        if not mentor_input.value:
            return

        user_text = mentor_input.value
        mentor_input.value = ""

        state.mentor_history.append(f"User: {user_text}")
        render_chat()

        # Shows temporary thinking bubble
        state.mentor_history.append("AI: Thinking...")
        render_chat()

        send_button.disabled = True
        page.update()

        # Runs AI in background thread
        thread = threading.Thread(
            target=get_ai_response,
            args=(user_text,),
        )
        thread.start()

    mentor_input.on_submit = send_message
    send_button.on_click = send_message

  
    # PANEL
  

    return ft.Container(
        width=380,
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
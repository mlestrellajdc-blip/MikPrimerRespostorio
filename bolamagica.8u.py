import flet as ft
import random

def main(page: ft.Page):
    page.title = "Magic 8-Ball"

    magic_chance = 0

    question_input = ft.TextField(label="Ask a yes/no question", width=350)

    answer_text = ft.Text(value="", size=24)

    ball_image = ft.Image(
        src="imagenes/bolamagica8.png",
        width=250,
        height=250
    )

    responses = [
        "Yes!",
        "No.",
        "Maybe...",
        "Ask again later.",
        "Definitely!",
        "Very unlikely.",
        "Without a doubt!",
        "I doubt it."
    ]

    def ask_8ball(e):
        nonlocal magic_chance

        if question_input.value == "":
            answer_text.value = "Please ask a question!"
            answer_text.color = "black"
        else:
            magic_chance += 1
            response = random.choice(responses)
            answer_text.value = response

            if "Yes" in response or "Definitely" in response or "Without" in response:
                answer_text.color = "green"
            elif "No" in response or "unlikely" in response or "doubt" in response:
                answer_text.color = "red"
            else:
                answer_text.color = "orange"

        page.update()

    ask_button = ft.TextButton(
        text="Ask the 8-Ball",
        on_click=ask_8ball
    )

    page.add(
        question_input,
        ask_button,
        ball_image,
        answer_text
    )

ft.app(target=main)
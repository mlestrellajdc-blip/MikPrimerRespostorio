import flet as ft
import random

def main(page: ft.Page):

    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.MainAxisAlignment.CENTER

    hint = ft.Text("")

    def yes(e):
        hint.value = "Showing the hint"
        
        page.update()

    def no(e):
        hint.value = ""
        page.update()

        

    question = ft.Text("")

    def answ(e):
        question.value = "Are you sure you want to show the hint?"
        
        page.update()

    def x(e):
        question.value="Are you sure you want to quit?" 




    yes_button = ft.Button(content="Yes", on_click=yes)
    no_button = ft.Button(content="No", on_click=no)
    hint_button = ft.Button(content="?", on_click=answ)
    quit_button = ft.Button(content="Quit", on_click=quit())


    page.add(hint_button, question, yes_button, no_button, hint, quit_button)

ft.app(target=main)
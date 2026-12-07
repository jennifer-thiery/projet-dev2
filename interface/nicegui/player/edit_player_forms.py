from nicegui import ui


def edit_player_form(licence_number):
    ui.button("Accueil", on_click=lambda: ui.navigate.to("/"))
    print(licence_number)

from datetime import date

from nicegui import ui

from domain.player import Player


def validate_input(value):
    if len(value.strip()) == 0:
        return "Invalide"
    return None


def new_player_form(tournament):
    ui.button("retour", on_click=lambda: ui.navigate.to("/playerform"))

    licence_input = ui.input(
        "Licence Number",
        validation={"Invalide": lambda value: len(value) == 8 and value.isdigit()},
    )
    firstname_input = ui.input("Prénom", validation=validate_input)
    lastname_input = ui.input("Nom de famille", validation=validate_input)

    with ui.input("Date") as birthdate_input:
        with ui.menu().props("no-parent-event") as menu:
            with ui.date().bind_value(birthdate_input, forward=lambda v: v or ""):
                with ui.row().classes("justify-end"):
                    ui.button("Close", on_click=menu.close).props("flat")
        with birthdate_input.add_slot("append"):
            ui.icon("edit_calendar").on("click", menu.open).classes("cursor-pointer")

    club_input = ui.input("Club", validation=validate_input)
    ranking_input = ui.input("Ranking de la féderation", validation=validate_input)
    email_input = ui.input("Email", validation=validate_input)
    phone_input = ui.input("Numéro de téléphone", validation=validate_input)
    second_bracket = ui.toggle(["oui", "non"], value="non")

    def save_and_quit():
        if not licence_input.validate():
            ui.notify("Je vous arrête tout de suite, ce n'est pas un format de licence valable")
            return
        if tournament.check_licence_exists(licence_input.value):
            ui.notify("Je vous arrête tout de suite, cette licence existe déjà pour un autre joueur")
            return
        inputs = [
            licence_input,
            firstname_input,
            lastname_input,
            club_input,
            ranking_input,
            email_input,
            phone_input,
        ]

        if not all(field.validate() for field in inputs):
            ui.notify("Je vous arrête tout de suite, les champs ne peuvent pas être vide")
            return
        second_bracket_bool = second_bracket.value == "oui"
        new_player = Player(
            licence_input.value,
            firstname_input.value,
            lastname_input.value,
            date.fromisoformat(birthdate_input.value),
            club_input.value,
            ranking_input.value,
            email_input.value,
            phone_input.value,
            second_bracket_bool,
        )
        tournament.add_player_to_tournament(new_player)

    ui.button("Sauvegarder et quitter", on_click=lambda: save_and_quit())

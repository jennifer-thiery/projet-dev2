from datetime import date

from nicegui import ui


def validate_input(value):
    if len(value.strip()) == 0:
        return "Invalide"
    return None


def edit_player_form(licence_number, tournament):
    ui.button("retour", on_click=lambda: ui.navigate.to("/playerform"))

    player = tournament.player_pointer(licence_number)
    licence_input = ui.input(
        "Licence Number",
        value=player.licence_number,
        validation={"Invalide": lambda value: len(value) == 8 and value.isdigit()},
    )
    firstname_input = ui.input("Prénom", value=player.firstname, validation=validate_input)
    lastname_input = ui.input("Nom de famille", value=player.lastname, validation=validate_input)

    with ui.input("Birthdate", value=player.birthdate, validation=validate_input) as birthdate_input:
        with ui.menu().props("no-parent-event") as menu:
            with ui.date().bind_value(birthdate_input, forward=lambda v: v or ""):
                with ui.row().classes("justify-end"):
                    ui.button("Close", on_click=menu.close).props("flat")
        with birthdate_input.add_slot("append"):
            ui.icon("edit_calendar").on("click", menu.open).classes("cursor-pointer")

    club_input = ui.input("Club", value=player.club, validation=validate_input)
    ranking_input = ui.input("Ranking de la féderation", value=player.federation_ranking, validation=validate_input)
    email_input = ui.input("Email", value=player.email, validation=validate_input)
    phone_input = ui.input("Numéro de téléphone", value=player.phone_number, validation=validate_input)

    def save_and_quit():

        if not licence_input.validate():
            ui.notify("Je vous arrête tout de suite, ce n'est pas un format de licence valable")
            return
        if tournament.check_licence_exists(licence_input.value) and licence_input.value != licence_number:
            ui.notify("Je vous arrête tout de suite, cette licence existe déjà pour un autre joueur")
            return
        inputs = [
            licence_input,
            firstname_input,
            lastname_input,
            birthdate_input,
            club_input,
            ranking_input,
            email_input,
            phone_input,
        ]

        if not all(field.validate() for field in inputs):
            ui.notify("Je vous arrête tout de suite, les champs ne peuvent pas être vide")
            return
        birthdate_input.value = (
            birthdate_input.value
            if isinstance(birthdate_input.value, date)
            else date.fromisoformat(birthdate_input.value)
        )
        tournament.edit_player(
            licence_number,
            licence_input.value,
            firstname_input.value,
            lastname_input.value,
            birthdate_input.value,
            club_input.value,
            ranking_input.value,
            email_input.value,
            phone_input.value,
        )
        ui.navigate.to("/playerform")

    ui.button("Sauvegarder et quitter", on_click=lambda: save_and_quit())

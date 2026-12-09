from datetime import date

from nicegui import ui

from domain.player import Player

INPUT_CLASSES = (
    "w-full "
    "[&_.q-field__control]:bg-[#1f242b] [&_.q-field__control]:rounded-md [&_.q-field__control]:px-4 "
    "[&_input]:text-slate-100 [&_.q-field__label]:text-slate-400"
)


def validate_input(value):
    if len(value.strip()) == 0:
        return "Invalide"
    return None


def new_player_form(tournament):
    with ui.column().classes("w-full items-center p-6"):
        with ui.card().classes(
            "w-full max-w-3xl bg-[#16191d] border border-slate-700/80 rounded-xl p-6 gap-5 shadow-none"
        ):
            with ui.row().classes("w-full items-center justify-between border-b border-slate-800 pb-4"):
                with ui.column().classes("gap-0.5"):
                    ui.label("Nouveau joueur").classes("text-xl font-semibold text-slate-100")
                    ui.label("Ajouter un participant au tournoi").classes("text-xs text-slate-400")
                ui.button("Retour", icon="arrow_back", on_click=lambda: ui.navigate.to("/players")).props(
                    "flat color=grey-4"
                ).classes("rounded-md")

            with ui.grid().classes("w-full grid-cols-1 md:grid-cols-2 gap-4"):
                licence_input = (
                    ui.input(
                        "Licence Number",
                        validation={"Invalide": lambda value: len(value) == 8 and value.isdigit()},
                    )
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                firstname_input = (
                    ui.input("Prénom", validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                lastname_input = (
                    ui.input("Nom de famille", validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                with (
                    ui.input("Date de naissance")
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES) as birthdate_input
                ):
                    with ui.menu().props("no-parent-event") as menu:
                        with (
                            ui.date().props("dark color=primary").bind_value(birthdate_input, forward=lambda v: v or "")
                        ):
                            with ui.row().classes("justify-end"):
                                ui.button("Close", on_click=menu.close).props("flat color=primary")
                    with birthdate_input.add_slot("append"):
                        ui.icon("edit_calendar").on("click", menu.open).classes(
                            "cursor-pointer text-sky-400 hover:text-sky-300"
                        )

                club_input = (
                    ui.input("Club", validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                ranking_input = (
                    ui.input("Ranking de la fédération", validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                email_input = (
                    ui.input("Email", validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                phone_input = (
                    ui.input("Numéro de téléphone", validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

            with ui.column().classes("w-full gap-2 rounded-lg bg-[#1f242b]/70 border border-slate-800 p-4"):
                ui.label("Deuxième tableau").classes("text-sm font-medium text-slate-200")
                second_bracket = (
                    ui.toggle(["oui", "non"], value="non")
                    .props("unelevated toggle-color=primary color=slate-800 text-color=slate-300")
                    .classes("w-fit")
                )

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

            with ui.row().classes("w-full justify-end gap-3 border-t border-slate-800 pt-4"):
                ui.button("Annuler", on_click=lambda: ui.navigate.to("/players")).props("flat color=grey-5").classes(
                    "rounded-md"
                )
                ui.button("Sauvegarder et quitter", icon="save", on_click=lambda: save_and_quit()).props(
                    "unelevated color=primary"
                ).classes("rounded-md")

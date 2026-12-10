from datetime import date

from nicegui import ui

from domain.enums import FederationRanking

INPUT_CLASSES = "w-full player-input"


def validate_input(value):
    if len(value.strip()) == 0:
        return "Invalide"
    return None


def edit_player_form(licence_number, tournament):
    player = tournament.player_pointer(licence_number)

    initial_birthdate = (
        player.birthdate.isoformat() if isinstance(player.birthdate, date) else str(player.birthdate or "")
    )

    def delete_player():
        tournament.delete_player_from_tournament(licence_number)
        confirm_dialog.close()
        ui.notify("Joueur supprimé", type="positive")
        ui.navigate.to("/players")

    with (
        ui.dialog() as confirm_dialog,
        ui.card().classes("bg-[#16191d] border border-slate-700/80 rounded-xl p-6 gap-4 text-slate-100 max-w-md"),
    ):
        with ui.row().classes("items-center gap-3"):
            ui.icon("warning").classes("text-red-400 text-2xl")
            ui.label("Supprimer ce joueur ?").classes("text-lg font-semibold text-slate-100")

        ui.label(
            f"Êtes-vous sûr de vouloir supprimer {player.firstname} {player.lastname} ({licence_number}) ? "
            "Cette action est irréversible."
        ).classes("text-sm text-slate-300")

        with ui.row().classes("w-full justify-end gap-3 pt-2"):
            ui.button("Annuler", on_click=confirm_dialog.close).props("flat color=grey-5").classes("rounded-md")
            ui.button("Oui, supprimer", icon="delete", on_click=delete_player).props(
                "unelevated color=negative"
            ).classes("rounded-md")

    with ui.column().classes("w-full items-center p-6"):
        with ui.card().classes(
            "w-full max-w-3xl bg-[#16191d] border border-slate-700/80 rounded-xl p-6 gap-5 shadow-none"
        ):
            with ui.row().classes("w-full items-center justify-between border-b border-slate-800 pb-4"):
                with ui.column().classes("gap-0.5"):
                    ui.label("Modifier un joueur").classes("text-xl font-semibold text-slate-100")
                    ui.label(f"Licence actuelle : {licence_number}").classes("text-xs text-slate-400")

            with ui.grid().classes("w-full grid-cols-1 md:grid-cols-2 gap-4"):
                licence_input = (
                    ui.input(
                        "Licence Number",
                        value=player.licence_number,
                        validation={"Invalide": lambda value: len(value) == 8 and value.isdigit()},
                    )
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                firstname_input = (
                    ui.input("Prénom", value=player.firstname, validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                lastname_input = (
                    ui.input("Nom de famille", value=player.lastname, validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                with (
                    ui.input("Date de naissance", value=initial_birthdate, validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES) as birthdate_input
                ):
                    with ui.menu().props("no-parent-event").classes("p-0") as menu:
                        with (
                            ui.date()
                            .props("dark color=primary")
                            .classes("w-[400px] min-w-[300px]")
                            .bind_value(birthdate_input, forward=lambda v: v or "")
                        ):
                            with ui.row().classes("justify-end"):
                                ui.button("Close", on_click=menu.close).props("flat color=primary")
                    with birthdate_input.add_slot("append"):
                        ui.icon("edit_calendar").on("click", menu.open).classes(
                            "cursor-pointer text-sky-400 hover:text-sky-300"
                        )

                club_input = (
                    ui.input("Club", value=player.club, validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                ranking_select = (
                    ui.select(list(FederationRanking), value=player.federation_ranking)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                email_input = (
                    ui.input("Email", value=player.email, validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

                phone_input = (
                    ui.input("Numéro de téléphone", value=player.phone_number, validation=validate_input)
                    .props("outlined stack-label dark")
                    .classes(INPUT_CLASSES)
                )

            def save_and_quit():
                if not licence_input.validate():
                    ui.notify("Je vous arrête tout de suite, ce n'est pas un format de licence valable")
                    return
                if tournament.player_pointer(licence_input.value) is not None and licence_input.value != licence_number:
                    ui.notify("Je vous arrête tout de suite, cette licence existe déjà pour un autre joueur")
                    return
                inputs = [
                    licence_input,
                    firstname_input,
                    lastname_input,
                    birthdate_input,
                    club_input,
                    email_input,
                    phone_input,
                ]

                if not all(field.validate() for field in inputs):
                    ui.notify("Je vous arrête tout de suite, les champs ne peuvent pas être vide")
                    return

                birthdate_str = str(birthdate_input.value or "").strip()

                try:
                    birthdate_obj = date.fromisoformat(birthdate_str)
                except ValueError:
                    ui.notify("Format de date invalide (attendu : AAAA-MM-JJ)")
                    return
                tournament.edit_player(
                    licence_number,
                    licence_input.value,
                    firstname_input.value,
                    lastname_input.value,
                    birthdate_obj,
                    club_input.value,
                    ranking_select.value,
                    email_input.value,
                    phone_input.value,
                )
                ui.navigate.to("/players")

            with ui.row().classes("w-full items-center justify-between border-t border-slate-800 pt-4"):
                ui.button("Supprimer", icon="delete", on_click=confirm_dialog.open).props(
                    "outline color=negative"
                ).classes("rounded-md")

                with ui.row().classes("gap-3"):
                    ui.button("Annuler", on_click=lambda: ui.navigate.to("/players")).props(
                        "flat color=grey-5"
                    ).classes("rounded-md")
                    ui.button("Sauvegarder et quitter", icon="save", on_click=lambda: save_and_quit()).props(
                        "unelevated color=primary"
                    ).classes("rounded-md")

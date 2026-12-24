from nicegui import ui

from data.action_db_players import update_player_in_db,remove_player_from_db
from domain.enums import FederationRanking
from domain.error import (
    ExistingLicenceError,
    InvalidBirthdateError,
    InvalidEmailError,
    InvalidLicenceFormatError,
    InvalidPhoneNumberError,
)
from domain.player import Player
from interface.nicegui.tabs.tournament_tab import tournament_tab


def validate_empty_input(value) -> str | None:
    if not value.strip():
        return "Ce champ est obligatoire."
    return None


def validate_email(value) -> str | None:
    try:
        Player.check_email(value)
    except InvalidEmailError as error:
        return str(error)
    return None


def validate_phone_number(value) -> str | None:
    try:
        Player.check_phone_number(value)
    except InvalidPhoneNumberError as error:
        return str(error)
    return None


def edit_player_form(licence_number, tournament):
    def validate_licence(value) -> str | None:
        try:
            Player.check_licence_number(value)
            tournament.check_licence_exists(value, licence_number)
        except (InvalidLicenceFormatError, ExistingLicenceError) as error:
            return str(error)
        return None

    player = tournament.player_pointer(licence_number)

    def delete_player():
        tournament.delete_player_from_tournament(licence_number)
        remove_player_from_db(licence_number)
        confirm_dialog.close()
        ui.notify("Joueur supprimé", type="positive")
        ui.navigate.to("/players")

    with (
        ui.dialog() as confirm_dialog,
        ui.card().classes(
            "max-w-md gap-4 p-6 border border-[var(--color-border)] rounded-xl bg-[var(--color-surface)] text-[var(--color-foreground)]"
        ),
    ):
        with ui.row().classes("items-center gap-3"):
            ui.icon("warning").classes("text-red-400 text-2xl")
            ui.label("Supprimer ce joueur ?").classes("text-lg text-[var(--color-foreground)] font-semibold")

        ui.label(
            f"Êtes-vous sûr de vouloir supprimer {player.firstname} {player.lastname} ({licence_number}) ?"
            "Cette action est irréversible."
        ).classes("text-sm text-[var(--color-foreground)]")

        with ui.row().classes("w-full justify-end gap-3 pt-2"):
            ui.button("Annuler", on_click=confirm_dialog.close).props("flat color=grey-5").classes("rounded-md")
            ui.button("Oui, supprimer", icon="delete", on_click=delete_player).props(
                "unelevated color=negative"
            ).classes("rounded-md")

    with ui.column().classes(
        "w-full min-h-screen items-center justify-center p-[var(--space-lg)] bg-[var(--color-background)]"
    ):
        with ui.card().classes(
            "w-full max-w-3xl gap-5 p-[var(--space-lg)] border border-[var(--color-border)] rounded-xl bg-[var(--color-surface)]"
        ):
            with ui.row().classes("w-full items-center justify-between border-b border-[var(--color-border)] pb-4"):
                with ui.column().classes("gap-0.5"):
                    ui.label("Modifier un joueur").classes("text-xl text-[var(--color-foreground)] font-semibold")
                    ui.label(f"Licence actuelle : {licence_number}").classes(
                        "text-xs text-[var(--color-muted-foreground)]"
                    )

            with ui.grid().classes("w-full grid-cols-2 gap-4"):
                licence_input = ui.input(
                    "Licence Number", value=player.licence_number, validation=validate_licence
                ).props("outlined stack-label dark")

                firstname_input = ui.input("Prénom", value=player.firstname, validation=validate_empty_input).props(
                    "outlined stack-label dark"
                )

                lastname_input = ui.input(
                    "Nom de famille", value=player.lastname, validation=validate_empty_input
                ).props("outlined stack-label dark")

                initial_birthdate = player.birthdate.strftime("%d/%m/%Y")

                with ui.input("Date de naissance", value=initial_birthdate, validation=validate_empty_input).props(
                    "outlined stack-label dark"
                ) as birthdate_input:
                    with ui.menu().props("no-parent-event").classes("p-0") as menu:
                        with (
                            ui.date()
                            .props('dark color=primary mask="DD/MM/YYYY"')
                            .classes("w-[400px] min-w-[300px]")
                            .bind_value(birthdate_input, forward=lambda v: v or "")
                        ):
                            with ui.row().classes("justify-end"):
                                ui.button("Close", on_click=menu.close).props("flat color=primary")
                    with birthdate_input.add_slot("append"):
                        ui.icon("edit_calendar").on("click", menu.open).classes(
                            "cursor-pointer text-sky-400 hover:text-sky-300"
                        )

                club_input = ui.input("Club", value=player.club, validation=validate_empty_input).props(
                    "outlined stack-label dark"
                )

                ranking_select = ui.select(
                    list(FederationRanking), value=player.federation_ranking, label="Classement"
                ).props("outlined stack-label dark")

                email_input = ui.input("Email", value=player.email, validation=validate_email).props(
                    "outlined stack-label dark"
                )

                phone_input = ui.input(
                    "Numéro de téléphone", value=player.phone_number, validation=validate_phone_number
                ).props("outlined stack-label dark")

            with ui.column().classes("w-full gap-2 rounded-lg border border-[var(--color-border)] p-[var(--space-md)]"):
                ui.label("Deuxième tableau").classes("text-sm font-medium text-slate-200")
                initial_value = "oui" if player.second_bracket else "non"
                second_bracket = ui.toggle(["oui", "non"], value=initial_value).props("unelevated").classes("w-fit")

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
                    birthdate_obj = Player.check_birthdate_format(birthdate_str)
                except InvalidBirthdateError as error:
                    ui.notify(str(error))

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
                    second_bracket.value == "oui",
                )
                update_player_in_db(
                                        licence_number,
,
                    {
                        "licence_number": licence_input.value,
                        "firstname": firstname_input.value,
                        "lastname": lastname_input.value,
                        "birthdate": birthdate_obj,
                        "club": club_input.value,
                        "federation_ranking": ranking_select.value,
                        "email": email_input.value,
                        "phone_number": phone_input.value,
                        "second_bracket": second_bracket.value == "oui",
                    },
                )
                tournament_tab.refresh()
                ui.navigate.to("/players")

            with ui.row().classes("w-full items-center justify-between border-t border-[var(--color-border)] pt-4"):
                ui.button("Supprimer", icon="delete", on_click=confirm_dialog.open).props(
                    "outline color=negative"
                ).classes("rounded-md")

                with ui.row().classes("gap-3"):
                    ui.button("Annuler", color=None, on_click=lambda: ui.navigate.to("/players")).props(
                        "no-caps unelevated"
                    ).classes("secondary-btn")
                    ui.button(
                        "Sauvegarder et quitter", icon="save", color=None, on_click=lambda: save_and_quit()
                    ).props("no-caps unelevated").classes("primary-btn")

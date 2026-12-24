from nicegui import ui

from data.action_db_players import add_player_to_db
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


def validate_birthdate(value) -> str | None:
    try:
        Player.check_birthdate_format(str(value or "").strip())
    except InvalidBirthdateError as error:
        return str(error)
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


def add_player_form(tournament):
    def validate_licence(value) -> str | None:
        try:
            Player.check_licence_number(value)
            tournament.check_licence_exists(value)
        except (InvalidLicenceFormatError, ExistingLicenceError) as error:
            return str(error)
        return None

    with ui.column().classes(
        "w-full min-h-screen items-center justify-center p-[var(--space-lg)] bg-[var(--color-background)]"
    ):
        with ui.card().classes(
            "w-full max-w-3xl gap-5 p-[var(--space-lg)] border border-[var(--color-border)] rounded-xl bg-[var(--color-surface)]"
        ):
            with ui.row().classes("w-full items-center justify-between border-b border-[var(--color-border)] pb-4"):
                with ui.column().classes("gap-0.5"):
                    ui.label("Nouveau joueur").classes("text-xl font-semibold text-[var(--color-foreground)]")
                    ui.label("Ajouter un participant au tournoi").classes(
                        "text-sm text-[var(--color-muted-foreground)]"
                    )

            with ui.grid().classes("w-full grid-cols-1 md:grid-cols-2 gap-4"):
                licence_input = ui.input("Licence Number", placeholder="12345678", validation=validate_licence).props(
                    "outlined stack-label dark"
                )

                firstname_input = ui.input("Prénom", placeholder="Prénom", validation=validate_empty_input).props(
                    "outlined stack-label dark"
                )

                lastname_input = ui.input("Nom de famille", placeholder="Nom", validation=validate_empty_input).props(
                    "outlined stack-label dark"
                )

                with ui.input("Date de naissance", placeholder="JJ/MM/AAAA", validation=validate_birthdate).props(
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

                club_input = ui.input("Club", placeholder="TTC Ottignies", validation=validate_empty_input).props(
                    "outlined stack-label dark"
                )

                ranking_select = ui.select(list(FederationRanking), label="Classement").props(
                    "outlined stack-label dark"
                )

                email_input = ui.input("Email", placeholder="email@exemple.be", validation=validate_email).props(
                    "outlined stack-label dark"
                )

                phone_input = ui.input(
                    "Numéro de téléphone", placeholder="0412 34 56 78", validation=validate_phone_number
                ).props("outlined stack-label dark")

            with ui.column().classes("w-full gap-2 rounded-lg border border-[var(--color-border)] p-[var(--space-md)]"):
                ui.label("Deuxième tableau").classes("text-sm font-medium text-slate-200")
                second_bracket = ui.toggle(["oui", "non"], value="non").props("unelevated").classes("w-fit")

            inputs = [
                (licence_input, validate_licence),
                (firstname_input, validate_empty_input),
                (lastname_input, validate_empty_input),
                (birthdate_input, validate_birthdate),
                (club_input, validate_empty_input),
                (email_input, validate_email),
                (phone_input, validate_phone_number),
            ]

            def is_form_valid() -> bool:
                inputs_valid = all(validator(field.value or "") is None for field, validator in inputs)
                return inputs_valid and ranking_select.value is not None

            def update_save_button() -> None:
                save_button.set_enabled(is_form_valid())

            def save_and_quit():
                new_player = Player(
                    licence_input.value,
                    firstname_input.value,
                    lastname_input.value,
                    Player.check_birthdate_format(str(birthdate_input.value).strip()),
                    club_input.value,
                    ranking_select.value,
                    email_input.value,
                    phone_input.value,
                    second_bracket.value == "oui",
                )
                tournament.add_player_to_tournament(new_player)
                add_player_to_db(
                    {
                        "licence_number": new_player.licence_number,
                        "firstname": new_player.firstname,
                        "lastname": new_player.lastname,
                        "birthdate": new_player.birthdate.strftime("%Y-%m-%d"),
                        "club": new_player.club,
                        "federation_ranking": new_player.federation_ranking,
                        "email": new_player.email,
                        "phone_number": new_player.phone_number,
                        "second_bracket": new_player.second_bracket,
                    }
                )
                tournament_tab.refresh()
                ui.navigate.to("/players")

            with ui.row().classes("w-full justify-end gap-3 border-t border-[var(--color-border)] pt-4"):
                ui.button("Annuler", color=None, on_click=lambda: ui.navigate.to("/players")).props(
                    "no-caps unelevated"
                ).classes("secondary-btn")
                save_button = (
                    ui.button("Sauvegarder et quitter", icon="save", color=None, on_click=save_and_quit)
                    .props("no-caps unelevated")
                    .classes("primary-btn")
                )

            for field, _ in inputs:
                field.on_value_change(update_save_button)
            ranking_select.on_value_change(update_save_button)
            update_save_button()

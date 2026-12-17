from sqlite3 import Error

from nicegui import ui

from data.action_db_tournament import load_tournament
from domain.tournament import Tournament


def brackets_tab(tournament: Tournament):
    with ui.column().classes("tab-content"):


def add_players_to_brackets(tournament: Tournament) -> None:
    try:
        tournament.add_players_to_brackets()
        saved_tournament = load_tournament()
    except (Error, ValueError) as error:
        ui.notify(f"Ajout des joueurs impossible ({error}).", severity="error")
        return

    for bracket, saved_bracket in zip(tournament.brackets, saved_tournament.brackets):
        bracket.players[:] = saved_bracket.players
        bracket.pools[:] = saved_bracket.pools
        bracket.matches[:] = saved_bracket.matches

    ui.notify("Joueurs ajoutés aux tableaux et tournoi sauvegardé.")
        with ui.row().classes("w-full flex flex-wrap items-center justify-between gap-4"):
            ui.label("Tableaux").classes("tab-title")
            ui.button(
                "Générer les tableaux et les poules",
                icon="cached",
                on_click=lambda: add_players_to_brackets(),
            ).props("unelevated no-caps color=none").classes("primary-btn")

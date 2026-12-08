from nicegui import ui

from domain.tournament import Tournament


def tournament_tab(tournament: Tournament):
    with ui.column().classes("tab-content"):
        ui.label("Tournoi")

from nicegui import ui

from domain.tournament import Tournament


def player_tab(tournament: Tournament):
    ui.label("Participants")

from nicegui import ui

from domain.tournament import Tournament


def bracket_tab(tournament: Tournament):
    ui.label("Tableaux")

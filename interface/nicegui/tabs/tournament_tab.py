from nicegui import ui

from domain.tournament import Tournament


def tournament_tab(tournament: Tournament):
    ui.label("Tournoi")

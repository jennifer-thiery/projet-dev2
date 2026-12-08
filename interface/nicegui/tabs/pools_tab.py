from nicegui import ui

from domain.bracket import Bracket


def pools_tab(bracket: Bracket):
    ui.label(bracket.type)
    ui.label("Poules")

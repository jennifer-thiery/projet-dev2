from nicegui import ui

from domain.bracket import Bracket


def bracket_page(bracket: Bracket):
    ui.label(bracket.type)

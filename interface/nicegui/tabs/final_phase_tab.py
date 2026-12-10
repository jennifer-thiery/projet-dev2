from nicegui import ui

from domain.bracket import Bracket


def final_phase_tab(bracket: Bracket):
    ui.label(bracket.type)
    ui.label("Phase finale")

from nicegui import ui

from domain.bracket import Bracket


def final_phase_tab(bracket: Bracket):
    ui.label(f"Tableau des {bracket.type} : Phase finale").classes("tab-title")

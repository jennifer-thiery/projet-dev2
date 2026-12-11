from nicegui import ui

from domain.bracket import Bracket
from interface.nicegui.pages.final_phase_tree_page import final_phase_tree


def final_phase_tab(bracket: Bracket):
    ui.label(f"Tableau des {bracket.type} : Phase finale").classes("tab-title")
    final_phase_tree(bracket)

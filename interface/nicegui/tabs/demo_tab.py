from nicegui import ui

from domain.tournament import Tournament
from demo.import_players import import_player

def demo_tab(tournament: Tournament):
    with ui.column().classes("tab-content"):
        ui.label("Fonctionnalité Démo")
        ui.button(
                    "Importer des participants",
                    icon="person_add",
                ).props("unelevated no-caps color=none").classes("primary-btn")
        ui.button(
                    "Générer des scores aléatoires",
                    icon="casino",
                ).props("unelevated no-caps color=none").classes("primary-btn")
        ui.button(
                    "Supprimer le tournoi",
                    icon="delete_forever",
                ).props("unelevated no-caps color=none").classes("primary-btn")
        ui.button(
                    "Exporter le tournoi vers csv",
                    icon="import_export",
                ).props("unelevated no-caps color=none").classes("primary-btn")
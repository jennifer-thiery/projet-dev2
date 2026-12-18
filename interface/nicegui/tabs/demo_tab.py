from sqlite3 import Error

from nicegui import ui

from demo.generate_scores import generate_scores_bracket, generate_scores_pools
from demo.import_players import import_player
from domain.tournament import Tournament
from interface.nicegui.tabs.tournament_tab import tournament_tab


def demo_tab(tournament: Tournament):
    with ui.column().classes("tab-content"):
        ui.label("Fonctionnalité Démo").classes("tab-title")
        ui.button(
            "Importer des participants",
            icon="person_add",
            on_click=lambda: import_player_to_app(tournament),
        ).props("unelevated no-caps color=none").classes("primary-btn")
        ui.button(
            "Générer des scores aléatoires pour les poules",
            icon="scoreboard",
            on_click=lambda: generate_score_for_pool(tournament),
        ).props("unelevated no-caps color=none").classes("primary-btn")
        ui.button(
            "Générer des scores aléatoires pour les arbres",
            icon="emoji_events",
            on_click=lambda: generate_score_for_bracket(tournament),
        ).props("unelevated no-caps color=none").classes("primary-btn")

    def import_player_to_app(tournament) -> None:
        try:
            playertab = import_player()
        except (OSError, TypeError, ValueError, Error) as error:
            ui.notify(f"Import impossible ({error}).", severity="error")
            return

        tournament.all_players.extend(playertab)
        ui.notify(f"{len(playertab)} participants ajoutés au tournoi.")

        return

    def refresh_bracket_pages() -> None:
        for bracket in tournament.brackets:
            bracket.create_matches_from_qualified()
        tournament_tab.refresh()

    def generate_score_for_bracket() -> None:
        generate_scores_bracket(tournament)
        ui.notify("Génération des résultats pour les arbres terminée.")
        refresh_bracket_pages(tournament)
        return

    def generate_score_for_pool() -> None:
        generate_scores_pools(tournament)
        ui.notify("Génération des résultats pour les poules terminée.")
        refresh_bracket_pages(tournament)
        return

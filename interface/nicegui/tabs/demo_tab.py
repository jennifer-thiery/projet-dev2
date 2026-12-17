from sqlite3 import Error

from nicegui import ui

from data.database import reset_database
from data.match_export import export_tournament_results
from demo.generate_scores import generate_scores_bracket, generate_scores_pools
from demo.import_players import import_player
from domain.tournament import Tournament
from interface.nicegui.tabs.brackets_tab import brackets_tab


def demo_tab(tournament: Tournament):
    with ui.column().classes("tab-content"):
        ui.label("Fonctionnalité Démo")
        ui.button(
            "Importer des participants",
            icon="person_add",
            on_click=lambda: import_player_to_app(tournament),
        ).props("unelevated no-caps color=none").classes("primary-btn")
        ui.button(
            "Générer des scores aléatoires pour les poules",
            icon="casino",
            on_click=lambda: generate_score_for_pool(tournament),
        ).props("unelevated no-caps color=none").classes("primary-btn")
        ui.button(
            "Générer des scores aléatoires pour les arbres",
            icon="casino",
            on_click=lambda: generate_score_for_bracket(tournament),
        ).props("unelevated no-caps color=none").classes("primary-btn")
        ui.button(
            "Supprimer le tournoi",
            icon="delete_forever",
            on_click=lambda: erase_tournament(tournament),
        ).props("unelevated no-caps color=none").classes("primary-btn")
        ui.button(
            "Exporter le tournoi vers csv",
            icon="import_export",
            on_click=lambda: export_gui(),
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


def refresh_bracket_pages(tournament) -> None:
    for bracket in tournament.brackets:
        bracket.create_matches_from_qualified()
    brackets_tab.refresh()


def generate_score_for_bracket(tournament) -> None:
    generate_scores_bracket(tournament)
    ui.notify("Génération des résultats pour les arbres terminée.")
    refresh_bracket_pages(tournament)
    return


def generate_score_for_pool(tournament) -> None:
    generate_scores_pools(tournament)
    ui.notify("Génération des résultats pour les poules terminée.")
    refresh_bracket_pages(tournament)
    return


def export_gui() -> None:
    export_tournament_results()
    ui.notify("Le fichier a bien été exporter")
    return


def erase_tournament(tournament) -> None:
    try:
        reset_database()
    except Error as error:
        ui.notify(f"Suppression impossible ({error}).", severity="error")
        return

    tournament.all_players.clear()
    for bracket in tournament.brackets:
        bracket.clear()
    ui.notify("Le tournoi a été supprimé.")

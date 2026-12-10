import json
from datetime import datetime
from pathlib import Path
from sqlite3 import Error

from textual.app import ComposeResult
from textual.containers import VerticalScroll
from textual.screen import Screen
from textual.widgets import Button, Footer, Header, Static

from data.action_db_players import import_players_to_db
from data.database import reset_database
from data.match_export import export_tournament_results
from domain.enums import FederationRanking
from interface.textual.widgets.confirm_modal import ConfirmModal


class TournamentScreen(Screen[bool]):
    TITLE = "Base de données"
    BINDINGS = [("escape", "app.pop_screen", "Retour")]

    def compose(self) -> ComposeResult:
        yield Header()
        yield VerticalScroll(
            Button("Démarrer le tournoi", id="start"),
            Button("Exporter les résultats du tournoi", id="export"),
            Button("Réinitialiser la base de données", id="reset"),
        )
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "start":
                self.notify("Le tournoi a démarré")
            case "export":
                try:
                    export_tournament_results()
                except (OSError, TypeError, ValueError, Error) as error:
                    self.notify(f"Export impossible ({error}).", severity="error")
                    return
                self.notify("Résultats du tournoi exportés.")
            case "reset":
                self.app.push_screen(
                    ConfirmModal("Effacer tous les joueurs et la sauvegarde du tournoi ?"), self.reset_confirmed
                )

    def reset_confirmed(self, confirmed: bool | None) -> None:
        if confirmed:
            try:
                reset_database()
            except Error as error:
                self.notify(f"Réinitialisation impossible ({error}).", severity="error")
                return
            self.app.reload_tournament()
            self.notify("Base réinitialisée.")
            self.dismiss(True)

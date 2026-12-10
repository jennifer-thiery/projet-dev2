from sqlite3 import Error

from textual.app import ComposeResult
from textual.containers import Container, VerticalScroll
from textual.widgets import Button

from interface.textual.screens.database_screen import DatabaseScreen
from interface.textual.screens.player_screens import PlayerScreen
from test.generate_result import generate_for_pools


class GeneralTab(Container):
    def compose(self) -> ComposeResult:
        with VerticalScroll():
            yield Button("Gérer les participants", id="players")
            yield Button("Générer les poules", id="pools")
            yield Button("Gérer la base de données", id="database")
            yield Button("Enregistrer des scores aléatoires", id="pool-generator")
            yield Button("Tableaux", id="brackets")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "players":
                self.app.push_screen(PlayerScreen())
            case "database":
                self.app.push_screen(DatabaseScreen())
            case "pool-generator":
                try:
                    generate_for_pools(self.app.tournament)
                except (Error, ValueError) as error:
                    self.notify(f"Génération interrompue ({error}).", severity="error")
                else:
                    self.notify("Génération des résultats terminée.")
                self.app.reload_tournament()
            case "brackets":
                self.app.push_screen(BracketsScreen())

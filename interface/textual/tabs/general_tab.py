from sqlite3 import Error

from textual.app import ComposeResult
from textual.containers import Container, VerticalScroll
from textual.widgets import Button

from interface.textual.screens.database_screen import DatabaseScreen
from interface.textual.screens.brackets_screen import BracketsScreen
from interface.textual.screens.demo_screen import DemoScreen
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
            yield Button("Demo", id="demo")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "players":
                self.app.push_screen(PlayerScreen())
            case "database":
                self.app.push_screen(DatabaseScreen())
            case "brackets":
                self.app.push_screen(BracketsScreen())
            case "demo":
                self.app.push_screen(DemoScreen())

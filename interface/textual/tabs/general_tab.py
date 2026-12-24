from textual.app import ComposeResult
from textual.containers import Container, VerticalScroll
from textual.widgets import Button

from interface.textual.screens.brackets_screen import BracketsScreen
from interface.textual.screens.demo_screen import DemoScreen
from interface.textual.screens.player_screens import PlayerScreen
from interface.textual.screens.tournament_screen import TournamentScreen


class GeneralTab(Container):
    def __init__(self, id, demo: bool = False):
        super().__init__(id=id)
        self.__demo = demo

    def compose(self) -> ComposeResult:
        with VerticalScroll():
            yield Button("Liste des participants", id="players")
            yield Button("Tableaux", id="brackets")
            yield Button("Tournoi", id="tournament")
            if self.__demo:
                yield Button("Demo", id="demo")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "players":
                self.app.push_screen(PlayerScreen())
            case "brackets":
                self.app.push_screen(BracketsScreen())
            case "tournament":
                self.app.push_screen(TournamentScreen())
            case "demo":
                self.app.push_screen(DemoScreen())

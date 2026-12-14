from sqlite3 import Error

from textual.app import ComposeResult
from textual.containers import VerticalScroll
from textual.screen import Screen
from textual.widgets import Button, Footer, Header

from demo.generate_scores import generate_scores_bracket, generate_scores_pools
from demo.import_players import import_player


class DemoScreen(Screen):
    TITLE = "Demo"
    BINDINGS = [("escape", "app.pop_screen", "Retour")]

    def compose(self) -> ComposeResult:
        yield Header()
        yield VerticalScroll(
            Button("Import des joueurs", id="import-players"),
            Button("Générer scores pour chaque pool", id="generate-scores-pools"),
            Button("Générer scores phase finale", id="generate-scores-final"),
        )
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "import-players":
                try:
                    players = import_player()
                except (OSError, TypeError, ValueError, Error) as error:
                    self.notify(f"Import impossible ({error}).", severity="error")
                    return
                self.app.reload_tournament()
                self.notify(f"Joueurs importés : {len(players)}. Générez les poules depuis l'onglet général.")
            case "generate-scores-pools":
                try:
                    generate_scores_pools(self.app.tournament)
                except (Error, ValueError) as error:
                    self.notify(f"Génération interrompue ({error}).", severity="error")
                else:
                    self.notify("Génération des résultats terminée.")
                self.app.reload_tournament()
            case "generate-scores-final":
                try:
                    generate_scores_bracket(self.app.tournament)
                except (Error, ValueError) as error:
                    self.notify(f"Génération interrompue ({error}).", severity="error")
                else:
                    self.notify("Génération des résultats terminée.")
                self.app.reload_tournament()

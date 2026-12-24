from sqlite3 import Error

from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.screen import Screen
from textual.widgets import Button, Footer, Header, Label, ListItem, ListView

from data.action_db_tournament import save_new_brackets


class BracketsScreen(Screen):
    TITLE = "Tableaux"
    BINDINGS = [("escape", "app.pop_screen", "Retour")]

    def compose(self) -> ComposeResult:
        yield Header()
        with VerticalScroll():
            yield Button("Générer les poules", id="generate-pools")
            with Horizontal(id="colonnes"):
                for bracket in self.app.tournament.brackets:
                    with Vertical(classes="colonne"):
                        yield Label(bracket.type.value, classes="titre")
                        yield ListView(id=f"liste-{bracket.type.name}")
        yield Footer()

    async def on_mount(self) -> None:
        await self.refresh_lists()

    async def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id != "generate-pools":
            return

        try:
            self.app.tournament.put_players_in_brackets()
            save_new_brackets(self.app.tournament.brackets)
        except (Error, ValueError) as error:
            self.notify(f"Génération impossible ({error}).", severity="error")
            return
        self.notify("Poules générées et tournoi sauvegardé.")

        await self.refresh_lists()

    async def refresh_lists(self) -> None:
        for bracket in self.app.tournament.brackets:
            liste = self.query_one(f"#liste-{bracket.type.name}", ListView)
            await liste.clear()
            await liste.extend(ListItem(Label(f"{player.firstname} {player.lastname}")) for player in bracket.players)

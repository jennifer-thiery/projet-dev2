from nicegui import ui

from domain.tournament import Tournament
from interface.nicegui.tabs.brackets_tab import brackets_tab
from interface.nicegui.tabs.player_tab import player_tab
from interface.nicegui.tabs.tournament_tab import tournament_tab
from interface.nicegui.tabs.demo_tab import demo_tab 

def home_page(tournament: Tournament, active_tab: str | None = None):
    tabs = {
        "/players": ("Liste des participants", player_tab),
        "/brackets": ("Tableaux", brackets_tab),
        "/tournament": ("Tournoi", tournament_tab),
        "/demo" : ("Demo", demo_tab),
    }

    with ui.column().classes("w-full gap-0"):
        with ui.row().classes("nav-tabs"):
            for path, (label, _) in tabs.items():
                css = "nav-tab active-nav-tab" if path == active_tab else "nav-tab"
                ui.link(label, path).classes(css)

        with ui.column().classes("w-full"):
            if active_tab is None:
                ui.label("Accueil").classes("tab-content")
            else:
                _, page = tabs[active_tab]
                page(tournament)

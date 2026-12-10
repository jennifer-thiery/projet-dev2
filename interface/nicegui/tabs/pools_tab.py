from nicegui import ui

from domain.bracket import Bracket
from interface.nicegui.pages.pool_details import pool_details_page


def on_pool_click(pool, bracket):
    ui.navigate.to(f"/pool/{bracket.type.name.lower()}-{pool.id}")


def pools_tab(bracket: Bracket):
    ui.label(f"Tableau des {bracket.type} : Poules").classes("tab-title")
    with ui.row():
        for pool in bracket.pools:
            with ui.card().on("click", lambda e, pool=pool, bracket=bracket: on_pool_click(pool, bracket)):
                ui.label(f"Poules {pool.id}")
                for player in pool.players:
                    ui.label(f"{player.firstname} {player.lastname} ({player.licence_number})")

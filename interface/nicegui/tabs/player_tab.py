from datetime import datetime

from nicegui import ui

from domain.enums import State
from domain.tournament import Tournament


def on_row_click(e):
    ui.navigate.to(f"/players/edit/{e.args[1]['licence']}")


def player_tab(tournament: Tournament) -> None:
    columns = [
        {"name": "licence", "label": "Licence", "field": "licence", "sortable": True, "align": "left"},
        {"name": "lastname", "label": "Nom", "field": "lastname", "sortable": True, "align": "left"},
        {"name": "firstname", "label": "Prénom", "field": "firstname", "sortable": True, "align": "left"},
        {"name": "ranking", "label": "Classement", "field": "ranking", "sortable": True, "align": "left"},
        {"name": "club", "label": "Club", "field": "club", "sortable": True, "align": "left"},
        {"name": "birthdate", "label": "Date de naissance", "field": "birthdate", "sortable": True, "align": "left"},
        {"name": "email", "label": "Email", "field": "email", "sortable": True, "align": "left"},
        {"name": "phone_number", "label": "Téléphone", "field": "phone_number", "sortable": True, "align": "left"},
        {"name": "second_bracket", "label": "deuxième bracket", "field": "second_bracket", "align": "left"},
    ]

    rows = [
        {
            "licence": player.licence_number,
            "firstname": player.firstname,
            "lastname": player.lastname,
            "birthdate": f"{player.birthdate.strftime('%d/%m/%Y')} ({player.get_age(datetime.now().year)})",
            "club": player.club,
            "ranking": player.federation_ranking,
            "email": player.email,
            "phone_number": player.phone_number,
            "second_bracket": "Oui" if player.second_bracket else "Non",
        }
        for player in tournament.all_players
    ]

    with ui.column().classes("tab-content"):
        with ui.row().classes("w-full flex flex-wrap items-center justify-between gap-4"):
            with ui.column().classes("gap-0"):
                ui.label("Liste des participants").classes("tab-title !m-0")
                ui.label("Cliquez sur un joueur pour le modifier ou supprimer.").classes(
                    "text[var(--text-sm)] text-[var(--color-muted-foreground)]"
                )
            if tournament.state == State.NOT_STARTED:
                with ui.link("", "/players/new").classes("primary-btn"):
                    ui.icon("person_add")
                    ui.label("Ajouter un joueur")

        with ui.element("div").classes("table-container w-full"):
            row = (
                ui.table(columns=columns, rows=rows, row_key="licence")
                .props("flat dark no-data-label='Aucun participant inscrit'")
                .classes("table")
            )
            if tournament.state == State.NOT_STARTED:
                row.on("rowClick", on_row_click)

from nicegui import ui

from domain.tournament import Tournament


def on_row_click(e):
    ui.navigate.to(f"/players/edit/{e.args[1]['licence']}")


def player_tab(tournament: Tournament):
    with ui.column().classes("tab-content"):
        columns = [
            {
                "name": "licence",
                "label": "Licence",
                "field": "licence",
                "sortable": True,
                "align": "left",
                "style": "min-width: 115px;",
                "headerStyle": "min-width: 115px;",
            },
            {
                "name": "firstname",
                "label": "Prénom",
                "field": "firstname",
                "sortable": True,
                "align": "left",
                "style": "min-width: 120px;",
                "headerStyle": "min-width: 120px;",
            },
            {
                "name": "lastname",
                "label": "Nom",
                "field": "lastname",
                "sortable": True,
                "align": "left",
                "style": "min-width: 140px;",
                "headerStyle": "min-width: 140px;",
            },
            {
                "name": "birthdate",
                "label": "Date de naissance",
                "field": "birthdate",
                "sortable": True,
                "align": "left",
                "style": "min-width: 155px;",
                "headerStyle": "min-width: 155px;",
            },
            {
                "name": "club",
                "label": "Club",
                "field": "club",
                "sortable": True,
                "align": "left",
                "style": "min-width: 150px;",
                "headerStyle": "min-width: 150px;",
            },
            {
                "name": "ranking",
                "label": "Classement",
                "field": "ranking",
                "sortable": True,
                "align": "center",
                "style": "min-width: 115px;",
                "headerStyle": "min-width: 115px;",
            },
            {
                "name": "email",
                "label": "Email",
                "field": "email",
                "sortable": True,
                "align": "left",
                "style": "min-width: 230px;",
                "headerStyle": "min-width: 230px;",
            },
            {
                "name": "phone_number",
                "label": "Numéro de téléphone",
                "field": "phone_number",
                "sortable": True,
                "align": "left",
                "style": "min-width: 175px;",
                "headerStyle": "min-width: 175px;",
            },
        ]

    rows = [
        {
            "licence": player.licence_number,
            "firstname": player.firstname,
            "lastname": player.lastname,
            "birthdate": player.birthdate,
            "club": player.club,
            "ranking": player.federation_ranking,
            "email": player.email,
            "phone_number": player.phone_number,
        }
        for player in tournament.all_players
    ]

    with ui.column().classes("w-full gap-4 p-4"):
        with ui.row().classes("w-full items-center justify-between"):
            ui.label("Liste des participants").classes("text-lg font-semibold text-slate-100")
            ui.button(
                "Nouveau joueur",
                icon="person_add",
                on_click=lambda: ui.navigate.to("/players/new"),
            ).props("unelevated color=primary").classes("rounded-md")

        with ui.element("div").classes("w-full overflow-x-auto rounded-lg border border-slate-700/80 bg-[#16191d]"):
            (
                ui.table(columns=columns, rows=rows, row_key="licence")
                .props("flat")
                .classes(
                    "w-full bg-[#16191d] text-slate-200 "
                    "[&_thead_tr]:bg-[#1f242b] [&_th]:text-slate-300 [&_th]:font-semibold [&_th]:px-5 [&_th]:py-3.5 [&_th]:whitespace-nowrap "
                    "[&_td]:px-5 [&_td]:py-3 [&_td]:whitespace-nowrap [&_td]:border-slate-800 "
                    "[&_tbody_tr:hover]:bg-sky-500/10 [&_tbody_tr]:cursor-pointer"
                )
                .on("rowClick", on_row_click)
            )

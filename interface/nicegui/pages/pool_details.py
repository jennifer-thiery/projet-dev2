from nicegui import ui


def pool_details_page(pool, bracket_type):
    def refresh_rows():
        return [
            {
                "id": f"{match.id}",
                "player1": f"{match.players[0].firstname} {match.players[0].lastname}",
                "score": f"{match.scores[0]} - {match.scores[1]}",
                "player2": f"{match.players[1].firstname} {match.players[1].lastname}",
            }
            for match in pool.matches
        ]

    def score_match(match):
        with ui.dialog() as dialog:
            ui.label(match.id)

            def save():
                table_match.rows = refresh_rows()
                dialog.close()

            with ui.row():
                ui.button("Annuler", on_click=dialog.close)
                ui.button("Enregistrer", on_click=save)
        dialog.open()

    def on_row_click(e):
        match_id = e.args[1]["id"]
        for match in pool.matches:
            if match.id == match_id:
                score_match(match)

    ui.label(f"Détails de la poule {pool.id}").classes("tab-title")
    ui.label("Players")
    ui.table(
        columns=[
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
        ],
        rows=[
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
            for player in pool.players
        ],
        row_key="licence",
    )
    ui.label("Matches")
    table_match = ui.table(
        columns=[
            {"name": "player1", "label": "Player 1", "field": "player1"},
            {"name": "score", "label": "Score", "field": "score"},
            {"name": "player2", "label": "Player 2 ", "field": "player2"},
        ],
        rows=refresh_rows(),
        row_key="id",
    ).on("rowClick", on_row_click)
    ui.button("Retour sur le tableau", on_click=lambda: retour_tableau(bracket_type.name.lower()))


def retour_tableau(name):
    ui.navigate.to(f"/{name}")

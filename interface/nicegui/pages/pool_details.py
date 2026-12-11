from nicegui import ui


def pool_details_page(pool, bracket_type):
    def refresh_matchs_rows():
        return [
            {
                "id": f"{match.id}",
                "player1": f"{match.players[0].firstname} {match.players[0].lastname}",
                "score": f"{match.scores[0]} - {match.scores[1]}",
                "player2": f"{match.players[1].firstname} {match.players[1].lastname}",
            }
            for match in pool.matches
        ]

    def refresh_players_row():
        rows = []

        for rank, (player, played, wins, losses, points) in enumerate(pool.ranking()):
            rows.append(
                {
                    "ranking": rank + 1,
                    "licence": player.licence_number,
                    "player": f"{player.firstname} {player.lastname}",
                    "played": played,
                    "wins": wins,
                    "losses": losses,
                    "points": points,
                }
            )

        return rows

    def score_match(match):
        with ui.dialog() as dialog:
            ui.label(match.id)

            def save():
                table_matchs.rows = refresh_matchs_rows()
                table_players.rows = refresh_players_row()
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
    with ui.element("div").classes("table-container"):
        table_players = ui.table(
            columns=[
                {"name": "ranking", "label": "#", "field": "ranking", "sortable": False, "align": "left"},
                {"name": "licence", "label": "Licence", "field": "licence", "sortable": False, "align": "left"},
                {"name": "player", "label": "Joueur", "field": "player", "sortable": False, "align": "left"},
                {"name": "played", "label": "J", "field": "played", "sortable": False, "align": "left"},
                {"name": "wins", "label": "V", "field": "wins", "sortable": False, "align": "left"},
                {"name": "losses", "label": "D", "field": "losses", "sortable": False, "align": "left"},
                {"name": "points", "label": "pts", "field": "points", "sortable": False, "align": "left"},
            ],
            rows=refresh_players_row(),
            row_key="ranking",
        ).classes("table")

    ui.label("Matches")
    with ui.element("div").classes("table-container"):
        table_matchs = (
            ui.table(
                columns=[
                    {"name": "player1", "label": "Player 1", "field": "player1"},
                    {"name": "score", "label": "Score", "field": "score"},
                    {"name": "player2", "label": "Player 2 ", "field": "player2"},
                ],
                rows=refresh_matchs_rows(),
                row_key="id",
            )
            .classes("table")
            .on("rowClick", on_row_click)
        )

    ui.button("Retour sur le tableau", on_click=lambda: retour_tableau(bracket_type.name.lower()))


def retour_tableau(name):
    ui.navigate.to(f"/{name}")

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
                "name": "rank",
                "label": "#",
                "field": "rank",
            },
            {
                "name": "licence",
                "label": "Licence",
                "field": "licence",
            },
            {
                "name": "player",
                "label": "Joueur",
                "field": "player",
            },
            {
                "name": "games",
                "label": "J",
                "field": "games",
            },
            {
                "name": "wins",
                "label": "V",
                "field": "wins",
            },
            {
                "name": "losses",
                "label": "D",
                "field": "losses",
            },
            {
                "name": "points",
                "label": "pts",
                "field": "points",
            },
        ],
        rows=[
            {
                "rank": rank + 1,
                "licence": player.licence_number,
                "player": f"{player.firstname} {player.lastname}",
                "games": str(played),
                "wins": wins,
                "losses": losses,
                "points": points,
            }
            for rank, (player, played, wins, losses, points) in enumerate(pool.ranking())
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

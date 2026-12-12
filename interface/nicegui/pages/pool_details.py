from nicegui import ui

from interface.nicegui.components.score_dialog import score_dialog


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

    def refresh_players_rows():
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

    def refresh_tables():
        table_matchs.rows = refresh_matchs_rows()
        table_players.rows = refresh_players_rows()

    def on_row_click(e):
        match_id = e.args[1]["id"]
        for match in pool.matches:
            if match.id == match_id:
                score_dialog(match, bracket_type, refresh_tables)

    with ui.column().classes("min-h-screen w-full maw-w-6xl p-[var(--space-lg)] bg-[var(--color-background)]"):
        with ui.row().classes("w-full items-center justify-between gap-4 flex-wrap"):
            ui.label(f"Détails de la poule {pool.id}").classes("tab-title")
            ui.button(
                "Retour sur le tableau",
                icon="chevron_left",
                on_click=lambda: retour_tableau(bracket_type.name.lower()),
            ).props("no-caps color=none").classes("primary-btn")

        with ui.column().classes("w-full gap-3 mb-[var(--space-lg)]"):
            with ui.row().classes("w-full items-center justify-between"):
                ui.label("Classement des joueurs").classes("text-[var(--text-lg)] font-bold")

            with ui.element("div").classes("table-container"):
                table_players = (
                    ui.table(
                        columns=[
                            {"name": "ranking", "label": "RANG", "field": "ranking", "align": "left"},
                            {"name": "player", "label": "NOM & PRÉNOM", "field": "player", "align": "left"},
                            {"name": "played", "label": "J", "field": "played", "align": "center"},
                            {"name": "wins", "label": "V", "field": "wins", "align": "center"},
                            {"name": "losses", "label": "D", "field": "losses", "align": "center"},
                            {"name": "points", "label": "PTS", "field": "points", "align": "center"},
                        ],
                        rows=refresh_players_rows(),
                        row_key="ranking",
                    )
                    .props("flat dark hide-bottom")
                    .classes("table [&_tbody_tr:nth-child(-n+2)_td]:font-bold")
                )

        with ui.column().classes("w-full gap-3"):
            with ui.row().classes("w-full items-center justify-between"):
                ui.label("Matchs de la poule").classes("text-[var(--text-lg)] font-bold")
                ui.label("Cliquez sur un match pour saisir le score.").classes(
                    "text[var(--text-sm)] text-[var(--color-muted-foreground)]"
                )

            with ui.element("div").classes("table-container"):
                table_matchs = (
                    ui.table(
                        columns=[
                            {"name": "player1", "label": "JOUEUR 1", "field": "player1", "align": "right"},
                            {"name": "score", "label": "SCORE", "field": "score", "align": "center"},
                            {"name": "player2", "label": "JOUEUR 2", "field": "player2", "align": "left"},
                        ],
                        rows=refresh_matchs_rows(),
                        row_key="id",
                    )
                    .props("flat dark")
                    .classes("table")
                    .on("rowClick", on_row_click)
                )


def retour_tableau(name):
    ui.navigate.to(f"/{name}")

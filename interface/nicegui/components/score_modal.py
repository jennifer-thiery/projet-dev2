from copy import copy
from sqlite3 import Error

from nicegui import ui

from data.action_db_tournament import save_match_result


def score_modal(match, bracket_type, on_save):
    with ui.dialog().classes("modal-container") as dialog:
        with ui.column().classes("w-full gap-6"):
            ui.label("Saisie du score").classes("text-[length:var(--text-lg)] font-bold")

            with ui.column().classes("w-full gap-2"):
                # Grid header
                with ui.element("div").classes("score-grid"):
                    ui.label("JOUEURS").classes("score-grid-th text-left")
                    for i in range(1, 6):
                        ui.label(f"Set {i}").classes("score-grid-th text-center")

                # Grid row player 1
                with ui.element("div").classes("score-grid"):
                    ui.label(f"{match.players[0].firstname} {match.players[0].lastname}")
                    p1_sets = [
                        ui.input()
                        .props('borderless dense maxlength=2 input-class="text-center"')
                        .classes("score-input")
                        for _ in range(5)
                    ]

                # Grid row player 2
                with ui.element("div").classes("score-grid"):
                    ui.label(f"{match.players[1].firstname} {match.players[1].lastname}")
                    p2_sets = [
                        ui.input()
                        .props('borderless dense maxlength=2 input-class="text-center"')
                        .classes("score-input")
                        for _ in range(5)
                    ]

            def save():
                on_save()
                dialog.close()

            with ui.row().classes("w-full gap-2 justify-between mt-2"):
                with ui.row().classes("gap-2"):
                    ui.button("Annuler", on_click=dialog.close).props("unelevated no-caps color=none").classes(
                        "secondary-btn"
                    )
                    ui.button("Enregistrer", on_click=save).props("unelevated no-caps color=none").classes(
                        "primary-btn"
                    )

    dialog.open()

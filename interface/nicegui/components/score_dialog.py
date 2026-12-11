from sqlite3 import Error

from nicegui import ui

from data.action_db_tournament import save_match_result


def score_dialog(match, bracket_type, on_save):
    if match is None:
        return
    is_played = match.is_played()
    played_sets = match.sets or []

    with ui.dialog().classes("modal-container") as dialog:
        with ui.column().classes("w-full gap-6"):
            ui.label("Score du match").classes("text-[length:var(--text-lg)] font-bold")

            with ui.column().classes("w-full gap-2"):
                # Grid header
                with ui.element("div").classes("score-grid"):
                    ui.label("JOUEURS").classes("score-grid-th text-left")
                    for i in range(1, 6):
                        ui.label(f"Set {i}").classes("score-grid-th text-center")

                # Grid row player 1
                with ui.element("div").classes("score-grid"):
                    ui.label(f"{match.players[0].firstname} {match.players[0].lastname}")
                    p1_sets = []
                    for i in range(5):
                        val = str(played_sets[i][0]) if i < len(played_sets) else ""
                        inp = (
                            ui.input(value=val)
                            .props('borderless dense maxlength=2 input-class="text-center"')
                            .classes("score-input")
                        )
                        if is_played:
                            inp.props("readonly")
                        p1_sets.append(inp)

                # Grid row player 2
                with ui.element("div").classes("score-grid"):
                    ui.label(f"{match.players[1].firstname} {match.players[1].lastname}")
                    p2_sets = []
                    for i in range(5):
                        val = str(played_sets[i][1]) if i < len(played_sets) else ""
                        inp = (
                            ui.input(value=val)
                            .props('borderless dense maxlength=2 input-class="text-center"')
                            .classes("score-input")
                        )
                        if is_played:
                            inp.props("readonly")
                        p2_sets.append(inp)

            def save():
                error.text = ""
                sets = []

                try:
                    for inp1, inp2 in zip(p1_sets, p2_sets):
                        v1 = (inp1.value or "").strip()
                        v2 = (inp2.value or "").strip()

                        if not v1 and not v2:
                            continue

                        sets.append((int(v1), int(v2)))

                except ValueError:
                    error.text = "Veuillez entrer des nombres valides pour chaque joueur sur chaque set joué."
                    return

                try:
                    match.record_result(sets)
                    save_match_result(bracket_type, match)
                except ValueError as validation_error:
                    error.text = str(validation_error)
                    return
                except (Error, OverflowError) as save_error:
                    error.text = f"Sauvegarde impossible ({save_error})."
                    return
                dialog.close()
                on_save()

            with ui.row().classes("w-full gap-2 justify-between mt-2"):
                error = ui.label().classes("text-[length:var(--text-sm)] text-[color:var(--color-error)]")
                with ui.row().classes("gap-2"):
                    ui.button("Fermer" if is_played else "Annuler", on_click=dialog.close).props(
                        "unelevated no-caps color=none"
                    ).classes("secondary-btn")
                    if not is_played:
                        ui.button("Enregistrer", on_click=save).props("unelevated no-caps color=none").classes(
                            "primary-btn"
                        )

    dialog.open()

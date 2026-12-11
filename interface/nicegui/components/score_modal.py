from nicegui import ui


def score_modal(match, bracket_type, on_save):
    with ui.dialog().classes("modal-container") as dialog:
        with ui.column().classes("w-full gap-6"):
            ui.label("Saisie du score").classes("text-[length:var(--text-lg)] font-bold")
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

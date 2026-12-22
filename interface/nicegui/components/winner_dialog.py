from nicegui import ui


def winner_dialog(bracket):
    if not bracket.matches or not bracket.matches[-1].is_played():
        return

    final = bracket.matches[-1]
    winner = final.winner
    second = final.players[1] if winner == final.players[0] else final.players[0]

    with ui.context.client.content:
        with (
            ui.dialog() as dialog,
            ui.card().classes(
                "w-96 items-center gap-4 p-6 rounded-xl border border-[var(--color-border)] "
                "bg-[var(--color-surface)] text-[var(--color-foreground)] shadow-none"
            ),
        ):
            ui.label(f"Tableau {bracket.type}").classes("text-sm text-[var(--color-muted-foreground)]")

            ui.icon("emoji_events").classes("text-7xl text-yellow-400")
            ui.label("Grand gagnant").classes("text-sm uppercase text-yellow-400")
            ui.label(f"{winner.firstname} {winner.lastname}").classes("text-2xl font-bold")

            ui.separator()

            ui.label("🥈 2ème place").classes("text-sm text-[var(--color-muted-foreground)]")
            ui.label(f"{second.firstname} {second.lastname}").classes("text-lg font-semibold")

            ui.button("Fermer", on_click=dialog.close).props("unelevated no-caps color=none").classes("secondary-btn")

    dialog.open()

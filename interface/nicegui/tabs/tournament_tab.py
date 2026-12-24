from sqlite3 import Error

from nicegui import ui

from data.action_db_tournament import load_tournament
from data.database import reset_database
from data.match_export import export_tournament_results
from domain.enums import MatchType, State
from domain.tournament import Tournament


@ui.refreshable
def tournament_tab(tournament: Tournament, on_bracket_generation=lambda: None):
    @ui.refreshable
    def display_brackets_cards():
        # if brackets not generated yet
        if all(len(b.players) < 6 for b in tournament.brackets):
            with ui.column().classes("w-full h-full items-center justify-center gap-1"):
                ui.label("Pas assez de joueurs dans le tournoi.").classes("text-lg font-semibold")
                ui.label("Ajoutez des joueurs pour voir les tableaux.").classes(
                    "text-sm text-[var(--color-muted-foreground)]"
                )
            return

        with ui.grid(columns=2).classes("w-full gap-8 justify-center"):
            for bracket in tournament.brackets:
                if len(bracket.players) < 6:
                    continue
                with ui.card().classes(
                    "w-full border border-[var(--color-border)] rounded-md bg-transparent no-shadow p-6"
                ):
                    is_finished = (
                        bracket.current_state == MatchType.FINAL
                        and bool(bracket.matches)
                        and bracket.matches[-1].is_played()
                    )

                    # Bracket and state badge
                    with ui.row().classes("w-full items-center justify-between"):
                        ui.label(bracket.type).classes("text-lg font-bold")

                        if tournament.state != State.NOT_STARTED:
                            state = State.FINISHED if is_finished else State.IN_PROGRESS
                            state_css = (
                                "border border-green-800 bg-green-800/20"
                                if is_finished
                                else "border border-[var(--color-primary)] bg-[var(--color-primary)]/20"
                            )
                            ui.badge(state.value, color=None).classes(
                                f"px-3 py-1 rounded-full text-[var(--color-foreground)] {state_css}"
                            )

                    # Nbr players and matchs' progression
                    with ui.row().classes("w-full items-end justify-between gap-16"):
                        with ui.column().classes("gap-0"):
                            ui.label(len(bracket.players)).classes("text-2xl font-bold")
                            ui.label("Joueurs").classes("text-sm text-[var(--color-muted-foreground)]")

                        with ui.column().classes("flex-1 gap-1"):
                            all_matches = list(bracket.matches)
                            for pool in bracket.pools:
                                for match in pool.matches:
                                    all_matches.append(match)

                            total_matches = sum(len(p.matches) for p in bracket.pools) + len(bracket.pools) * 2 - 1
                            played_matches = sum(1 for m in all_matches if m.is_played())
                            progress = played_matches / total_matches if total_matches > 0 else 0

                            with ui.row().classes("w-full items-end justify-between"):
                                ui.label(f"{played_matches} / {total_matches} matchs").classes("text-sm font-medium")
                                ui.label(f"{int(progress * 100)}%").classes(
                                    "text-sm text-[var(--color-muted-foreground)]"
                                )
                            ui.linear_progress(value=progress, show_value=False, color=None).props("rounded").classes(
                                "w-full h-2 mb-2 text-[var(--color-primary)] !bg-[var(--color-border)]"
                            )

                    ui.separator().classes("bg-[var(--color-border)]")

                    with ui.row().classes("w-full items-center justify-between"):
                        with ui.column().classes("gap-0"):
                            if is_finished:
                                winner = bracket.matches[-1].winner
                                ui.label("Phase finale terminée").classes("text-sm text-[var(--color-foreground)]")
                                if winner:
                                    with ui.row().classes("items-center gap-4"):
                                        ui.icon("emoji_events")
                                        ui.label(f"{winner.firstname} {winner.lastname}").classes(
                                            "text-md font-semibold"
                                        )
                            else:
                                ui.label(f"Phase actuelle : {bracket.current_state.value}").classes(
                                    "text-sm text-[var(--color-muted-foreground)]"
                                )

    @ui.refreshable
    def display_action_btns():
        def dialog():
            if not tournament.all_players:
                ui.notify("Pas de tournoi")
                return
            confirm_dialog.open()

        with (
            ui.dialog() as confirm_dialog,
            ui.card().classes(
                "max-w-md gap-4 p-6 border border-[var(--color-border)] rounded-xl bg-[var(--color-surface)] text-[var(--color-foreground)]"
            ),
        ):
            with ui.row().classes("items-center gap-3"):
                ui.icon("warning").classes("text-red-400 text-2xl")
                ui.label("Supprimer le tournoi?").classes("text-lg text-[var(--color-foreground)] font-semibold")

            ui.label(
                "Êtes-vous sûr de vouloir supprimer le tournoi (cela supprimera aussi les joueurs enregistrés) ? Cette action est irréversible."
            ).classes("text-sm text-[var(--color-foreground)]")

            with ui.row().classes("w-full justify-end gap-3 pt-2"):
                ui.button("Annuler", on_click=confirm_dialog.close).props("flat color=grey-5").classes("rounded-md")
                ui.button("Oui, supprimer", icon="delete", on_click=erase_tournament).props(
                    "unelevated color=negative"
                ).classes("rounded-md")

        with (
            ui.button(on_click=dialog)
            .props("unelevated no-caps color=none")
            .classes("border border-red-800/70 rounded-md")
        ):
            ui.icon("delete", color="red-800")
            ui.tooltip("Réinitialiser le tournoi").classes("bg-[var(--color-background)]")

        if tournament.state == State.FINISHED:
            with (
                ui.button(on_click=lambda: export_gui())
                .props("unelevated no-caps color=none")
                .classes("border border-[var(--color-primary)] rounded-md")
            ):
                ui.icon("r_ios_share", color="var(--color-primary)")
                ui.tooltip("Exporter le tournoi").classes("bg-[var(--color-background)]")

        if tournament.state == State.NOT_STARTED:
            ui.button(
                "Démarrer le tournoi",
                icon="play_arrow",
                on_click=start_tournament,
            ).props("unelevated no-caps color=none").classes("primary-btn")

    def check_tournament_finished():
        if tournament.state != State.IN_PROGRESS:
            return

        brackets = [b for b in tournament.brackets if len(b.players) >= 6]
        if all(b.matches and b.matches[-1].type == MatchType.FINAL and b.matches[-1].is_played() for b in brackets):
            tournament.finish_tournament()

    def start_tournament():
        if not len(tournament.all_players):
            ui.notify("Je vous arrête tout de suite, il n'y pas de joueurs")
            return
        tournament.start_tournament()
        display_brackets_cards.refresh()
        display_action_btns.refresh()
        on_bracket_generation()

    def erase_tournament() -> None:
        try:
            reset_database()
        except Error as error:
            ui.notify(f"Suppression impossible ({error}).", severity="error")
            return

        tournament.all_players.clear()
        tournament.reset_state()
        for bracket in tournament.brackets:
            bracket.clear()
        ui.notify("Le tournoi a été supprimé")
        display_brackets_cards.refresh()
        display_action_btns.refresh()
        on_bracket_generation()

    def export_gui() -> None:
        export_tournament_results()
        ui.notify("Le fichier a bien été exporter")
        return

    def add_players_to_brackets() -> None:
        try:
            tournament.add_players_to_brackets()
            save_new_brackets(tournament.brackets)
            saved_tournament = load_tournament()
        except (Error, ValueError) as error:
            ui.notify(f"Ajout des joueurs impossible ({error}).", severity="error")
            return

        for bracket, saved_bracket in zip(tournament.brackets, saved_tournament.brackets):
            bracket.players[:] = saved_bracket.players
            bracket.pools[:] = saved_bracket.pools
            bracket.matches[:] = saved_bracket.matches
        on_bracket_generation()

    if tournament.state == State.NOT_STARTED:
        add_players_to_brackets()
    check_tournament_finished()

    with ui.column().classes("tab-content"):
        with ui.row().classes("w-full flex flex-wrap items-center justify-between gap-4"):
            ui.label("Tournoi").classes("tab-title")
            with ui.row().classes("items-center gap-4"):
                display_action_btns()

            display_brackets_cards()

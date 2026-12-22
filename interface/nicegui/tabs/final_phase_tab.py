from itertools import zip_longest

from nicegui import ui

from domain.bracket import Bracket
from domain.enums import MatchType
from domain.match import Match
from domain.player import Player
from interface.nicegui.components.score_dialog import score_dialog
from interface.nicegui.components.winner_dialog import winner_dialog


def final_phase_tab(bracket: Bracket) -> None:
    ui.label(f"Tableau des {bracket.type} : Phase finale").classes("tab-title")

    with ui.element("div").classes("w-full overflow-x-auto"):
        tree = ui.row().classes("w-max min-w-full justify-between gap-2")

    first_round = (bracket.matches[0].type if bracket.matches else bracket.first_final_round()) or MatchType.FINAL

    def match_card(
        player_1: Player | None,
        player_2: Player | None,
        match: Match | None = None,
    ) -> None:
        scores_1, scores_2 = (None, None)
        winner = None
        card = ui.column().classes("gap-2")

        if match is not None:

            def on_score_save():
                refresh()
                if match.type == MatchType.FINAL and match.is_played():
                    with tree:
                        winner_dialog(bracket)

            card.classes("cursor-pointer").on("click", lambda: score_dialog(match, bracket.type, on_score_save))
            scores_1, scores_2 = match.scores
            winner = match.winner

        def player_row(player: Player, score: int) -> None:
            is_winner = winner is not None and player == winner
            font_weight = "font-bold" if is_winner else "font-normal"
            with ui.row().classes(f"w-full items-center justify-between {font_weight}"):
                ui.label(f"{player.firstname} {player.lastname}" if player is not None else "À déterminer").classes(
                    "flex-1 min-w-0 truncate"
                )
                ui.label(str(score if score is not None else 0))

        with card.classes("w-full p-4 border border-[var(--color-primary)] rounded-sm text-sm"):
            player_row(player_1, scores_1)
            player_row(player_2, scores_2)

    def refresh() -> None:
        bracket.create_matches_from_qualified()
        tree.clear()
        with tree:
            compteur = first_round.index
            reverse_counting = False
            while not reverse_counting or compteur >= first_round.index:
                match_type = MatchType.get_type_from_index(compteur)
                space = ((2 ** (compteur - first_round.index)) - 1) * 2
                if compteur == MatchType.FINAL.index and MatchType.FINAL.index != first_round.index:
                    space = (2 ** (compteur - 1 - first_round.index) - 1) * 2
                with ui.column().classes("w-40 shrink-0 items-center"):
                    ui.label(match_type.value)
                    spacer(space // 2)
                    matches = bracket.get_all_matches_from_type(match_type)
                    if matches:
                        half = len(matches) // 2
                        if half == 0:
                            half = 1
                        elif reverse_counting:
                            matches = matches[half:]
                        else:
                            matches = matches[:half]
                        for idx, match in enumerate(matches):
                            first, second = match.players
                            match_card(first, second, match)
                            if idx != half - 1:
                                spacer(space)
                    else:
                        players = bracket.get_preview_qualified(match_type)
                        pseudo_matches = list(zip_longest(players[::2], players[1::2]))
                        half = len(pseudo_matches) // 2
                        if half == 0:
                            half = 1
                        if reverse_counting:
                            pseudo_matches.reverse()
                        for idx, (first, second) in enumerate(pseudo_matches[:half]):
                            match_card(first, second)
                            if idx != half - 1:
                                spacer(space)
                if reverse_counting:
                    compteur -= 1
                else:
                    if compteur == MatchType.FINAL.index:
                        reverse_counting = True
                        compteur -= 1
                    else:
                        compteur += 1

    refresh()
    winner_dialog(bracket)


def spacer(size: int = 1) -> None:
    for _ in range(size):
        ui.separator().classes("h-6 bg-transparent")

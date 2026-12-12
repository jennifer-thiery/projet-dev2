from itertools import zip_longest

from nicegui import ui

from domain.enums import MatchType
from domain.match import Match
from domain.player import Player
from interface.nicegui.components.score_dialog import score_dialog


def final_phase_tree(bracket):
    with ui.element("div").classes("w-full overflow-x-auto"):
        tree = ui.row().classes("w-max min-w-full justify-between gap-2")

    first_round = (bracket.matches[0].type if bracket.matches else bracket.first_final_round()) or MatchType.FINAL

    def match_card(
        player_1: Player | None,
        player_2: Player | None,
        match: Match | None = None,
    ):
        scores_1, scores_2 = (None, None)
        winner = None
        card = ui.column().classes("gap-2")

        if match is not None:
            card.classes("cursor-pointer").on("click", lambda: score_dialog(match, bracket.type, refresh))
            scores_1, scores_2 = match.scores
            winner = match.winner

        def player_row(player, score):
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

    def refresh():
        bracket.create_matches_from_qualified()
        tree.clear()
        with tree:
            for i in range(first_round.index, MatchType.FINAL.index + 1):
                match_type = MatchType.get_type_from_index(i)
                space = (2 ** (i - first_round.index) - 1) * 2
                if i == MatchType.FINAL.index:
                    space = (2 ** (i - 1 - first_round.index) - 1) * 2

                with ui.column().classes("w-40 shrink-0 items-center"):
                    ui.label(match_type.value)
                    spacer(space // 2)
                    matches = bracket.get_all_matches_from_type(match_type)
                    if matches:
                        half = len(matches) // 2
                        if half == 0:
                            half = 1
                        for idx, match in enumerate(matches[:half]):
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
                        for idx, (first, second) in enumerate(pseudo_matches[:half]):
                            match_card(first, second)
                            if idx != half - 1:
                                spacer(space)

            for i in range(MatchType.FINAL.index - 1, first_round.index - 1, -1):
                match_type = MatchType.get_type_from_index(i)
                space = (2 ** (i - first_round.index) - 1) * 2

                with ui.column().classes("w-40 shrink-0 items-center"):
                    ui.label(match_type.value)
                    spacer(space // 2)
                    matches = bracket.get_all_matches_from_type(match_type)

                    if matches:
                        half = len(matches) // 2
                        for idx, match in enumerate(matches[half:]):
                            first, second = match.players
                            match_card(first, second, match)
                            if idx != half - 1:
                                spacer(space)
                    else:
                        players = bracket.get_preview_qualified(match_type)
                        pseudo_matches = list(zip_longest(players[::2], players[1::2]))
                        half = len(pseudo_matches) // 2
                        for idx, (first, second) in enumerate(pseudo_matches[half:]):
                            match_card(first, second)
                            if idx != half - 1:
                                spacer(space)

    refresh()


def spacer(size=1):
    for _ in range(size):
        ui.separator().classes("h-6 bg-transparent")

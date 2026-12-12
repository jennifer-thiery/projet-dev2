from itertools import zip_longest

from nicegui import ui

from domain.enums import MatchType
from domain.match import Match
from domain.player import Player
from interface.nicegui.components.score_dialog import score_dialog


def final_phase_tree(bracket):
    with ui.scroll_area().classes("tree-container"):
        tree = ui.row().classes("min-w-max")
    first_round = (bracket.matches[0].type if bracket.matches else bracket.first_final_round()) or MatchType.FINAL

    def match_card(
        player_1: Player | None,
        player_2: Player | None,
        match: Match | None = None,
    ):
        scores_1, scores_2 = (None, None)
        card = ui.column()
        if match is not None:
            card.classes("clickable").on("click", lambda: score_dialog(match, bracket.type, refresh))
            scores_1, scores_2 = match.scores

        with card.classes("match-card"):
            with ui.row():
                ui.label(f"{player_1.firstname} {player_1.lastname}" if player_1 is not None else "À déterminer")
                ui.label(f"{scores_1 if scores_1 is not None else 0}")
            with ui.row():
                ui.label(f"{player_2.firstname} {player_2.lastname}" if player_2 is not None else "À déterminer")
                ui.label(f"{scores_2 if scores_2 is not None else 0}")

    def refresh():
        bracket.create_matches_from_qualified()
        tree.clear()
        with tree:
            for i in range(first_round.index, MatchType.FINAL.index + 1):
                match_type = MatchType.get_type_from_index(i)
                space = (2 ** (i - first_round.index) - 1) * 2
                if i == MatchType.FINAL.index:
                    space = (2 ** (i - 1 - first_round.index) - 1) * 2
                with ui.column():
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
                with ui.column():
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
    for i in range(size):
        ui.label("tasty crousty").classes("spacer")

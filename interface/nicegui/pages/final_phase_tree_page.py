from itertools import zip_longest

from nicegui import ui

from domain.enums import MatchType
from domain.match import Match
from domain.player import Player
from interface.nicegui.components.score_dialog import score_dialog


def final_phase_tree(bracket):
    tree = ui.row()
    first_round = (bracket.matches[0].type if bracket.matches else bracket.first_final_round()) or MatchType.FINAL

    def match_card(
        player_1: Player | None,
        scores_1: int | None,
        player_2: Player | None,
        scores_2: int | None,
        match: Match | None = None,
    ):
        card = ui.column()
        with card.classes("match-card"):
            with ui.row():
                ui.label(f"{player_1.firstname} {player_1.lastname}" if player_1 is not None else "À déterminer")
                ui.label(f"{scores_1 if scores_1 is not None else 0}")
            with ui.row():
                ui.label(f"{player_2.firstname} {player_2.lastname}" if player_2 is not None else "À déterminer")
                ui.label(f"{scores_2 if scores_2 is not None else 0}")
        if player_1 is not None and player_2 is not None:
            card.classes("clickable").on("click", lambda: score_dialog(match, bracket.type, refresh))

    def refresh():
        bracket.create_matches_from_qualified()
        tree.clear()
        with tree:
            for i in range(first_round.index, MatchType.FINAL.index + 1):
                match_type = MatchType.get_type_from_index(i)
                space = (2 ** (i - first_round.index) - 1) * 2
                with ui.grid():
                    ui.label(match_type.value)
                    spacer(space // 2)
                    matches = bracket.get_all_matches_from_type(match_type)
                    if matches:
                        gap_match = (2 ** (MatchType.FINAL.index - i) - len(matches)) * 2
                        for idx, match in enumerate(matches):
                            if i == first_round.index and idx == len(matches) / 2:
                                spacer(gap_match)
                            first, second = match.players
                            first_score, second_score = match.scores
                            match_card(first, first_score, second, second_score, match)
                            spacer(space)
                    else:
                        players = bracket.get_preview_qualified(match_type)
                        pseudo_matches = list(zip_longest(players[::2], players[1::2]))
                        gap_match = (2 ** (MatchType.FINAL.index - i) - len(pseudo_matches)) * 2
                        for idx, (first, second) in enumerate(pseudo_matches):
                            if i == first_round.index and idx == len(pseudo_matches) / 2:
                                spacer(gap_match)
                            match_card(first, None, second, None)
                            spacer(space)

    refresh()


def spacer(size=1):
    for i in range(size):
        ui.label("tasty crousty").classes("spacer")

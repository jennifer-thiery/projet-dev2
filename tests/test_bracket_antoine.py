import datetime
import unittest

from domain.bracket import Bracket
from domain.enums import BracketType, FederationRanking, MatchType
from domain.match import Match
from domain.player import Player

bracket = None
players = [
    Player(12345678, "Chales", "l'éclair", datetime.datetime(2020, 5, 17), "TTC LLN", "NC", "Monemail", "67", True),
    Player(87654321, "Natan", "oiseaux", datetime.datetime(2020, 5, 17), "TTC LLN", "NC", "Monemail", "67", True),
    Player(14253678, "lui", "de lippel", datetime.datetime(2020, 5, 17), "TTC LLN", "NC", "Monemail", "67", True),
    Player(41258693, "Natan", "oiseaux", datetime.datetime(2020, 5, 17), "TTC LLN", "NC", "Monemail", "67", True),
]


def generate_bracket():
    global bracket
    bracket = Bracket(BracketType.JUNIOR)
    for player in players:
        bracket.add_player(player)


class TestBracketAntoine(unittest.TestCase):
    def test_bracket_is_player_in(self):
        global bracket
        generate_bracket()
        self.assertEqual(bracket.is_player_in(78945123), -1)
        self.assertEqual(bracket.is_player_in(players[2].licence_number), 2)

    def test_bracket_remove(self):
        global bracket
        generate_bracket()
        new_len = len(bracket.players) - 1
        bracket.remove_player(players[2].licence_number)  # test to see if it can remove a player
        self.assertEqual(len(bracket.players), new_len)
        self.assertEqual(bracket.is_player_in(players[2].licence_number), -1)
        bracket.remove_player(
            players[2].licence_number
        )  # test to see if the code does remove any player if it isn't in
        self.assertEqual(len(bracket.players), new_len)

    def test_bracket_add_player(self):
        global bracket
        bracket = Bracket(BracketType.JUNIOR)
        bracket.add_player(players[1])
        self.assertEqual(len(bracket.players), 1)


if __name__ == "__main__":
    # ATTENTION : Pour exécuter ce test dans un notebook, il faut utiliser un appel à unittest.main() modifié.
    # Dans PyCharm, vous pouvez utiliser la version normale sans paramètre, cfr ci-dessous.
    # unittest.main()
    unittest.main(argv=["first-arg-is-ignored"], exit=False)

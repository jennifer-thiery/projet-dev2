import datetime
import unittest

from domain.bracket import Bracket
from domain.enums import BracketType, FederationRanking
from domain.match import Match
from domain.player import Player

players = [
    Player(
        "12345678",
        "Chales",
        "l'eclair",
        datetime.datetime(2000, 5, 17),
        "Club test",
        "NC",
        "chales@example.com",
        "0471234567",
        True,
    ),
    Player(
        "87564521",
        "Tung",
        "Sahur",
        datetime.datetime(2024, 5, 17),
        "Club test",
        "E6",
        "tung@sahur.ia",
        "0471234567",
        True,
    ),
    Player(
        "98562345",
        "Moa",
        "Moa",
        datetime.datetime(2000, 5, 17),
        "Club test",
        "E5",
        "apotikair@empreure.com",
        "0471234567",
        True,
    ),
    Player(
        "45879856",
        "atsu",
        "miku",
        datetime.datetime(2000, 5, 17),
        "Club test",
        "E4",
        "uiuiu@japan.com",
        "0471234567",
        True,
    ),
    Player(
        "87592642",
        "If",
        "Man",
        datetime.datetime(2000, 5, 17),
        "Club test",
        "E3",
        "charles@leclerc.com",
        "0471234567",
        True,
    ),
    Player(
        "78651524",
        "Jason",
        "Duval",
        datetime.datetime(2000, 5, 17),
        "Club test",
        "E2",
        "hmmmm@okay.com",
        "0471234567",
        True,
    ),
]


def generate_bracket():
    bracket = Bracket(BracketType.JUNIOR)
    for player in players:
        bracket.add_player(player)
    return bracket


class TestBracket(unittest.TestCase):
    def test_is_player_in(self):
        bracket = generate_bracket()
        self.assertEqual(bracket.is_player_in(78945123), -1)
        self.assertEqual(bracket.is_player_in(players[2].licence_number), 2)

    def test_remove_player(self):
        bracket = generate_bracket()

        new_len = len(players) - 1
        bracket.remove_player(players[2].licence_number)  # test to see if it can remove a player
        self.assertEqual(len(bracket.players), new_len)
        self.assertEqual(bracket.is_player_in(players[2].licence_number), -1)
        bracket.remove_player(
            players[2].licence_number
        )  # test to see if the code does remove any player if it isn't in
        self.assertEqual(len(bracket.players), new_len)

    def test_add_player(self):
        bracket = Bracket(BracketType.JUNIOR)
        bracket.add_player(players[1])
        self.assertEqual(len(bracket.players), 1)
        self.assertEqual(bracket.is_player_in(players[1].licence_number), 0)

    def test_create_pools(self):
        bracket = generate_bracket()

        bracket.create_pools()
        self.assertEqual(len(bracket.pools), 2)
        self.assertEqual(len(bracket.pools[0].players), 3)
        self.assertEqual(bracket.pools[0].players[0].federation_ranking, FederationRanking.E2.value)
        self.assertEqual(bracket.pools[1].players[0].federation_ranking, FederationRanking.E3.value)


if __name__ == "__main__":
    # ATTENTION : Pour exécuter ce test dans un notebook, il faut utiliser un appel à unittest.main() modifié.
    # Dans PyCharm, vous pouvez utiliser la version normale sans paramètre, cfr ci-dessous.
    # unittest.main()
    unittest.main(argv=["first-arg-is-ignored"], exit=False)

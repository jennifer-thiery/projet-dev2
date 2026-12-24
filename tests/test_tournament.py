import datetime
import unittest

from domain.enums import BracketType, FederationRanking, MatchType
from domain.match import Match
from domain.player import Player
from domain.tournament import Tournament

players = [
    Player(
        "12345678",
        "Chales",
        "l'eclair",
        datetime.datetime(2024, 5, 17),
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
        datetime.datetime(2024, 5, 17),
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
        datetime.datetime(2024, 5, 17),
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
        datetime.datetime(2024, 5, 17),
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
        datetime.datetime(2024, 5, 17),
        "Club test",
        "E2",
        "hmmmm@okay.com",
        "0471234567",
        True,
    ),
    Player(
        "95485984",
        "bibi",
        "Man",
        datetime.datetime(2024, 5, 17),
        "Club test",
        "E3",
        "bibi@neta.com",
        "0471234567",
        False,
    ),
    Player(
        "62516251",
        "vroman",
        "inthemiddle",
        datetime.datetime(2024, 5, 17),
        "Club test",
        "E2",
        "oui@okay.com",
        "0471234567",
        False,
    ),
    Player(
        "75425368",
        "alle",
        "lesdiable",
        datetime.datetime(2024, 5, 17),
        "Club test",
        "E3",
        "la@pasla.com",
        "0471234567",
        False,
    ),
    Player(
        "86596824",
        "christ",
        "cosmic",
        datetime.datetime(2024, 5, 17),
        "Club test",
        "E2",
        "sylvain@duriff.com",
        "0471234567",
        False,
    ),
]


class TestTournament(unittest.TestCase):
    def test_add_player_to_brackets(self):
        tournament = Tournament(players)
        tournament.add_players_to_brackets()
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].players), 10)
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].pools), 3)
        self.assertEqual(len(tournament.brackets[BracketType.BEGINNER.index].players), 6)
        self.assertEqual(len(tournament.brackets[BracketType.BEGINNER.index].pools), 2)
        tournament = Tournament(players[:6])
        tournament.add_players_to_brackets()
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].players), 6)
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].pools), 2)
        self.assertEqual(len(tournament.brackets[BracketType.BEGINNER.index].players), 6)
        tournament = Tournament()
        tournament.add_players_to_brackets()
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].players), 0)
        tournament = Tournament(players[:5])
        tournament.add_players_to_brackets()
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].players), 5)


if __name__ == "__main__":
    # ATTENTION : Pour exécuter ce test dans un notebook, il faut utiliser un appel à unittest.main() modifié.
    # Dans PyCharm, vous pouvez utiliser la version normale sans paramètre, cfr ci-dessous.
    # unittest.main()
    unittest.main(argv=["first-arg-is-ignored"], exit=False)

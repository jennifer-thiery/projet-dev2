import copy
import datetime
import unittest

from domain.enums import BracketType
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
    def test_player_pointer(self):
        tournament = Tournament(copy.deepcopy(players))
        self.assertIsNotNone(tournament.player_pointer("12345678"))
        self.assertIsNone(tournament.player_pointer("84295691"))

    def test_delete_player(self):
        tournament = Tournament(copy.deepcopy(players))

        tournament.delete_player_from_tournament("12345678")
        self.assertIsNone(tournament.player_pointer("12345678"))

    def test_edit_player(self):
        tournament = Tournament(copy.deepcopy(players))

        self.assertEqual(tournament.player_pointer("12345678").lastname, "l'eclair")

        tournament.edit_player(
            "12345678",
            "84295692",
            "Charles",
            "L'éclaire au chocolat",
            datetime.date(2007, 10, 26),
            "Club Rajeux",
            "NC",
            "les.éclaires.c.est.trop.bon@choco.be",
            "0471234567",
            False,
        )
        self.assertIsNone(tournament.player_pointer("12345678"))

        player = tournament.player_pointer("84295692")
        self.assertEqual(player.licence_number, "84295692")
        self.assertEqual(player.firstname, "Charles")
        self.assertEqual(player.lastname, "L'éclaire au chocolat")
        self.assertEqual(player.birthdate, datetime.date(2007, 10, 26))
        self.assertEqual(player.club, "Club Rajeux")
        self.assertEqual(player.federation_ranking, "NC")
        self.assertEqual(player.email, "les.éclaires.c.est.trop.bon@choco.be")
        self.assertEqual(player.phone_number, "0471234567")
        self.assertEqual(player.second_bracket, False)

        tournament.edit_player(
            "12345678",
            "84295691",
            "Charles",
            "L'éclaire au chocolat",
            datetime.date(2007, 10, 26),
            "Club Rajeux",
            "NC",
            "les.éclaires.c.est.trop.bon@choco.be",
            "0471234567",
            False,
        )
        self.assertIsNone(tournament.player_pointer("84295691"))

    def test_add_player_to_brackets(self):
        tournament = Tournament(players)
        tournament.put_players_in_brackets()
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].players), 10)
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].pools), 3)
        self.assertEqual(len(tournament.brackets[BracketType.BEGINNER.index].players), 6)
        self.assertEqual(len(tournament.brackets[BracketType.BEGINNER.index].pools), 2)
        tournament = Tournament(players[:6])
        tournament.put_players_in_brackets()
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].players), 6)
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].pools), 2)
        self.assertEqual(len(tournament.brackets[BracketType.BEGINNER.index].players), 6)
        tournament = Tournament()
        tournament.put_players_in_brackets()
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].players), 0)
        tournament = Tournament(players[:5])
        tournament.put_players_in_brackets()
        self.assertEqual(len(tournament.brackets[BracketType.JUNIOR.index].players), 5)


if __name__ == "__main__":
    # ATTENTION : Pour exécuter ce test dans un notebook, il faut utiliser un appel à unittest.main() modifié.
    # Dans PyCharm, vous pouvez utiliser la version normale sans paramètre, cfr ci-dessous.
    # unittest.main()
    unittest.main(argv=["first-arg-is-ignored"], exit=False)

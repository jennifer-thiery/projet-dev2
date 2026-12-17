"""Usage d'IA : aucune"""

import unittest
from datetime import date, datetime

from domain.enums import BracketType
from domain.error import (
    ExistingLicenceError,
    InvalidBirthdateError,
    InvalidEmailError,
    InvalidLicenceFormatError,
    InvalidPhoneNumberError,
    InvalidRankingError,
)
from domain.player import Player
from domain.tournament import Tournament

players = [
    Player(
        "12345678",
        "Chales",
        "l'éclair",
        datetime(2007, 10, 26),
        "TTC Wavre",
        "NC",
        "email@jsp.com",
        "0467676767",
        False,
    ),
    Player(
        "87654321",
        "Natan",
        "oiseaux",
        datetime(2001, 10, 28),
        "TTC Waterloo",
        "E0",
        "email@jsp.com",
        "0467676767",
        True,
    ),
    Player(
        "14253678",
        "lui",
        "de lippel",
        datetime(2012, 5, 17),
        "TTC Nivelles",
        "D6",
        "email@jsp.com",
        "0467676767",
        False,
    ),
    Player(
        "41258693", "Jenifa", "cerise", datetime(1989, 7, 17), "TTC Uccle", "D0", "email@jsp.com", "0467676767", False
    ),
    Player(
        "12348765", "Antoin", "burger", datetime(2017, 5, 17), "TTC LLN", "C6", "Monemail@jsp.com", "0467676767", True
    ),
    Player(
        "45875632", "Anthony", "Hugo", datetime(2005, 5, 17), "TTC Liège", "B0", "email@jsp.com", "0467676767", False
    ),
]


class TestPlayer(unittest.TestCase):
    def test_get_brackets(self):
        self.assertEqual(players[0].get_brackets(), [BracketType.BEGINNER])  # NC - 20 - 1
        self.assertEqual(players[1].get_brackets(), [BracketType.BEGINNER, BracketType.INTERMEDIATE])  # E0 - 26 - 2
        self.assertEqual(players[2].get_brackets(), [BracketType.JUNIOR])  # D6 - 15 - 1
        self.assertEqual(players[3].get_brackets(), [BracketType.INTERMEDIATE])  # D0 - 39 - 1
        self.assertEqual(players[4].get_brackets(), [BracketType.JUNIOR, BracketType.EXPERT])  # C6 - 10 - 2
        self.assertEqual(players[5].get_brackets(), [BracketType.EXPERT])  # B0 - 22 - 1

    def test_check_licence_number_ok(self):
        self.assertIsNone(Player.check_licence_number("12345678"))

    def test_check_licence_number_wrong_format(self):
        self.assertRaises(InvalidLicenceFormatError, Player.check_licence_number, "1234")
        self.assertRaises(InvalidLicenceFormatError, Player.check_licence_number, "1234567a")

    def test_check_birthdate_format_ok(self):
        self.assertEqual(Player.check_birthdate_format("17/05/2005"), date(2005, 5, 17))

    def test_check_birthdate_format_nonexistent_date(self):
        self.assertRaises(InvalidBirthdateError, Player.check_birthdate_format, "32/06/2000")

    def test_check_birthdate_format_wrong_format(self):
        self.assertRaises(InvalidBirthdateError, Player.check_birthdate_format, "17-05-2005")

    def test_check_federation_ranking_ok(self):
        self.assertIsNone(Player.check_federation_ranking("D0"))

    def test_check_federation_ranking_nonexistent_ranking(self):
        self.assertRaises(InvalidRankingError, Player.check_federation_ranking, "A")
        self.assertRaises(InvalidRankingError, Player.check_federation_ranking, "Z9")
        self.assertRaises(InvalidRankingError, Player.check_federation_ranking, "00")

    def test_check_email_ok(self):
        self.assertIsNone(Player.check_email("test@example.com"))

    def test_check_email_wrong_format(self):
        self.assertRaises(InvalidEmailError, Player.check_email, "test-accents-é@example.com")
        self.assertRaises(InvalidEmailError, Player.check_email, "test.com")
        self.assertRaises(InvalidEmailError, Player.check_email, "test@example")
        self.assertRaises(InvalidEmailError, Player.check_email, "test")

    def test_check_phone_number_ok(self):
        self.assertIsNone(Player.check_phone_number("0412345678"))
        self.assertIsNone(Player.check_phone_number("+32412345678"))

    def test_check_phone_number_wrong_format(self):
        self.assertRaises(InvalidPhoneNumberError, Player.check_phone_number, "0412")
        self.assertRaises(InvalidPhoneNumberError, Player.check_phone_number, "abcdefg")

    def test_check_licence_exists_ok(self):
        tournament = Tournament(players)
        new_player = Player(
            "45127896", "Muis", "No", datetime(2005, 5, 17), "TTC Liège", "B0", "email@jsp.com", "0467676767", False
        )

        self.assertIsNone(tournament.check_licence_exists(new_player.licence_number))

    def test_check_licence_exists_duplicate(self):
        tournament = Tournament(players)
        new_duplicate_player = Player(
            "12348765", "Muis", "No", datetime(2005, 5, 17), "TTC Liège", "B0", "email@jsp.com", "0467676767", False
        )

        self.assertRaises(ExistingLicenceError, tournament.check_licence_exists, new_duplicate_player.licence_number)


if __name__ == "__main__":
    # launch test : python -m unittest -v tests.test_player
    unittest.main()

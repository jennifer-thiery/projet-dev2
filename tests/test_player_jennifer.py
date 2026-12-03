import unittest
from datetime import datetime

from domain.enums import BracketType
from domain.player import Player

players = [
    Player(12345678, "Chales", "l'éclair", datetime(2007, 10, 26), "TTC Wavre", "NC", "email@jsp.com", "67", False),
    Player(87654321, "Natan", "oiseaux", datetime(2001, 10, 28), "TTC Waterloo", "E0", "email@jsp.com", "67", True),
    Player(14253678, "lui", "de lippel", datetime(2012, 5, 17), "TTC Nivelles", "D6", "email@jsp.com", "67", False),
    Player(41258693, "Jenifa", "cerise", datetime(1989, 7, 17), "TTC Uccle", "D0", "email@jsp.com", "67", False),
    Player(12348765, "Antoin", "burger", datetime(2017, 5, 17), "TTC LLN", "C6", "Monemail@jsp.com", "67", True),
    Player(12348765, "Anthony", "Hugo", datetime(2005, 5, 17), "TTC Liège", "B0", "email@jsp.com", "67", False),
]


class TestPlayer(unittest.TestCase):
    def test_get_brackets(self):
        self.assertEqual(players[0].get_brackets(), [BracketType.BEGINNER])  # NC - 20 - 1
        self.assertEqual(players[1].get_brackets(), [BracketType.BEGINNER, BracketType.INTERMEDIATE])  # E0 - 26 - 2
        self.assertEqual(players[2].get_brackets(), [BracketType.JUNIOR])  # D6 - 15 - 1
        self.assertEqual(players[3].get_brackets(), [BracketType.INTERMEDIATE])  # D0 - 39 - 1
        self.assertEqual(players[4].get_brackets(), [BracketType.JUNIOR, BracketType.EXPERT])  # C6 - 10 - 2
        self.assertEqual(players[5].get_brackets(), [BracketType.EXPERT])  # B0 - 22 - 1

if __name__ == "__main__":
    # launch test : python -m unittest -v tests.test_player_jennifer
    unittest.main()

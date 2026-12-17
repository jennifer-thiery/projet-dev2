import datetime
import unittest

from domain.enums import MatchType
from domain.match import Match
from domain.player import Player

player = Player(12345678, "Chales", "l'éclair", datetime.datetime(2020, 5, 17), "NC", "100", "Monemail", "67", True)
player2 = Player(87654321, "Natan", "oiseaux", datetime.datetime(2020, 5, 17), "NC", "100", "Monemail", "67", True)


class TestMatchCharles(unittest.TestCase):
    def test_match_creation(self):
        mach = Match(1, [player, player2], MatchType.POOL)
        self.assertEqual(mach.id, 1)
        self.assertEqual(mach.players, [player, player2])
        self.assertEqual(mach.sets, ())
        self.assertEqual(mach.type, MatchType.POOL)
        self.assertEqual(mach.scores, [0, 0])

    def test_match_record_result(self):
        mach = Match(1, [player, player2], MatchType.POOL)
        mach.record_result([[11, 9], [11, 9], [11, 9]])
        self.assertEqual(mach.winner, player)
        mach2 = Match(1, [player, player2], MatchType.POOL)
        mach3 = Match(1, [player, player2], MatchType.POOL)
        mach4 = Match(1, [player, player2], MatchType.POOL)
        mach5 = Match(1, [player, player2], MatchType.POOL)
        mach6 = Match(1, [player, player2], MatchType.POOL)
        with self.assertRaises(ValueError):
            mach2.record_result([[11, 9], [11, 9], [11, 10]])

        with self.assertRaises(ValueError):
            mach3.record_result([[-11, 0], [11, 0], [11, 0]])
        with self.assertRaises(ValueError):
            mach4.record_result([[11, 0], [11, 0], [11, 0], [11, 0]])
        with self.assertRaises(ValueError):
            mach5.record_result([[11, 0], [11, 0]])
        with self.assertRaises(ValueError):
            mach6.record_result([[11, 0], [11, 0], [0, 11], [0, 11]])

    def test_match_is_played(self):
        mach = Match(1, [player, player2], MatchType.POOL)
        self.assertFalse(mach.is_played())
        mach2 = Match(1, [player, player2], MatchType.POOL)
        mach2.record_result([[11, 0], [11, 0], [11, 0]])
        self.assertTrue(mach2.is_played())


if __name__ == "__main__":
    unittest.main(argv=["first-arg-is-ignored"], exit=False)

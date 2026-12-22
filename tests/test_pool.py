# Usage de l'ia : Aucune IAG n'a été utlisé dans la redaction de ce document.


# pour tester ce fichier : python -m unittest tests.test_pool

import datetime
import unittest

from domain.enums import MatchType
from domain.player import Player
from domain.pool import Pool


class TestPool(unittest.TestCase):
    def create_player(
        self,
        licence_number,
        firstname,
        lastname,
    ):
        return Player(
            licence_number,
            firstname,
            lastname,
            datetime.datetime(2000, 5, 17),
            "Club test",
            "NC",
            f"{firstname.lower()}@example.com",
            "0471234567",
            True,
        )

    def test_pool_creation(self):
        pool = Pool(1)

        self.assertEqual(pool.id, 1)
        self.assertEqual(pool.players, [])
        self.assertEqual(pool.matches, [])

    def test_pool_addplayer(self):
        pool = Pool(1)
        player = self.create_player(
            "12345678",
            "Chales",
            "l'eclair",
        )

        pool.add_player(player)

        self.assertEqual(len(pool.players), 1)
        self.assertIs(pool.players[0], player)
        self.assertEqual(
            (
                pool.players[0].licence_number,
                pool.players[0].firstname,
                pool.players[0].lastname,
                pool.players[0].birthdate,
                pool.players[0].club,
                pool.players[0].federation_ranking,
                pool.players[0].email,
                pool.players[0].phone_number,
                pool.players[0].second_bracket,
            ),
            (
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
        )

    def test_pool_generation(self):
        pool = Pool(1)
        players = [
            self.create_player("12345678", "Chales", "Premier"),
            self.create_player("87654321", "Natan", "Second"),
            self.create_player("12348765", "Antoin", "Troisieme"),
            self.create_player("87651234", "Geniphèr", "Quatrieme"),
        ]
        for player in players:
            pool.add_player(player)

        pool.create_matches()

        self.assertEqual(len(pool.matches), 6)
        self.assertEqual(
            [match.id for match in pool.matches],
            [f"poule_1_match_{number}" for number in range(1, 7)],
        )
        self.assertTrue(all(match.type == MatchType.POOL for match in pool.matches))
        self.assertEqual(pool.matches[0].players, [players[0], players[1]])
        self.assertEqual(pool.matches[1].players, [players[2], players[3]])

    def test_pool_generation_with_three_players(self):
        pool = Pool(2)
        players = [
            self.create_player("12345678", "Chales", "Premier"),
            self.create_player("87654321", "Natan", "Second"),
            self.create_player("12348765", "Antoin", "Troisieme"),
        ]
        for player in players:
            pool.add_player(player)

        pool.create_matches()

        self.assertEqual(len(pool.matches), 3)
        self.assertEqual(
            [match.id for match in pool.matches],
            [
                "poule_2_match_1",
                "poule_2_match_2",
                "poule_2_match_3",
            ],
        )
        self.assertTrue(all(match.type == MatchType.POOL for match in pool.matches))

    def test_pool_generation_with_two_players(self):
        pool = Pool(1)
        for player in (
            self.create_player("12345678", "Chales", "Premier"),
            self.create_player("87654321", "Natan", "Second"),
        ):
            pool.add_player(player)

        pool.create_matches()

        self.assertEqual(pool.matches, [])

    def test_pool_generation_with_no_player(self):
        pool = Pool(1)

        pool.create_matches()

        self.assertEqual(pool.matches, [])


if __name__ == "__main__":
    # ATTENTION : Pour exécuter ce test dans un notebook, il faut utiliser un appel à unittest.main() modifié.
    # Dans PyCharm, vous pouvez utiliser la version normale sans paramètre, cfr ci-dessous.
    # unittest.main()
    unittest.main(argv=["first-arg-is-ignored"], exit=False)

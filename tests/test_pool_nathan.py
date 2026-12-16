# pour tester ce fichier : python -m unittest tests.test_pool_nathan

import datetime
import unittest

from domain.player import Player
from domain.pool import Pool


class TestPoolNathan(unittest.TestCase):
    def test_pool_creation(self):
        pool = Pool(1)
        self.assertEqual(pool.id, 1)
        self.assertEqual(len(pool.players), 0)
        self.assertEqual(len(pool.matches), 0)

    def test_pool_addplayer(self):
        pool = Pool(1)
        player = Player(
            "12345678",
            "Chales",
            "l'éclair",
            datetime.datetime(2020, 5, 17),
            "100",
            "NC",
            "Monemail",
            "67",
            True,
        )
        pool.add_player(player)
        self.assertEqual(
            pool.players[0].licence_number,
            Player(
                "12345678",
                "Chales",
                "l'éclair",
                datetime.datetime(2020, 5, 17),
                "100",
                "NC",
                "Monemail",
                "67",
                True,
            ).licence_number,
        )
        self.assertEqual(
            pool.players[0].firstname,
            Player(
                "12345678",
                "Chales",
                "l'éclair",
                datetime.datetime(2020, 5, 17),
                "100",
                "NC",
                "Monemail",
                "67",
                True,
            ).firstname,
        )
        self.assertEqual(
            pool.players[0].lastname,
            Player(
                "12345678",
                "Chales",
                "l'éclair",
                datetime.datetime(2020, 5, 17),
                "100",
                "NC",
                "Monemail",
                "67",
                True,
            ).lastname,
        )
        self.assertEqual(
            pool.players[0].birthdate,
            Player(
                "12345678",
                "Chales",
                "l'éclair",
                datetime.datetime(2020, 5, 17),
                "100",
                "NC",
                "Monemail",
                "67",
                True,
            ).birthdate,
        )
        self.assertEqual(
            pool.players[0].club,
            Player(
                "12345678",
                "Chales",
                "l'éclair",
                datetime.datetime(2020, 5, 17),
                "100",
                "NC",
                "Monemail",
                "67",
                True,
            ).club,
        )
        self.assertEqual(
            pool.players[0].federation_ranking,
            Player(
                "12345678",
                "Chales",
                "l'éclair",
                datetime.datetime(2020, 5, 17),
                "100",
                "NC",
                "Monemail",
                "67",
                True,
            ).federation_ranking,
        )
        self.assertEqual(
            pool.players[0].email,
            Player(
                "12345678",
                "Chales",
                "l'éclair",
                datetime.datetime(2020, 5, 17),
                "100",
                "NC",
                "Monemail",
                "67",
                True,
            ).email,
        )
        self.assertEqual(
            pool.players[0].phone_number,
            Player(
                "12345678",
                "Chales",
                "l'éclair",
                datetime.datetime(2020, 5, 17),
                "100",
                "NC",
                "Monemail",
                "67",
                True,
            ).phone_number,
        )
        self.assertEqual(
            pool.players[0].second_bracket,
            Player(
                "12345678",
                "Chales",
                "l'éclair",
                datetime.datetime(2020, 5, 17),
                "100",
                "NC",
                "Monemail",
                "67",
                True,
            ).second_bracket,
        )

    def test_pool_generation(self):
        pool = Pool(1)
        player1 = Player(
            "12345678",
            "Chales",
            "l'éclair",
            datetime.datetime(2020, 5, 17),
            "100",
            "NC",
            "Monemail",
            "67",
            True,
        )
        player2 = Player(
            "87654321",
            "Natan",
            "oiseaux",
            datetime.datetime(2020, 5, 17),
            "100",
            "NC",
            "Monemail",
            "67",
            True,
        )
        player3 = Player(
            "12348765",
            "Antoin",
            "burger",
            datetime.datetime(2020, 5, 17),
            "100",
            "NC",
            "Monemail",
            "67",
            True,
        )
        player4 = Player(
            "87651234",
            "Chales",
            "l'éclair",
            datetime.datetime(2020, 5, 17),
            "100",
            "NC",
            "Monemail",
            "67",
            True,
        )
        pool.add_player(player1)
        pool.add_player(player2)
        pool.add_player(player3)
        pool.add_player(player4)
        pool.create_matches()
        self.assertEqual(pool.matches[0].id, "poule_1_match_1")
        self.assertEqual(pool.matches[1].id, "poule_1_match_2")
        self.assertEqual(pool.matches[0].players[0], player1)
        self.assertEqual(pool.matches[0].players[1], player2)


if __name__ == "__main__":
    # ATTENTION : Pour exécuter ce test dans un notebook, il faut utiliser un appel à unittest.main() modifié.
    # Dans PyCharm, vous pouvez utiliser la version normale sans paramètre, cfr ci-dessous.
    # unittest.main()
    unittest.main(argv=["first-arg-is-ignored"], exit=False)

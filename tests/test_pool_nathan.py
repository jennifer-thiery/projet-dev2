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
            12345678, "Chales", "l'éclair", datetime.datetime(2020, 5, 17), "NC", "100", "Monemail", "67", True
        )
        pool.add_player(player)
        self.assertEqual(
            pool.players[0].licence_number,
            Player(
                12345678, "Chales", "l'éclair", datetime.datetime(2020, 5, 17), "NC", "100", "Monemail", "67", True
            ).licence_number,
        )
        self.assertEqual(
            pool.players[0].firstname,
            Player(
                12345678, "Chales", "l'éclair", datetime.datetime(2020, 5, 17), "NC", "100", "Monemail", "67", True
            ).firstname,
        )
        self.assertEqual(
            pool.players[0].lastname,
            Player(
                12345678, "Chales", "l'éclair", datetime.datetime(2020, 5, 17), "NC", "100", "Monemail", "67", True
            ).lastname,
        )


if __name__ == "__main__":
    # ATTENTION : Pour exécuter ce test dans un notebook, il faut utiliser un appel à unittest.main() modifié.
    # Dans PyCharm, vous pouvez utiliser la version normale sans paramètre, cfr ci-dessous.
    # unittest.main()
    unittest.main(argv=["first-arg-is-ignored"], exit=False)

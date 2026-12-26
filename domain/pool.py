from domain.enums import MatchType
from domain.match import Match
from domain.player import Player


class Pool:
    def __init__(self, id: str):
        self.__id = id
        self.__players: list[Player] = []
        self.__matches: list[Match] = []

    @property
    def id(self) -> str:
        return self.__id

    @property
    def players(self) -> list[Player]:
        return self.__players

    @property
    def matches(self) -> list[Match]:
        return self.__matches

    def add_player(self, player: Player) -> None:
        """Ajoute un joueur à la poule.

        PRE : player est une instance de joueur valide (possédant au moins
              les attributs firstname et lastname).
        POST : ajoute player à la fin de la liste des joueurs de la poule
               (self.__players). Ne renvoie rien.
        """
        self.__players.append(player)

    def create_matches(self) -> None:
        """Génère les matchs de la poule.

        PRE :
            - self.__matches est vide.
        POST :
            - 3 joueurs : ajoute 3 Match (MatchType.POOL, id "poule_<id>_match_1" à "match_3") pour chaque paire unique.
            - 4 joueurs : ajoute 6 Match (MatchType.POOL, id "poule_<id>_match_1" à "match_6") pour chaque paire unique.
            - Autre nombre de joueurs : aucun match ajouté.
            - Ne renvoie rien.
        """
        id_nbr = 1
        if len(self.__players) == 4:  # 4 joueurs dans la poule
            for i in range(3):
                a = i % 2
                b = 1 + int(i / 2)
                c = -1 - a * 2 - b
                self.__matches.append(
                    Match(
                        f"poule_{self.__id}_match_{id_nbr}", [self.__players[a], self.__players[a + b]], MatchType.POOL
                    )
                )
                id_nbr += 1
                self.__matches.append(
                    Match(
                        f"poule_{self.__id}_match_{id_nbr}",
                        [self.__players[c], self.__players[3]],
                        MatchType.POOL,
                    )
                )
                id_nbr += 1
                # Si vous comprenez pas la logique tkt c'est des maths
        elif len(self.__players) == 3:  # 3 joueurs dans la poule
            for i in range(3):
                self.__matches.append(
                    Match(
                        f"poule_{self.__id}_match_{id_nbr}", [self.__players[-1 + i], self.__players[i]], MatchType.POOL
                    )
                )
                id_nbr += 1

    def ranking(self) -> list[tuple]:
        """Calcule le classement des joueurs de la poule.

        PRE :
            - Les joueurs des matchs de self.__matches appartiennent à self.__players.
            - Chaque match terminé a un winner dans match.players et un attribut scores de 2 nombres.
        POST :
            - Renvoie une liste de tuples (player, played, wins, losses, points) pour chaque joueur de self.__players.
            - Liste triée par points décroissants (ordre d'inscription conservé si égalité).
            - Les matchs dont winner vaut None sont ignorés.
            - Ne modifie pas l'état de la poule.
        """
        stats = {}
        for player in self.__players:
            stats[player] = {"player": player, "played": 0, "wins": 0, "losses": 0, "points": 0}

        for match in self.__matches:
            winner = match.winner
            if winner is None:
                continue

            loser = match.players[0] if winner == match.players[1] else match.players[1]

            winner_stats = stats[winner]
            loser_stats = stats[loser]

            winner_stats["played"] += 1
            winner_stats["wins"] += 1

            loser_stats["played"] += 1
            loser_stats["losses"] += 1

            if winner == match.players[0]:
                winner_stats["points"] += match.scores[0]
                loser_stats["points"] += match.scores[1]
            else:
                winner_stats["points"] += match.scores[1]
                loser_stats["points"] += match.scores[0]

        final_ranking = sorted(stats.values(), key=lambda p: p["points"], reverse=True)
        p_list = []

        for p in final_ranking:
            p_list.append((p["player"], p["played"], p["wins"], p["losses"], p["points"]))

        return p_list

    def nbr_matches_left(self) -> int:
        nbr = 0
        for match in self.__matches:
            if match.scores == [0, 0]:
                nbr += 1
        return nbr

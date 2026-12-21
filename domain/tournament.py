from datetime import date

from data.action_db_players import (
    add_player_to_db,
    remove_player_from_db,
    update_player_in_db,
)
from data.action_db_tournament import save_new_brackets
from domain.bracket import Bracket
from domain.enums import BracketType, State
from domain.error import ExistingLicenceError
from domain.player import Player


class Tournament:
    def __init__(self, players: list[Player] = None):  # list[Player] for test if player exists
        self.__name: str = "Open de la Saint-Nicolas"
        self.__all_players: list[Player] = list(players) if players else []
        self.__brackets = [Bracket(bracket_type) for bracket_type in BracketType]
        self.__state: State = State.NOT_STARTED

    @property
    def name(self) -> str:
        return self.__name

    @property
    def all_players(self) -> list[Player]:
        return self.__all_players

    @property
    def brackets(self) -> list[Bracket]:
        return self.__brackets

    def check_licence_exists(self, licence_number: str, ignore: str | None = None) -> bool:
        """Vérifie si la licence est déjà présente dans la liste des participants.
        PRE  :  La licence introduite doit être composé de 8 chiffres.
        POST :  Lève ExistingLicenceError si la licence est déjà présente, sauf si on choisie de l'ignorer (pour l'édition du joueur).
        """
        if licence_number != ignore and self.player_pointer(licence_number) is not None:
            raise ExistingLicenceError(licence_number)

    def player_pointer(self, licence_number: str) -> Player | None:
        """Returns the specified player
        PRE : The licence_number of the player we want to fetch
        POST : Returns the player with the specified licence number
        """
        for player in self.__all_players:
            if player.licence_number == licence_number:
                return player
        return None

    def add_player_to_tournament(self, new_player: Player) -> None:
        """Ajoute un nouveau joueur à la liste des joueurs.
        PRE  :  Le numéro de la licence (licence_number) doit être composé  de 8 chiffres.
                Le numéro de la licence (licence_number) ne doit pas déjà présente dans la liste des participants.
                Le classement fédéral (federation_ranking) doit être une valeur valide (RM-01).
        POST :  Ajoute un nouveau participant dans la liste des joueurs (directement dans la db).
                Ne revoie rien
        """
        add_player_to_db(
            {
                "licence_number": new_player.licence_number,
                "firstname": new_player.firstname,
                "lastname": new_player.lastname,
                "birthdate": new_player.birthdate.strftime("%Y-%m-%d"),
                "club": new_player.club,
                "federation_ranking": new_player.federation_ranking,
                "email": new_player.email,
                "phone_number": new_player.phone_number,
                "second_bracket": new_player.second_bracket,
            }
        )
        self.__all_players.append(new_player)

    def edit_player(
        self,
        p_licence_number: str,
        licence_number: str,
        firstname: str,
        lastname: str,
        birthdate: date,
        club: str,
        federation_ranking: str,
        email: str,
        phone_number: str,
        second_bracket: bool,
    ) -> None:
        """Modifies the specified player
        PRE : p_licence_number is the licence number of the player as it is in the player object at the moment of call
              licence_number is the potentially new licence number (can be the same as p_licence_number)
              and all the other parameters values can be the same as the value in player.
        POST : Met à jour le joueur dans la base. Ne renvoie rien.
        """
        update_player_in_db(
            p_licence_number,
            {
                "licence_number": licence_number,
                "firstname": firstname,
                "lastname": lastname,
                "birthdate": birthdate.strftime("%Y-%m-%d"),
                "club": club,
                "federation_ranking": federation_ranking,
                "email": email,
                "phone_number": phone_number,
                "second_bracket": second_bracket,
            },
        )
        for player in self.__all_players:  # player references the dict Player inside of all_players
            if player.licence_number == p_licence_number:
                player.licence_number = licence_number
                player.firstname = firstname
                player.lastname = lastname
                player.birthdate = birthdate
                player.club = club
                player.federation_ranking = federation_ranking
                player.email = email
                player.phone_number = phone_number
                player.second_bracket
                break

    def delete_player_from_tournament(self, licence_number: str) -> None:
        """Supprime un joueur de la base.
        PRE  : licence_number as its name implies is the licence number of the player to be deleted
        POST : Le joueur est supprimé de la base. Ne renvoie rien.
        """
        remove_player_from_db(licence_number)
        for player in self.__all_players:
            if player.licence_number == licence_number:
                self.__all_players.remove(player)

    def add_players_to_brackets(self) -> None:
        """Ajoute chaque joueur dans les tableaux où il est inscrit et les poules de chaque tableau sont créée.
        PRE  : Aucune.
        POST : Les participants on été ajouter à leur bracket. Ensuite chaque tableau crée ses poules.
        """

        """Prépare le nouveau tirage, puis le sauvegarde avant de l'afficher."""
        brackets = [Bracket(bracket_type) for bracket_type in BracketType]
        for player in self.__all_players:
            for bracket_type in player.get_brackets():
                brackets[bracket_type.index].add_player(player)
        self.check_enough_players(brackets)
        for bracket in brackets:
            if len(bracket.players) >= 6:
                bracket.create_pools()
        save_new_brackets(brackets)

    def check_enough_players(self, brackets: list[Bracket]) -> None:
        for bracket in brackets:
            if len(bracket.players) < 6:
                new_index = bracket.type.index + 1
                if new_index == len(brackets):
                    new_index -= 2
                elif new_index == BracketType.JUNIOR.index + 1:
                    for player in bracket.players:
                        if not player.second_bracket:
                            player.second_bracket = True
                            for new_bracket in player.get_brackets():
                                new_bracket.add_player(player)
                for player in bracket.players:
                    if brackets[new_index].is_player_in(player.licence_number) == -1:
                        brackets[new_index].add_player(player)

    @property
    def state(self) -> State:
        return self.__state

    def reset_state(self) -> None:
        self.__state = State.NOT_STARTED

    def start_tournament(self) -> State:
        if self.__state != State.NOT_STARTED:
            raise ValueError("Le tournoi a déjà commencé ou est terminé.")
        self.__state = State.IN_PROGRESS

    def finish_tournament(self) -> State:
        if self.__state != State.IN_PROGRESS:
            raise ValueError("Le tournoi doit être en cours pour être terminé.")
        self.__state = State.FINISHED

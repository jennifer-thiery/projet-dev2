import re
from datetime import date, datetime

from domain.enums import BracketType, FederationRanking
from domain.error import (
    InvalidBirthdateError,
    InvalidEmailError,
    InvalidLicenceFormatError,
    InvalidPhoneNumberError,
    InvalidRankingError,
)


class Player:
    @staticmethod
    def check_licence_number(licence_number: str) -> None:
        if len(licence_number) != 8 or not licence_number.isdigit():
            raise InvalidLicenceFormatError()

    @staticmethod
    def check_birthdate_format(value: str) -> date:
        try:
            return datetime.strptime(value, "%d/%m/%Y").date()
        except ValueError:
            raise InvalidBirthdateError()

    @staticmethod
    def check_federation_ranking(ranking: str) -> None:
        if ranking not in list(FederationRanking):
            raise InvalidRankingError()

    @staticmethod
    def check_email(email: str) -> None:
        regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not re.fullmatch(regex, email):
            raise InvalidEmailError()

    @staticmethod
    def check_phone_number(number: str) -> None:
        regex = r"^(\+32|0)[ ]?[49]([.\s-]?\d{2}){3,4}$"
        if not re.match(regex, number):
            raise InvalidPhoneNumberError()

    def __init__(
        self,
        licence_number: str,
        firstname: str,
        lastname: str,
        birthdate: date,
        club: str,
        federation_ranking: str,
        email: str,
        phone_number: str,
        second_bracket: bool,
    ):
        """Créer un nouveau joueur.
        PRE  :  Tous les éléments sont remplis.
        POST :  Un nouveau joueur est créé.
                Lève InvalidLicenceFormatError si la licence (licence_number) n'est pas composé  de 8 chiffres.
                Lève InvalidBirthdateError si la date de naissance n'est pas dans le bon format (JJ/MM/AAAA).
                Lève InvalidRankingError si le classement fédéral (federation_ranking) n'est pas une valeur valide (RM-01).
        """
        self.check_licence_number(licence_number)
        self.check_federation_ranking(federation_ranking)

        self.__licence_number = licence_number
        self.__firstname = firstname
        self.__lastname = lastname
        self.__birthdate = birthdate
        self.__club = club
        self.__federation_ranking = federation_ranking
        self.__email = email
        self.__phone_number = phone_number
        self.__second_bracket = second_bracket

    @property
    def licence_number(self) -> str:
        return self.__licence_number

    @licence_number.setter
    def licence_number(self, licence_number) -> None:
        self.__licence_number = licence_number

    @property
    def firstname(self) -> str:
        return self.__firstname

    @firstname.setter
    def firstname(self, firstname) -> None:
        self.__firstname = firstname

    @property
    def lastname(self) -> str:
        return self.__lastname

    @lastname.setter
    def lastname(self, lastname) -> None:
        self.__lastname = lastname

    @property
    def birthdate(self) -> date:
        return self.__birthdate

    @birthdate.setter
    def birthdate(self, birthdate) -> None:
        self.__birthdate = birthdate

    @property
    def club(self) -> str:
        return self.__club

    @club.setter
    def club(self, club) -> None:
        self.__club = club

    @property
    def federation_ranking(self) -> str:
        return self.__federation_ranking

    @federation_ranking.setter
    def federation_ranking(self, federation_ranking) -> None:
        self.__federation_ranking = federation_ranking

    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, email) -> None:
        self.__email = email

    @property
    def phone_number(self) -> str:
        return self.__phone_number

    @phone_number.setter
    def phone_number(self, phone_number):
        self.__phone_number = phone_number

    @property
    def second_bracket(self) -> bool:
        return self.__second_bracket

    @second_bracket.setter
    def second_bracket(self, second_bracket) -> None:
        self.__second_bracket = second_bracket

    def get_age(self, current_year: int) -> int:
        return current_year - self.__birthdate.year

    def get_brackets(self) -> list:
        """Détermine dans quel(s) tableau(x) le joueur est éligible de jouer en fonction de son classement et du nombre de tableaux qu'il souhaite jouer.
        PRE  :  Le joueur a un classement fédéral valide.
                Le joueur a défini s'il voulait jouer dans un deuxième tableau.
        POST :  Renvoie la liste de types de tableaux (1 ou 2 types) dans lesquels le joueur va jouer.
                Le choix des tableaux est selon le classement du joueur et/ou l'âge (RM-01).
        """
        max_beginner = FederationRanking.E0.ranking_weight
        max_itermediate = FederationRanking.D0.ranking_weight

        brackets_list = []
        if self.get_age(date.today().year) <= 15:
            brackets_list.append(BracketType.JUNIOR)
        else:
            match FederationRanking(self.__federation_ranking).ranking_weight:
                case x if x <= max_beginner:
                    brackets_list.append(BracketType.BEGINNER)
                case x if x > max_beginner and x <= max_itermediate:
                    brackets_list.append(BracketType.INTERMEDIATE)
                case _:
                    brackets_list.append(BracketType.EXPERT)

        if self.__second_bracket:
            match brackets_list[0]:
                case BracketType.BEGINNER:
                    brackets_list.append(BracketType.INTERMEDIATE)
                case BracketType.INTERMEDIATE:
                    brackets_list.append(BracketType.EXPERT)
                case BracketType.JUNIOR:
                    match FederationRanking(self.__federation_ranking).ranking_weight:
                        case x if x <= max_beginner:
                            brackets_list.append(BracketType.BEGINNER)
                        case x if x > max_beginner and x <= max_itermediate:
                            brackets_list.append(BracketType.INTERMEDIATE)
                        case _:
                            brackets_list.append(BracketType.EXPERT)
                case _:
                    pass
        return brackets_list

    def player_overview(self) -> str:
        return (
            f"Joueur : {self.__firstname} {self.__lastname} ({self.__licence_number})\n"
            f"Date de naissance : {self.__birthdate.strftime('%d/%m/%Y')} ({self.get_age(date.today().year)} ans)\n"
            f"Classement : {self.__federation_ranking}\n"
            f"Club : {self.__club}\n"
            f"Coordonées : {self.__email} | {self.__phone_number}\n"
        )

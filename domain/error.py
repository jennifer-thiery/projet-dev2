class InvalidLicenceFormatError(Exception):
    def __str__(self):
        return "La licence doit être composée de 8 chiffres."


class ExistingLicenceError(Exception):
    def __init__(self, licence_number: str):
        self.__licence_number = licence_number

    def __str__(self):
        return f"La licence {self.__licence_number} existe déjà dans la liste des participants."


class InvalidBirthdateError(Exception):
    def __str__(self):
        return "Format attendu : JJ/MM/AAAA."


class InvalidRankingError(Exception):
    def __str__(self):
        return "Classement invalide."


class InvalidEmailError(Exception):
    def __str__(self):
        return "Email invalide."


class InvalidPhoneNumberError(Exception):
    def __str__(self):
        return "Numéro de téléphone invalide."

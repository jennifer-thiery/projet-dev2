from sqlite3 import Error

from textual.app import ComposeResult
from textual.containers import VerticalScroll
from textual.screen import Screen
from textual.validation import ValidationResult, Validator
from textual.widgets import Button, Checkbox, Footer, Header, Input, Label, Select, Static

from data.action_db_players import add_player_to_db, remove_player_from_db, update_player_in_db
from domain.enums import FederationRanking
from domain.error import (
    ExistingLicenceError,
    InvalidBirthdateError,
    InvalidEmailError,
    InvalidLicenceFormatError,
    InvalidPhoneNumberError,
)
from domain.player import Player
from interface.textual.widgets.confirm_modal import ConfirmModal


# Validators to check if input isn't empty and format of licence number, date, email, phone number ...
class NotEmpty(Validator):
    def validate(self, value: str) -> ValidationResult:
        if value.strip():
            return self.success()
        return self.failure("Ce champ est obligatoire.")


class LicenceNumber(Validator):
    def __init__(self, tournament, current_player: Player | None = None):
        super().__init__()
        self.tournament = tournament
        self.current_licence = current_player.licence_number if current_player else None

    def validate(self, value: str) -> ValidationResult:
        try:
            Player.check_licence_number(value)
            self.tournament.check_licence_exists(value, ignore=self.current_licence)
        except (ExistingLicenceError, InvalidLicenceFormatError) as error:
            return self.failure(str(error))
        return self.success()


class DateFormat(Validator):
    def validate(self, value: str) -> ValidationResult:
        try:
            Player.check_birthdate_format(value)
        except InvalidBirthdateError as error:
            return self.failure(str(error))
        return self.success()


class Email(Validator):
    def validate(self, value: str) -> ValidationResult:
        try:
            Player.check_email(value)
        except InvalidEmailError as error:
            return self.failure(str(error))
        return self.success()


class PhoneNumber(Validator):
    def validate(self, value: str) -> ValidationResult:
        try:
            Player.check_phone_number(value)
        except InvalidPhoneNumberError as error:
            return self.failure(str(error))
        return self.success()


class AddPlayerForm(Screen[bool]):
    TITLE = "Ajouter un participant"
    BINDINGS = [("escape", "app.pop_screen", "Annuler")]

    def __init__(self, player: Player | None = None):
        super().__init__()
        self.__player = player

    def compose(self) -> ComposeResult:
        current_player = self.__player if self.__player else None

        self.__player_fields = [
            (
                "licence_number",
                "Numéro de licence",
                [LicenceNumber(self.app.tournament, current_player)],
            ),
            ("firstname", "Prénom", [NotEmpty()]),
            ("lastname", "Nom", [NotEmpty()]),
            ("birthdate", "Date de naissance", [DateFormat()]),
            ("club", "Club", [NotEmpty()]),
            ("federation_ranking", "Classement fédéral", []),
            ("email", "Email", [Email()]),
            ("phone_number", "Numéro de téléphone", [PhoneNumber()]),
        ]

        yield Header()

        with VerticalScroll():
            for field, label, validators in self.__player_fields:
                value = getattr(self.__player, field) if self.__player else ""
                yield Label(label)
                if field == "federation_ranking":
                    options = {
                        "options": [(rank.value, rank.value) for rank in FederationRanking],
                        "allow_blank": False,
                        "id": field,
                    }
                    if self.__player:
                        options["value"] = value
                    yield Select(**options)
                    continue
                if field == "birthdate" and self.__player:
                    value = value.strftime("%d/%m/%Y")
                yield Input(value=value, placeholder=label, id=field, validators=validators, validate_on=["blur"])
                yield Static("", id=f"error_{field}")

            if self.__player is None:
                yield Checkbox("Jouer un second tableau", id="second_bracket")
            else:
                if self.__player.second_bracket:
                    yield Checkbox("Jouer un second tableau", id="second_bracket", value=True)
                else:
                    yield Checkbox("Jouer un second tableau", id="second_bracket")
                yield Button("Supprimer", id="remove", variant="error")
            yield Button("Enregistrer", id="save", disabled=self.__player is None)

        yield Footer()

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "save":
            if not self.validate_fields():
                return
            fields = {field: self.get_widget_by_id(field).value for field, _, _ in self.__player_fields}
            try:
                fields["birthdate"] = Player.check_birthdate_format(fields["birthdate"])
                second_bracket = self.get_widget_by_id("second_bracket", Checkbox).value
                if self.__player is None:
                    self.app.tournament.add_player_to_tournament(Player(**fields, second_bracket=second_bracket))
                    add_player_to_db(
                        {
                            "licence_number": fields["licence_number"],
                            "firstname": fields["firstname"],
                            "lastname": fields["lastname"],
                            "birthdate": fields["birthdate"],
                            "club": fields["club"],
                            "federation_ranking": fields["federation_ranking"],
                            "email": fields["email"],
                            "phone_number": fields["phone_number"],
                            "second_bracket": second_bracket,
                        }
                    )
                    self.notify("Participant ajouté.")
                else:
                    self.app.tournament.edit_player(
                        self.__player.licence_number, **fields, second_bracket=second_bracket
                    )
                    update_player_in_db(
                        self.__player.licence_number,
                        {
                            "licence_number": fields["licence_number"],
                            "firstname": fields["firstname"],
                            "lastname": fields["lastname"],
                            "birthdate": fields["birthdate"],
                            "club": fields["club"],
                            "federation_ranking": fields["federation_ranking"],
                            "email": fields["email"],
                            "phone_number": fields["phone_number"],
                            "second_bracket": second_bracket,
                        },
                    )
                    self.notify("Participant modifié.")
            except (Error, ValueError) as error:
                self.notify(f"Enregistrement impossible ({error}).", severity="error")
                return
            self.dismiss(True)
        elif event.button.id == "remove":
            self.app.push_screen(ConfirmModal("Supprimer ce participant ?"), self.remove_confirmed)

    def remove_confirmed(self, confirmed: bool | None) -> None:
        if confirmed and self.__player is not None:
            try:
                self.app.tournament.delete_player_from_tournament(self.__player.licence_number)
                remove_player_from_db(self.__player.licence_number)
            except (Error, ValueError) as error:
                self.notify(f"Suppression impossible ({error}).", severity="error")
                return
            self.notify("Participant supprimé.")
            self.dismiss(True)

    def on_input_blurred(self, event: Input.Blurred) -> None:
        self.validate_fields(event.input)

    def validate_fields(self, blurred: Input | None = None) -> bool:
        all_valid = True
        for field in self.query(Input):
            result = field.validate(field.value)
            if not result.is_valid:
                all_valid = False
            if blurred is None or field is blurred:
                message = "" if result.is_valid else result.failure_descriptions[0]
                self.get_widget_by_id(f"error_{field.id}", Static).update(message)
        self.get_widget_by_id("save").disabled = not all_valid
        return all_valid


class EditOrRemoveForm(AddPlayerForm):
    TITLE = "Modifier ou supprimer un participant"
    BINDINGS = [("escape", "app.pop_screen", "Retour")]

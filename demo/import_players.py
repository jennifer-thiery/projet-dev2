import json
from datetime import datetime
from pathlib import Path

from data.action_db_players import import_players_to_db
from domain.enums import FederationRanking

PLAYERS_FILE = Path(__file__).parent / "all_players.json"


def read_players():
    fields = (
        "licence_number",
        "firstname",
        "lastname",
        "birthdate",
        "club",
        "federation_ranking",
        "email",
        "phone_number",
    )
    rankings = list(FederationRanking)
    players = json.loads(PLAYERS_FILE.read_text(encoding="utf-8-sig"))
    if not isinstance(players, list):
        raise TypeError("Le fichier doit contenir une liste de joueurs.")
    for number, player in enumerate(players, start=1):
        if (
            not isinstance(player, dict)
            or any(not isinstance(player.get(field), str) for field in fields)
            or not isinstance(player.get("second_bracket"), bool)
            or len(player["licence_number"]) != 8
            or not player["licence_number"].isdigit()
            or player["federation_ranking"] not in rankings
        ):
            raise ValueError(f"Joueur {number} invalide.")
        datetime.strptime(player["birthdate"], "%Y-%m-%d")
    return players


def import_player() -> list:
    players = import_players_to_db(read_players())
    return players

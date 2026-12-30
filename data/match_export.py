import csv

from data.action_db_tournament import load_tournament
from data.database import APP_FOLDER


# fonction qui cree un fichier csv dans un dossier export et qui contient les resultats de chaque match du tournoi set par set avec les numero de license des joueurs et le score de chaque set
def export_tournament_results():
    tournament = load_tournament()
    if tournament is None:
        raise ValueError("Le tournoi n'a pas pu être chargé depuis la base de données.")

    # Crée le dossier d'export s'il n'existe pas
    export_dir = APP_FOLDER / "export"
    export_dir.mkdir(exist_ok=True)

    rows = all_matches_as_csv_rows(tournament)
    with open(export_dir / "tournament_results.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile, delimiter=";")
        writer.writerow(
            [
                "Bracket Type",
                "Match Type",
                "Match Label",
                "First Player Licence Number",
                "Second Player Licence Number",
                "Set 1 First Player Score",
                "Set 1 Second Player Score",
                "Set 2 First Player Score",
                "Set 2 Second Player Score",
                "Set 3 First Player Score",
                "Set 3 Second Player Score",
                "Set 4 First Player Score",
                "Set 4 Second Player Score",
                "Set 5 First Player Score",
                "Set 5 Second Player Score",
            ]
        )
        writer.writerows(rows)


# liste tous les matchs du tournoi et renvoie une liste de lignes pour le fichier csv
def all_matches_as_csv_rows(tournament):
    rows = []
    for bracket in tournament.brackets:
        matches = bracket.matches.copy()
        for pool in bracket.pools:
            matches.extend(pool.matches)
        for match in matches:
            if match.is_played():
                rows.append(match_result_as_csv_row(bracket, match))
    return rows


# fonction qui renvoi ce qu'il faut mettre dans le fichier pour qu'il ai un format csv correct pour le resultats d'un match
def match_result_as_csv_row(bracket, match):
    row = [
        bracket.type.value,
        match.type.name,
        match.id,
        match.players[0].licence_number,
        match.players[1].licence_number,
    ]
    for set_score in match.sets:
        row.extend(set_score)
    # Ajoute des colonnes vides
    for i in range(5 - len(match.sets)):
        row.extend(["", ""])
    return row

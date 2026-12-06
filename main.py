import argparse
from sqlite3 import Error

from data.action_db_tournament import load_tournament


def launch_tui():
    print("Lancement de l'interface (TUI)")


def launch_gui():
    print("Lancement de l'interface (GUI)")


def main():
    parser = argparse.ArgumentParser(description="Gestionnaire de tournoi de tennis de table")
    parser.add_argument(
        "--interface",
        choices=["tui", "gui"],
        default="tui",
        help="Type d'interface à lancer (tui par défaut)",
    )
    args = parser.parse_args()

    try:
        tournament = load_tournament()
    except Error as error:
        raise SystemExit(f"Impossible d'ouvrir la base du tournoi ({error}).") from error

    if args.interface == "tui":
        from interface.textual.tui_textual import TableTennisTournamentManager as TournamentTUI

        TournamentTUI(tournament=tournament).run()
    elif args.interface == "gui":
        from interface.nicegui.gui_nicegui import menu as TournamentGUI

        TournamentGUI(tournament=tournament)


if __name__ in {"__main__", "__mp_main__"}:
    main()

import argparse
import multiprocessing
from sqlite3 import Error

from data.action_db_tournament import load_tournament


def main():
    parser = argparse.ArgumentParser(description="Gestionnaire de tournoi de tennis de table")

    group = parser.add_mutually_exclusive_group()
    group.add_argument("-t", "--tui", action="store_true", help="Lancer l'interface terminal (TUI)")
    group.add_argument("-g", "--gui", action="store_true", help="Lancer l'interface graphique (GUI)")

    parser.add_argument("-d", "--demo", action="store_true", help="Lancer en mode démonstration")

    args = parser.parse_args()

    try:
        tournament = load_tournament()
    except Error as error:
        raise SystemExit(f"Impossible d'ouvrir la base du tournoi ({error}).") from error

    # Default: GUI
    if args.tui:
        from interface.textual.tui_textual import TableTennisTournamentManager as TournamentTUI

        TournamentTUI(tournament=tournament, demo=args.demo).run()
    else:
        from interface.nicegui.gui_nicegui import run as TournamentGUI

        TournamentGUI(tournament=tournament, demo=args.demo)


if __name__ in {"__main__", "__mp_main__"}:
    multiprocessing.freeze_support()
    main()

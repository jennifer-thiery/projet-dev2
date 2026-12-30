from pathlib import Path

from nicegui import app, ui

from domain.enums import BracketType
from domain.tournament import Tournament
from interface.nicegui.components.add_player_form import add_player_form
from interface.nicegui.components.edit_player_form import edit_player_form
from interface.nicegui.pages.bracket_page import bracket_page
from interface.nicegui.pages.home_page import home_page
from interface.nicegui.pages.pool_details import pool_details_page

app.add_static_files("/static", Path(__file__).parent / "static")
ui.add_head_html('<link rel="stylesheet" href="/static/style/main.css">', shared=True)


def run(tournament: Tournament, demo: bool = False):
    @ui.page("/players/edit/{licence_number}")
    def edit_player(licence_number):
        edit_player_form(licence_number, tournament)

    @ui.page("/players/new")
    def new_player():
        add_player_form(tournament)

    @ui.page("/{bracket_type}/pool-{pool_id}")
    def pool_details(bracket_type, pool_id):
        bracket = tournament.brackets[BracketType.index_from_name(bracket_type.upper())]
        pool_details_page(bracket.pools[(int(pool_id) - 1)], bracket.type)

    @ui.page("/")
    def index():
        ui.navigate.to("/tournament")

    @ui.page("/{_:path}")
    def interface():
        links = {}
        active = {"path": "/"}

        @ui.refreshable
        def bracket_links():
            disabled = all(len(b.players) == 0 for b in tournament.brackets)
            with ui.column().classes("w-full gap-4"):
                for bracket in tournament.brackets:
                    path = f"/{bracket.type.name.lower()}"
                    with ui.element("div").classes("w-full") as container:
                        link = ui.link(str(bracket.type.value), path).classes("nav-link")
                        if disabled:
                            container.classes("disabled-nav-container")
                            link.classes("disabled-nav-link")
                            ui.tooltip("Générez d'abord les tableaux et les poules").classes(
                                "bg-[var(--color-background)]"
                            )
                    links[path] = link

        # Sidebar
        with ui.left_drawer(value=True).classes("nav-sidebar").props("breakpoint=0"):
            with ui.column().classes("h-full w-full gap-0"):
                ui.label(tournament.name).classes("text-lg font-bold text-center")
                ui.separator().classes("nav-separator")

                ui.label("Tableaux").classes("text-sm text-[var(--color-muted-foreground)] font-bold uppercase mb-2")
                bracket_links()

                ui.space()
                ui.separator().classes("nav-separator")

                links["/"] = ui.link("Accueil", "/tournament").classes("nav-link")

        def change_page(active_path, page, *args):
            active["path"] = active_path
            for key, link in links.items():
                if key == active_path:
                    link.classes(add="active-nav-link")
                else:
                    link.classes(remove="active-nav-link")
            page(*args)

        routes = {"/": lambda: change_page("/", home_page, tournament, demo)}
        for bracket in tournament.brackets:
            path = f"/{bracket.type.name.lower()}"
            routes[path] = lambda p=path, i=bracket.type.index: change_page(p, bracket_page, tournament.brackets[i])

        list_tab = ["/tournament", "/players"]
        if demo:
            list_tab.append("/demo")
        for path in list_tab:
            routes[path] = lambda p=path: change_page("/", home_page, tournament, demo, p, bracket_links.refresh)

        with ui.column().classes("w-full min-h-screen bg-[var(--color-surface)]"):
            ui.sub_pages(routes).classes("w-full")

    ui.run(dark=True, native=True, reload=False, title=tournament.name)  # Remove reload because too much bugs

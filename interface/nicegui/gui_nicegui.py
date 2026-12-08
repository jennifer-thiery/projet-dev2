from pathlib import Path

from nicegui import app, ui

from domain.tournament import Tournament
from interface.nicegui.pages.bracket_page import bracket_page
from interface.nicegui.pages.home_page import home_page

# from interface.nicegui.player.edit_player_forms import edit_player_form
# from interface.nicegui.player.new_player import new_player_form
# from interface.nicegui.player.player_forms import player_forms
# from interface.nicegui.tournament.tournament import tournament_form


app.add_static_files("/static", Path(__file__).parent / "static")
ui.add_head_html('<link rel="stylesheet" href="/static/style/main.css">', shared=True)


def run(tournament: Tournament):
    @ui.page("/{_:path}")
    def app():
        links = {}

        # Sidebar
        with ui.left_drawer(value=True).classes("nav-sidebar"):
            ui.label(tournament.name)

            for bracket in tournament.brackets:
                path = f"/{bracket.type.name.lower()}"
                links[path] = ui.link(str(bracket.type.value), path).classes("nav-link")

            links["/"] = ui.link("Accueil", "/").classes("nav-link")

        def change_page(active_path, page, *args):
            for key, link in links.items():
                if key == active_path:
                    link.classes(add="active-nav-link")
                else:
                    link.classes(remove="active-nav-link")
            page(*args)

        routes = {"/": lambda: change_page("/", home_page)}
        for bracket in tournament.brackets:
            path = f"/{bracket.type.name.lower()}"
            routes[path] = lambda p=path, b=bracket: change_page(p, bracket_page, b)

        with ui.column().classes("w-full min-h-screen bg-[var(--color-surface)]"):
            ui.sub_pages(routes)

    ui.run(root=app, dark=True)

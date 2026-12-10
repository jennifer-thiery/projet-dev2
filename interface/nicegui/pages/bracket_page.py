from nicegui import ui

from domain.bracket import Bracket
from interface.nicegui.tabs.final_phase_tab import final_phase_tab
from interface.nicegui.tabs.pools_tab import pools_tab


def bracket_page(bracket: Bracket):
    with ui.column().classes("w-full gap-0"):
        with ui.tabs().classes("nav-tabs w-full") as tabs:
            pools = ui.tab("Poules").classes("nav-tab")
            final_phase = ui.tab("Phase finale").classes("nav-tab")

        with ui.tab_panels(tabs, value=pools, animated=False).classes("nav-tab-panels w-full"):
            with ui.tab_panel(pools):
                pools_tab(bracket)
            with ui.tab_panel(final_phase):
                final_phase_tab(bracket)

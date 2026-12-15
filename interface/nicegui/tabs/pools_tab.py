from nicegui import ui

from domain.bracket import Bracket


def on_pool_click(pool, bracket):
    ui.navigate.to(f"/{bracket.type.name.lower()}/pool-{pool.id}")


def pools_tab(bracket: Bracket):
    ui.label(f"Tableau des {bracket.type} : Poules").classes("tab-title")

    with ui.grid(columns=5).classes("w-full gap-8 justify-center"):
        for pool in bracket.pools:
            card = (
                ui.card()
                .props("flat")
                .classes(
                    "w-full p-0 gap-0 items-stretch border border-[var(--color-border)] rounded-[var(--radius-md)] bg-[var(--color-surface)] overflow-hidden cursor-pointer"
                )
            )
            card.on("click", lambda pool=pool, bracket=bracket: on_pool_click(pool, bracket))

            with card:
                ui.label(f"Poule {pool.id}").classes(
                    "w-full py-[var(--space-md)] border-b border-[var(--color-border)] bg-[var(--color-background)] text-base text-[var(--color-foreground)] font-semibold text-center"
                )

                for ranking, (player, *_) in enumerate(pool.ranking()):
                    if ranking > 0:
                        ui.separator().classes("w-3/4 self-center bg-[var(--color-border)]")
                    ui.label(f"{player.firstname} {player.lastname}").classes(
                        "w-full p-[var(--space-md)] text-sm text-[var(--color-foreground)] font-semibold text-center"
                    )

from __future__ import annotations

try:
    from aqt import gui_hooks, mw
except Exception:  # import-safe outside Anki, per the add-on template
    gui_hooks = mw = None

if mw is not None:
    from anki.decks import DeckId
    from aqt.operations import QueryOp
    from aqt.operations.deck import add_deck_dialog
    from aqt.qt import QAction

    def add_create_subdeck_item(menu, did: int) -> None:
        action = QAction("Create subdeck…", menu)

        def on_triggered() -> None:
            # Fetch the clicked deck's name in the background, then open a create-deck dialog
            def got_parent_name(parent_name: str) -> None:
                # Pre-fill with the hierarchical separator, so user only types the child name
                if op := add_deck_dialog(parent=mw, default_text=f"{parent_name}::"):
                    op.run_in_background()

            QueryOp(
                parent=mw,
                op=lambda col: col.decks.name(DeckId(did)),
                success=got_parent_name,
            ).run_in_background()

        action.triggered.connect(on_triggered)
        menu.addAction(action)

    gui_hooks.deck_browser_will_show_options_menu.append(add_create_subdeck_item)

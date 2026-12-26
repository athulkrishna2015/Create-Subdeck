"""In-memory stand-ins for ``aqt``/``anki`` so tests run without Anki."""

from __future__ import annotations

import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_FLAG = "_create_subdeck_stubs_installed"


class FakeHook(list):
    pass


class FakeTriggered:
    def __init__(self):
        self.callbacks = []

    def connect(self, callback):
        self.callbacks.append(callback)


class FakeAction:
    def __init__(self, text, parent=None):
        self.text = text
        self.parent = parent
        self.triggered = FakeTriggered()


class FakeMenu:
    def __init__(self):
        self.actions = []

    def addAction(self, action):
        self.actions.append(action)


class FakeQueryOp:
    def __init__(self, parent=None, op=None, success=None):
        self.parent = parent
        self.op = op
        self.success = success
        self.ran = False

    def run_in_background(self):
        self.ran = True


def install():
    if sys.modules.get(_FLAG):
        return sys.modules["aqt"]._fake_mw

    mw = types.SimpleNamespace(col=None)

    aqt = types.ModuleType("aqt")
    aqt.mw = mw
    aqt._fake_mw = mw

    gui_hooks = types.ModuleType("aqt.gui_hooks")
    gui_hooks.deck_browser_will_show_options_menu = FakeHook()
    aqt.gui_hooks = gui_hooks

    operations = types.ModuleType("aqt.operations")
    operations.QueryOp = FakeQueryOp
    deck_ops = types.ModuleType("aqt.operations.deck")
    deck_ops.add_deck_dialog = lambda parent=None, default_text="": None
    operations.deck = deck_ops

    qt = types.ModuleType("aqt.qt")
    qt.QAction = FakeAction

    aqt.qt = qt
    aqt.operations = operations

    decks = types.ModuleType("anki.decks")
    decks.DeckId = int
    anki = types.ModuleType("anki")
    anki.decks = decks

    sys.modules.update({
        "aqt": aqt,
        "aqt.gui_hooks": gui_hooks,
        "aqt.operations": operations,
        "aqt.operations.deck": deck_ops,
        "aqt.qt": qt,
        "anki": anki,
        "anki.decks": decks,
    })
    sys.modules[_FLAG] = True
    return mw

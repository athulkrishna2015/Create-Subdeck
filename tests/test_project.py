"""Tests for the manifest/package shape (issue #1) and hook registration."""

from __future__ import annotations

import importlib.util
import json
import sys
import unittest
import zipfile
from pathlib import Path

import anki_stubs

ROOT = anki_stubs.ROOT
anki_stubs.install()


def load_addon():
    source = ROOT / "addon" / "__init__.py"
    spec = importlib.util.spec_from_file_location("create_subdeck_under_test", source)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class TestManifest(unittest.TestCase):
    def test_manifest_matches_version_file(self):
        manifest = json.loads((ROOT / "addon" / "manifest.json").read_text(encoding="utf-8"))
        version = (ROOT / "addon" / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(manifest["name"], "Create Subdeck")
        self.assertEqual(manifest["package"], "create_subdeck")
        self.assertEqual(manifest["version"], version)
        self.assertEqual(manifest["human_version"], version)


class TestPackageShape(unittest.TestCase):
    def test_package_has_manifest_at_root_and_no_meta(self):
        import make_ankiaddon as packaging

        manifest_path = ROOT / "addon" / "manifest.json"
        version_path = ROOT / "addon" / "VERSION"
        original_manifest = manifest_path.read_text(encoding="utf-8")
        original_version = version_path.read_text(encoding="utf-8")
        try:
            self.assertEqual(packaging.create_ankiaddon("0.0.0"), 0)
            packages = list(ROOT.glob("create_subdeck_v0.0.0_*.ankiaddon"))
            self.assertEqual(len(packages), 1)
            names = set(zipfile.ZipFile(packages[0]).namelist())
            self.assertIn("__init__.py", names)
            self.assertIn("manifest.json", names)
            self.assertIn("config.json", names)
            self.assertNotIn("meta.json", names)
        finally:
            for package in ROOT.glob("create_subdeck_v0.0.0_*.ankiaddon"):
                package.unlink()
            manifest_path.write_text(original_manifest, encoding="utf-8")
            version_path.write_text(original_version, encoding="utf-8")


class TestHookRegistration(unittest.TestCase):
    def test_hook_registers_and_adds_menu_action(self):
        module = load_addon()
        hooks = sys.modules["aqt.gui_hooks"].deck_browser_will_show_options_menu
        self.assertIn(module.add_create_subdeck_item, hooks)

        menu = anki_stubs.FakeMenu()
        module.add_create_subdeck_item(menu, did=1)
        self.assertEqual(len(menu.actions), 1)
        self.assertEqual(menu.actions[0].text, "Create subdeck…")
        self.assertEqual(len(menu.actions[0].triggered.callbacks), 1)


if __name__ == "__main__":
    unittest.main()

# Changelog

## 1.0.1

- Fix "Invalid add-on manifest" on install (#1): ship a valid
  `addon/manifest.json` at the package root (plus `VERSION`/`config.json`),
  build `.ankiaddon` packages with `make_ankiaddon.py`, and stop shipping
  `meta.json`. Packages are now built by the template release workflow and
  uploaded to the AnkiWeb listing (664275950).

## 1.0

- Initial release.

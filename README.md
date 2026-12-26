# [Create Subdeck (Gear Menu) — Anki Add-on](https://github.com/athulkrishna2015/Create-Subdeck)

Adds a **Create subdeck…** item to the cogwheel (gear) menu on Anki’s *Decks* screen, so a subdeck can be created quickly from the deck selector.

## What it does

- Adds a new menu item: `Create subdeck…`
- When clicked on a deck, opens Anki’s built-in “create deck” dialog
- Prefills the deck name as `ParentDeck::` so only the child name needs to be typed

## Install

### From AnkiWeb (recommended)
Install code **664275950** from <https://ankiweb.net/shared/info/664275950>, or in Anki go to **Tools → Add-ons → Get Add-ons…** and paste the code.

### From a `.ankiaddon` file
Download the `.ankiaddon` from the [latest release](https://github.com/athulkrishna2015/Create-Subdeck/releases/latest), then in Anki go to **Tools → Add-ons → Install from file…** and select it.

### From source (development)
1. Download (or clone) this add-on.
2. Place the `addon/` folder (containing `__init__.py` and `manifest.json`) into Anki’s add-ons directory:
   - Open Anki → Tools → Add-ons → View Files
   - Copy the `addon/` folder into that location
3. Restart Anki.

## How to use

1. Open Anki and go to the **Decks** screen.
2. Find the deck that should be the parent deck.
3. Click the deck’s **gear (cogwheel)** button.
4. Click **Create subdeck…**
5. In the dialog, type the subdeck name after the prefilled `Parent::` prefix, then confirm.

Example:
- Prefilled: `Physics::`
- Type: `Quantum Mechanics`
- Resulting deck: `Physics::Quantum Mechanics`

<img width="191" height="200" alt="image" src="https://github.com/user-attachments/assets/d1c2e09d-8864-4dd0-8604-7c55c501087f" />

## Notes

- This add-on does not bypass Anki’s normal deck creation workflow; it uses the standard deck creation dialog.
- The add-on only adds a convenience shortcut to create hierarchical subdecks.

## Support

If you find this add-on useful, please consider supporting its development:

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/D1D01W6NQT)

## License

MIT 

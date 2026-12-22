# The Clockmaker's Vault — Escape Room

[![make.fun · best-escape-room-game-20261221-1600](https://make.fun/badge/best-escape-room-game-20261221-1600.svg)](https://make.fun/bounty/best-escape-room-game-20261221-1600?utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600)
[![rank](https://make.fun/badge/best-escape-room-game-20261221-1600/JayZhu02/makefun-escape-room-clockmaker/rank.svg)](https://make.fun/bounty/best-escape-room-game-20261221-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600)
[![reward](https://make.fun/badge/best-escape-room-game-20261221-1600/JayZhu02/makefun-escape-room-clockmaker/reward.svg)](https://make.fun/bounty/best-escape-room-game-20261221-1600?utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600)

Entry for the make.fun bounty **Make the best escape room game**:
https://make.fun/bounty/best-escape-room-game-20261221-1600

One room, three locks. Locked in clockmaker Elias Vane's workshop at midnight,
every clock stopped at **10:08** — the clue hidden in plain sight.

- 🔢 **Keypad safe** — four digits from the stopped clock
- ⚙ **Dial cabinet** — "Seven peaks, one moon", and the note knows the rest
- ⛓ **Chained steel door** — find what cuts chains

Plus: inventory with select-and-use items, desk drawer, workshop note,
painting and bookshelf clues, timer, hints (H), star rating, synthesized
sounds, keyboard + mouse. Fully offline, no network requests.

## Play

Open `game/index.html` in a desktop browser. Click objects to examine them;
select an inventory item, then click where to use it. Keypad accepts keyboard
digits; `Esc` closes panels.

## Build dossier

```sh
node main.ts   # Node 22+; writes out/dossier.json, copies game/ + screenshots/
node test.mjs  # local logic autotest (6 checks)
```

## Screenshots

![Room](screenshots/1-room.png)
![Keypad safe](screenshots/2-keypad-safe.png)
![Dial cabinet](screenshots/3-dial-cabinet.png)
![Escaped](screenshots/4-escaped.png)

MIT licensed. Original game, art, sounds and names.

## Code layout

- `game/index.html` — room scene (SVG), panels, boot wiring
- `game/css/room.css` — room, panels, inventory, animation
- `game/js/state.js` — shared state, message line, panels, lock counter
- `game/js/audio.js` — synthesized sound effects (WebAudio, no audio files)
- `game/js/inventory.js` — inventory slots, select-and-use items
- `game/js/puzzles.js` — the three locks, room actions, win screen
- `game/js/hints.js` — progressive hints, sound toggle

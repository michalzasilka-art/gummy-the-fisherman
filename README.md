# Gummy the Fisherman

A fishing party game for learning English. Players take turns filling the gap in a sentence: right answers reel the fish in, wrong ones let it pull Gummy towards the water. After every round each player gets one try at the **catch bar**: tap **CATCH!** while the fish swims through the net. Better answers make the net wider. At the end the fish go on the scale, and the most points wins.

- Modes: Solo, Team and 6 players, plus Phone mode (players answer on their phones).
- Three places, each with its own fish, junk and catch bar art: Glimmerwater Lake, Frostfall Lake and Sapphire Sea.
- A Fish Index of every fish you have caught.

**Play it:** https://www.fugio.co/fish/

**Version: v23** (25 Nov 2026, the phone version plays the English chosen in the Student library). The version counts only changes to Gummy, not to the rest of fugio.co. See [CHANGELOG.md](CHANGELOG.md).

This repository is a snapshot of the live Production files on fugio.co. The live site is still deployed from the fugio-site folder with the Vercel CLI, not from this repository.

## Get the whole game

This repository holds **everything** for Gummy the Fisherman: the game itself (the big-screen version and the phone version) with all its pictures, sounds and videos, plus the art sources (backgrounds, every fish, lobby icons, menu/map/UI, the phone remake art, content lists, references), screenshots, gameplay and cutscene videos and the game-mechanics document. The big binary files (`Art/`, `Videos/`, `Screenshots/`) are stored with **Git LFS**, so install it once before cloning:

```bash
git lfs install
git clone https://github.com/michalzasilka-art/gummy-the-fisherman.git
```

(Without Git LFS the clone still runs the game; only the files in `Art/`, `Videos/` and `Screenshots/` arrive as small pointer files. `git lfs pull` fetches them later.) The **Download ZIP** button on GitHub includes the LFS files too.

## Play it

- **Mac:** double-click `Start game (Mac).command` (if macOS blocks it: right-click → Open → Open).
- **Windows:** double-click `Start game (Windows).bat` (uses Python if installed, otherwise PowerShell, which is built in).

The browser opens the big-screen game at http://localhost:8091/gummy-fisherman-copy/ (the phone version is at /gummy-fisherman-mobile/). Keep the black window open while you play. The fonts and three small libraries (PeerJS, qrcode-generator, jsPDF) come from CDNs, and the online Fish Index (`/api/gummy`) only works on the live site; the game carries on without it.

## What is here

| Path | What it is |
| --- | --- |
| `gummy-fisherman-copy/index.html` | The whole game: one hand-written HTML file, no build step |
| `gummy-fisherman-copy/packages.js` | The question packages (made by `tools/build-packages.js`, don't edit by hand) |
| `gummy-fisherman-copy/art/` | Backgrounds, UI and catch bar art (`art/catchbar/` = per-place bar, net, posts, fish, button ring and corner ornaments) |
| `gummy-fisherman-copy/fish/` | Fish and junk pictures |
| `gummy-fisherman-copy/video/` | Gummy's reactions, catch clips and the player profile loops |
| `shared/pack-picker.js` | The question package picker shared by the fugio.co games |
| `notes/gummy-the-fisherman/` | The game's notes pages (fugio.co/notes/gummy-the-fisherman/) |
| `api/gummy.js` | The Fish Index API (`/api/gummy`, Vercel Blob). It runs on bitta.net; on fugio.co the call returns 404 and the game keeps the index in the browser |
| `tools/build-packages.js` | Turns the gap-fill content JSON into `packages.js` |
| `Art/` | Art sources: `Backgrounds/`, `Fishes/`, `Lobby Icons/`, `Menu, Map and UI/`, `Phone Remake Art/`, `content/` (content lists), `references/` |
| `Videos/` | An 80-second gameplay recording (1 Dec 2026) and `Cutscenes/` (every cutscene video and its source pictures) |
| `Screenshots/` | Gameplay screenshots (1 Dec 2026) and teaser pictures |
| `Mechanics/GAME-MECHANICS.md` | How the whole game works: steps, rules, scoring, English content, places, fish, controls, code, history |
| `defeatthemonster/art/` | One picture the game loads from the fugio.co site |
| `Start game (Mac).command`, `Start game (Windows).bat`, `serve.ps1`, `index.html` | Start the game on your computer (see Play it) |

## Run it locally

Serve the repository root with any static server and open the game folder:

```bash
npx serve .
```

Then open http://localhost:3000/gummy-fisherman-copy/. For testing, `?dev=<rarity>` (e.g. `?dev=mythical`) forces that fish rarity and `?dev=weigh` jumps straight to the end-of-game scale. The game loads `/shared/pack-picker.js` from the root, so serve the root, not the game folder.

## Rebuild the question packages

```bash
node tools/build-packages.js en-grammar-gap-fill-sample.json gummy-fisherman-copy/packages.js
```

Libraries loaded from CDNs: jsPDF 2.5.1, PeerJS 1.5.4, qrcode-generator 1.4.4, plus Google Fonts (Fredoka, Lilita One, Nunito).

## Phone version
`gummy-fisherman-mobile/` is the solo phone and tablet game at https://www.fugio.co/gummy-fisherman-mobile/ (Foxino fishes; remade on 7 Nov 2026). `client.html` in that folder is the old phone app, still used as the client for Production's Phone mode (`?join=` links).

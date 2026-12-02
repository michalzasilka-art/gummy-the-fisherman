# Gummy the Fisherman – Game Mechanics

The PC / whole-class teacher version ("Production"), as it runs on https://www.fugio.co/fish/.

This document describes the game exactly as the code works today. The source is `index.html` in the game folder. The game file was last changed on 2026-11-15 (version v22). Some numbers in older notes are out of date. When this document and an old note disagree, this document follows the code.

---

## 1. What the game is

**Gummy the Fisherman** (title in the browser: *Gummy "The FisherMan"*) is an English game for a whole class. The players take turns. Each turn shows a sentence with a gap, and the player picks the word that fits. Right answers help Gummy (a pink fisherman) reel in a fish. Wrong answers let the fish pull Gummy toward the water. After the answers in each round, every player gets one try at a small timing game (the **catch bar**). Then Gummy lands the fish. A game has 3 rounds. At the end all the fish go on a scale, and **the player with the most points wins**.

**Who it is for**
- Pupils learning English at the Czech school curriculum levels **A0 (Pre-A1, grades 1–3)**, **A1 (Beginner, grades 3–6)** and **A2 (Elementary, grades 6–9)**.
- It is a **teacher game**: one big shared screen (projector or interactive whiteboard, 16:9 or 4:3). The players come to the board and tap.
- **Players:** 1 to 4 in Team or Solo mode, or 6 in 6p mode (see below). Every player has a character card.

---

## 2. How a game goes, step by step

### 2.1 Loading screen
The game first downloads the pictures and videos it needs (94 files, 6 at a time) and shows a progress bar with the tip "First time download might take longer than usual." After 40 seconds it opens anyway.

### 2.2 Lobby
The lobby shows:
- The **Gummy the Fisherman logo**. Each place has its own logo. The name of the chosen place is under it.
- The tagline: *"Complete the sentence with the right word. Help Gummy land the big one!"*
- A **mini map** in the top right corner, with left/right arrows to switch the place. A tap on the mini map opens the big map ("Where do we fish?"), with a pin for each place.
- **ANSWER TIME** slider: 6 to 25 seconds, default 12 seconds.
- **Team / Solo / 6p** buttons.
- **Package** button: opens the package browser (see section 4).
- **Time per player** switch: when it is on, every player card gets its own time slider (6–25 s).
- The **player cards** ("Ready to fish"). Each card has:
  - a **×** button to make the player sit out (a **+** brings them back; at least one player must play),
  - a **pencil** button to change the character.
- A row with three buttons: **How to play** (icon), **Start fishing**, **Fish index** (icon). The two icons change with the place.

**Player modes**

| Mode | Players | What it means |
|---|---|---|
| Team | up to 4 | One fish per round for the whole team. |
| Solo | up to 4 | Every player catches their own fish every round, from their own answers. |
| 6p | 6 | Team rules with 6 players: Rob and Gummy join as players 5 and 6. |

**Characters (profiles)**
- The 6 default characters are Stella, Foxino, Pix, Ghost, Rob and Gummy. In Team and Solo the first 4 slots are used.
- The pencil opens "Choose a character". A character that another active player already uses is greyed out ("ALREADY PLAYING").
- **+ New character**: type a name (max 14 letters, must be unique) and pick one of the 6 game pictures.
- Every character, also a default one, can be renamed and given another of the 6 pictures. Own characters can be deleted (their fish index is deleted too).

### 2.3 Round card
When the round starts, a card shows the place name, the round name (Sunny Pond, Sunset River, Midnight Ocean, or Bonus Round), dots for the rounds, and a **Start** button.

### 2.4 Questions (the turns)
- Every player answers **2 questions per round**. The order is player 1, 2, 3, 4, then 1, 2, 3, 4 again.
- The active player's card grows wide and shows "PICK THE RIGHT WORD", the sentence with a gap (`?`), and 2 or 3 word buttons. A status line says, for example, *"Stella, you're up! Pick the word that fits."*
- A time bar runs down ("8.4S LEFT"). In the last 3 seconds a wooden tick sounds.
- **Right answer:** the word goes green and fills the gap, a confetti burst comes out of the button, and a chime plays (higher for a longer streak).
- **Wrong answer or time out:** the tapped word goes red, the right word is shown and fills the gap, and a soft low "bwomp" plays. The card keeps a short note: wrong word → right word.
- Each card has 2 dots for the round (green = right, red = wrong).
- The clock stops while a window covers the game.
- A bar at the top of the screen fills with each answer. After **3 right answers in a row** (counted for the whole group), it turns yellow, crackles with lightning and shows "*N* in a row".

### 2.5 Gummy's reactions
Gummy sits in the round picture (on the dock at Glimmerwater Lake, in a boat at Frostfall Lake and Sapphire Sea). He is a video clip laid over the picture:
- **idle:** he waits with the rod;
- **right answer:** he fights the fish and heaves the rod up;
- **wrong answer:** the fish yanks the rod down and pulls him forward;
- **landing the fish:** a big pull while the camera pushes in.
He reacts the same way to each try at the catch bar (hit = fight, miss = dragged). If the browser has no WebGL, a still picture is used instead (at Glimmerwater the rod and his face still move).

### 2.6 The catch bar (after every round)
When all answers of the round are done, every player gets **one try**, one after the other:
- A glass panel shows the player's picture, name and the hint *"Answers 7/10 = a big net. Tap CATCH! on your card when the fish is in it!"*
- A fish swims from side to side along a bar. A **net** sits somewhere on the bar.
- Every player card gets a round **CATCH!** button. Only the current player's button is lit; the others say "Wait…".
- The player taps CATCH! (or presses **Space** or **Enter**) when the fish is inside the net.
- Result: "CAUGHT!", "MISSED!" or "TIME'S UP!". The button changes to "✓ In the net" or "✗ Missed". A hit gives confetti from the fish and the button.
- At the end a short summary: Team / 6p: *"3 of 4 in the net! The team's fish weighs ×1.25"* or *"Nobody caught it… Gummy reels in junk this round."* Solo: *"3 of 4 caught their fish!"*

### 2.7 Landing the fish
Gummy pulls, and the game cuts to the **catch screen**: Gummy holds up the fish on a chain, in a picture that matches the place and time of day.
- Team / 6p: the fish name, its weight, and chips such as "3/4 in the net · weight ×1.25" and "614 pts shared by the 3 in the net" (or "Nobody got it into the net").
- Solo: Gummy holds the round's best catch ("BEST CATCH" and the player's name). Each player card shows that player's own fish; tap it to read about the fish.
- Every player card shows: the round points ("+128 pts", "fish 87 / speed 41"), "✓ In the net" or "✗ Missed the net", right answers (for example 2/2), and average speed.
- A tap anywhere (or the arrow button) goes on to the next round.
- In **6p at Glimmerwater Lake** a short cutscene plays first (the six friends pull the fish out: day, sunset, night). It has a **Skip** button.

### 2.8 End of the game
After round 3 (or after the bonus round, see 3.6):
1. **The Big Weigh-in.** The fish drop onto the scale one after another (Team: one fish per round side by side; Solo: one pile per player). The kilo counter runs up. At the end it shows the total kilos, the total points, and:
   - Team / 6p: a team rank by total kilos: Puddle Paddlers (0 kg), Pond Pals (3), River Rangers (8), Lake Legends (15), Ocean Masters (25), Mythic Anglers (40);
   - Solo: "BIGGEST CATCH: name (kilos)";
   - the record line (best total kilos on this device: "New record!", "First record set!" or "Record: …");
   - the best streak of right answers in a row.
2. **Place cards** (Team and Solo): one card per player, ranked by points ("1. Place" with a trophy), with points and kilos.
3. **6p final photo:** the six friends in a group picture of the place. Each one has a place number and points; the winner gets a crown. A bar shows the winner, places 2 and 3, and the team total. Arrows switch between the weigh-in and the photo.
4. Buttons: **Review answers**, **Play again**, **Back to lineup**.

**Review answers** shows one column per player with Round tabs. Each question shows the sentence, the words (right one green, others red), which one was picked, and "Time ran out" where it applies. **Download** makes an A4 PDF for all players or for one player (right answers, score out of 10 per round, points, mode, and every question round by round).

---

## 3. Rules and scoring in detail

### 3.1 Timers
| What | Value |
|---|---|
| Answer time | slider 6–25 s, default 12 s (or one time per player) |
| Catch bar: time to tap | 10 s, then it counts as a miss |
| Catch bar: wait before the fish swims | 0.2 s (taps before that do not count) |
| Catch bar: pause after each try | 0.5 s; summary 0.9 s |

### 3.2 Speed
`speed = 1 − (seconds used ÷ answer time)`. 1 = instant, 0 = at the last moment. Running out of time counts as a **wrong answer** with speed 0.

### 3.3 Fish weight (kilos)
```
right answer = (0.3 + 0.7 × speed) kg × streak bonus
wrong answer = 0 kg
streak bonus = 1 + 0.25 × (run − 1), up to ×3.5
run          = the player's OWN right answers in a row, counted over the whole game
```
So the 1st right answer in a row is ×1, the 2nd ×1.25, the 3rd ×1.5 … the 11th and later ×3.5. A wrong answer adds nothing and breaks the player's streak.
- **Solo:** a player's fish weighs the kilos of their own answers that round.
- **Team / 6p:** the team's fish weighs the kilos of all players' answers that round, × the net bonus (3.4).
- A fish always weighs at least **0.1 kg**. Junk always weighs **0.10 kg**.

### 3.4 Catch bar
```
round score (out of 10) = each answer is worth 5: 3 for right + up to 2 for speed
net width   = 9 % of the bar + 25 % × (round score ÷ 10)    → 0/10: 9 %, 5/10: 21.5 %, 10/10: 34 %
fish speed  = 1.35 s from end to end (round 1), 1.2 s (round 2), 1.05 s (round 3), 0.95 s (bonus round)
grace       = the middle of the fish may be 1.2 % of the bar outside the net and still count
```
- The hint calls the net "a tiny net" (score 0–2), "a small net" (3–5), "a big net" (6–8) or "a huge net" (9–10).
- The net is in a new random place on every try. The fish starts at the left or the right end.
- A tap stops the fish exactly where it is on screen, and that spot is judged.
- **Solo:** in the net = you get the fish your answers made. Missed = junk.
- **Team / 6p:** the team's fish weight × **(0.5 + hits ÷ players)**. Half the team in the net = ×1, everyone = ×1.5, one of four = ×0.75, one of six = ×0.67. Nobody in the net = junk.

### 3.5 Which fish bites
- Only fish that **live at the chosen place** can bite.
- The game picks at random, with equal chances, from the fish of that place that are **not yet in the Fish Index** on this device. When all fish of the place are caught, any of them can bite again.
- There are **no rarities** in this version: every fish is just a "Fish". The fish's own weight range does not change the kilos you get; the kilos come from the answers.
- **Junk** (one random item of the place, 0.10 kg, 0 points, not in the Fish Index) comes when the player missed the net (Solo) or nobody got it into the net (Team / 6p).

### 3.6 The Gold Fish and the bonus round
- **Team and 6p only** (not Solo). In **round 3 only**, the team's catch has a **70 % chance** to be the **Gold Fish**. Not if the catch is junk.
- The Gold Fish can bite at every place. It is never in the normal random pick.
- Catching it shows **"ONE MORE ROUND!"** and adds a **4th round, the Bonus Round**: a golden picture of the place, the pill says "Bonus round", the fish swims faster on the catch bar (0.95 s), and the questions are taken from the package questions not asked yet in this game.
- At Glimmerwater Lake a special cutscene plays after round 3 (the six friends pull the glowing gold fish out of the night lake), with a Skip button.
- The bonus catch goes on the scale with the other three. The next game has 3 rounds again.

### 3.7 Points and winning
```
fish points  = 100 × kilos of the fish (junk = 0)
speed points = up to 50 for every RIGHT answer (round(50 × speed); wrong answers 0)
round points = fish points + speed points
```
- **Team / 6p:** the team's fish points are shared **equally by the players who got it into the net**. A player who missed gets no fish points that round, only their speed points. (A player's kilos for the place cards are split the same way.)
- **Winner:** the most points over all rounds. If two players have the same points, more kilos wins.
- The round names have multipliers (×1, ×1.5, ×2, bonus ×2.5), but these only change a hidden money value (see 9.4). They do not change kilos or points.

---

## 4. The English content

### 4.1 Question packages
- The questions come from `packages.js`: **196 packages, 9,557 questions**. The same packages are used by other fugio.co games (for example Defeat the Monster).
- They follow the Czech school curriculum, one package per topic:

| Level | Name in the browser | Grades | Packages |
|---|---|---|---|
| A0 | Pre-A1 | 1–3 | 38 |
| A1 | Beginner | 3–6 | 67 |
| A2 | Elementary | 6–9 | 91 |

- 104 packages are **Grammar** (for example "A0-G01 Personal pronouns – I, you, he, she, it", "A2-G03 Present Simple vs Continuous") and 92 are **Vocabulary** (for example "A0-V01 Greetings").
- Most packages have 45 questions (3 groups of 15). A few are bigger.

### 4.2 The question type
The game has one question mode: **Right word into the sentence**. The sentence has a gap, and the player picks the word that fits. Example from the game: *She ___ a big dog → **has** / have / having*.
- In the file a question looks like `I [am|is|are] (be) Tom.` The first word in the brackets is the right one. A hint in round brackets, like *(be)*, can stay in the sentence.
- The game shows the right word and up to 2 wrong ones. Some questions have only one wrong word, so only 2 buttons appear.
- The buttons are not in random places: words of the same kind always take the same place (for example *was* before *were*, *a* before *an*), so players who know the answer do not tap the wrong spot in a hurry.
- In the comparatives topic, about half of the "… than …" sentences become superlatives in each game ("… of all" → *the tallest*), so players must read the sentence.

### 4.3 How a teacher picks the words
- In the lobby, tap **Package**. The package browser opens ("BEFORE YOU FISH"): level tabs (A0 / A1 / A2), Grammar or Vocabulary, the numbered topics, and a search.
- Tick one or more topics (**at most 12**). With several topics, their questions are mixed.
- The choice is saved in the browser for the next game.
- In each game the package's questions are **shuffled and split over the 3 rounds**, so no round gets only the easy or only the long ones. (The How to play text and the round names still say each round is harder, but the code mixes them.)
- **No question repeats in one game.**
- If no package is available, the game falls back to 150 built-in sentences (3 levels of 50).

---

## 5. Places, characters and fish

### 5.1 Places (the map)
All three places are open. The choice is saved in the browser (default: Glimmerwater Lake).

| Place | On the map | Line on the map | Round pictures | Bonus round picture |
|---|---|---|---|---|
| **Glimmerwater Lake** | bottom (old dock) | "The big lake by the old dock" | day, sunset, night at the dock (6p: the six friends on the dock) | golden lake |
| **Frostfall Lake** | top left, under snowy peaks | "High up under the snowy peaks" | day, sunset, night | golden Frostfall |
| **Sapphire Sea** | right, by the beach | "Sandy beach and the open sea" | day, sunset, night | golden Sapphire |

Each place also has its own: lobby background, title logo, catch pictures (Gummy holding the fish), scale picture, 6p final photo, How to play screenshots and colours, lobby icons, character videos, Gummy fishing clips and catch bar look:
- Glimmerwater: wood, rope, leaves and a red-and-white bobber;
- Frostfall: snowy wood, icicles, white rope;
- Sapphire: wood, starfish, shells, hibiscus, golden rope.

The rounds have the same names at every place: **Sunny Pond** (round 1), **Sunset River** (round 2), **Midnight Ocean** (round 3). The 6p pull cutscenes and the Gold Fish cutscene were filmed at Glimmerwater Lake, so they play only there.

### 5.2 Characters
| Slot | Default character | Colour |
|---|---|---|
| 1 | Stella | purple |
| 2 | Foxino | orange |
| 3 | Pix | green |
| 4 | Ghost (called Charlie in Defeat the Rob) | white |
| 5 (6p) | Rob | light blue |
| 6 (6p) | Gummy | pink |

**Gummy** is also the fisherman in every round. The character pictures play as short looping videos everywhere in the game, with a snow version (Frostfall) and a beach version (Sapphire).

### 5.3 Fish
**126 fish** in the Fish Index + **10 junk items**:

| Place | Fish | Junk |
|---|---|---|
| Glimmerwater Lake | 50 (axolotls, koi, perch, pike … and many robot/space fish like Circuit Carp or Mech Sturgeon) | Old Boot, Rusty Tin Can, Soggy Straw Hat, Tangled Fishing Net |
| Frostfall Lake | 40 (Snowflake Smelt, Glacier Sturgeon, Cyber Ice Shark …) | Frozen Mitten, Rusty Ice Skate, Lost Ski Goggles |
| Sapphire Sea | 35 (Chubby Clownfish, Pearl Manta, Mecha Hammerhead …) | Message in a Bottle, Lonely Flip-Flop, Leaky Sand Bucket |
| Every place | 1: the **Gold Fish** (special, see 3.6) | – |

The **Fish Index** (fish icon in the lobby):
- Tabs: All, or one place.
- The fish are grouped by place (the chosen place first, "You are here").
- Each fish shows how many times it was caught and the best weight. It also shows the total number of catches.
- Tap a fish to see Gummy show it off on the hook, with where it lives, whether it can still bite ("Yes, not caught yet" / "No, already caught"), your catches and a short description.
- The index is saved on this device. Each character also keeps its own index (team catches count for every player in the team).

---

## 6. Controls and screen layout

### 6.1 Controls
| Where | Mouse / touch | Keyboard |
|---|---|---|
| Lobby | tap buttons, sliders, pencil, ×/+ | Enter saves a character name |
| Map | tap a pin; × or a tap outside closes | Esc closes |
| Question | tap one of the word buttons | – |
| Catch bar | tap the lit CATCH! button on your own card (it reacts when the finger lands) | Space or Enter |
| Catch screen | tap anywhere or the arrow to go on | – |
| How to play | Back / Next buttons, step numbers | ← → arrows, Enter, Esc |
| During the game | ☰ menu (top left): **Leave** (back to the lobby, the game is lost) and the **sound** on/off button | – |

### 6.2 Game screen
- **Top:** the ☰ menu, the progress bar with the streak, and the round pill ("Round 1" … "Bonus round").
- **Middle:** the round picture with Gummy fishing, and a status line ("Get ready…", "Stella, you're up!").
- **Bottom:** one card per player (picture, name, 2 answer dots). The active player's card is wide and holds the question and the timer.
- The lobby shrinks itself to fit the window so it never scrolls on a big screen.

### 6.3 How to play
A 7-step guide with real screenshots of the chosen place, rings, arrows and lettered notes:
1. Pick a place and a team
2. Pick the right word
3. Reel it in
4. Catch it in the net (a working catch bar to try)
5. Land the fish
6. Most points win
7. Fish of the place (caught fish in colour, the rest as shadows)

---

## 7. Audio and video

### 7.1 Sound
All sound effects are made in the browser (Web Audio), so there are no sound files for them. The effects are:
- the right-answer chime (higher with a longer streak) and the wrong-answer "bwomp";
- the timer tick and the reel clicking;
- the splash and "ta-da" of a catch, the catch bar chime and a coin sound;
- the round card whoosh and bell, and a swoosh when you change place;
- the kilo counter, a thud when fish land on the scale, and a fanfare at the end.

To stop sounds cutting out on projectors and Bluetooth speakers, a very quiet hum (not audible) keeps the speakers awake, and every sound starts a few milliseconds ahead. All sounds go through one limiter. The ♪ button in the game menu mutes everything (saved in the browser). The cutscenes have their own soundtracks (`.m4a`), played through the game's audio so the mute button works.

### 7.2 Videos in `video/`
| Files | Used for |
|---|---|
| `pfp-<name>.mp4`, `pfp-<name>-frost.mp4`, `pfp-<name>-sea.mp4` (+ `.jpg` posters) | the looping character pictures (Stella, Foxino, Pix, Ghost, Rob, Gummy), one set per place |
| `r1-gummy-idle/try/wrong/catch.mp4` | Gummy's fishing reactions at Glimmerwater Lake |
| `frost-gummy-*.mp4`, `sea-gummy-*.mp4` | the same reactions in the boat at Frostfall Lake and Sapphire Sea |
| `six-pull.mp4`, `six-pull2.mp4`, `six-pull3.mp4` (+ `.m4a`, posters) | 6p cutscenes after rounds 1, 2 and 3 (day, sunset, night), Glimmerwater Lake only |
| `gold-pull.mp4` (+ `.m4a`, poster) | the Gold Fish cutscene after round 3 (Team and 6p), Glimmerwater Lake only |
| `lobby-bg*.mp4`, `round1-bg.mp4`, `catch-gummy.mp4` | not used by the current code (older lobby / round 1 backgrounds and a Gummy catch clip) |

The Gummy reaction clips are green-screen videos: the top half of each frame is the picture and the bottom half says how solid each pixel is. A WebGL shader lays them onto the painting.

---

## 8. How to run it

- **Live:** https://www.fugio.co/fish/ (any modern browser; works best full screen on the class board).
- **Offline:** the ZIP includes start scripts for Mac and Windows. See **README.md in the ZIP**.

Open the game through a small web server, not by double-clicking `index.html`: it loads the package browser from `/shared/pack-picker.js` at the site root, and without it the Package button does not open. The start scripts do this.

---

## 9. Technical overview

### 9.1 Files and folders (the game folder `fish/`, source folder `gummy-fisherman-copy/`)
| Path | What it is |
|---|---|
| `index.html` | the whole game: HTML, CSS and JavaScript in one hand-written file (~5,800 lines, no build step) |
| `packages.js` | the question packages (`window.GUMMY_PACKAGES`); built by a script, do not edit by hand |
| `/shared/pack-picker.js` | the package browser shared with other fugio.co games (`window.FugioPacks`), loaded from the site root |
| `art/` | backgrounds, catch pictures, scale, titles, map, hero pictures, `catchbar/` (catch bar art per place), `howto/` (How to play screenshots), `icons/` (lobby icons per place) |
| `fish/` | 136 painted fish and junk pictures (`.webp`) |
| `video/` | the videos in 7.2 |
| `icon-*.png`, `gummy-icon.jpg` | app icons |

The whole folder is about 83 MB (art 27 MB, video 42 MB, fish 13 MB).

### 9.2 Main parts of the code (in `index.html`)
| Part | Names in the code |
|---|---|
| Data: rounds, fish per place, junk, Gold Fish, bonus round | `LEVELS`, `FISH_LAKE`, `FISH_FROST`, `FISH_SEA`, `JUNK`, `GOLD`, `BONUS_LEVEL`, `addBonusLevel()` |
| Places | `LOCATIONS`, `renderLoc()`, `showMap()` |
| Lobby, characters, player modes | `renderLobby()`, `pickChar()`, `charDialog()`, `setPlay()` |
| Packages | `PACKS`, `browsePacks()`, `roundsFor()`, `pickSentence()`, `fillChoices()` |
| Game flow | `startGame()`, `beginLevel()`, `nextTurn()`, `answer()`, `landFish()` |
| Weight and fish | `answerKg()`, `streakMult()`, `catchFish()`, `catchRound()` |
| Catch bar | `MG`, `mgBar()`, `catchBar()`, `netFor()`, `netMult()`, `roundScore()` |
| Points | `PTS`, `fishPts()`, `roundPts()`, `ptsOf()`, `teamShare()`, `kgOf()` |
| Gummy on video | `FIGHT_SETS`, `SCENE_FIGHT`, `GV`, `gvPlay()`, `setTheme()` |
| Screens after the round | `showCatchScene()`, `sixPull()`, `showWeighIn()`, `showSixFinal()`, `placeCards()` |
| Review and PDF | `showReview()`, `downloadAnswers()` |
| Fish Index | `fishIndex`, `recordCatch()`, `syncIndex()`, `showIndex()` |
| Sound | `audio()`, `sfx` |
| How to play | `htSteps()`, `showHow()` |
| Two extra scripts at the end | character pictures → looping videos; the loading screen |

### 9.3 Server and network calls
| Call | What it does | Without it (offline) |
|---|---|---|
| `/api/gummy` (GET, or POST `{catches: [...]}`) | was meant to save the Fish Index to a signed-in account | fugio.co has no such endpoint, so it answers 404 and the Fish Index simply stays in the browser. The same happens offline. |
| Google Fonts (Fredoka, Lilita One, Nunito) | the game's fonts | the browser uses fallback fonts |
| jsPDF 2.5.1 from cdnjs | only for the Review answers PDF | the PDF download fails with "Could not create the PDF (no internet?)" |
| PeerJS 1.5.4 and qrcode-generator 1.4.4 from jsDelivr | only for Phone mode | not used (see 9.4) |

Everything else (pictures, videos, questions) is in the game folder.

**Saved in the browser (`localStorage`):** the Fish Index (`gummyIndex`, `gummyCharIndex`, `gummyIndexPending`), the lineup and settings (`gummyLobby`), the place (`gummyLocation`), the packages (`gummyPacks`), own characters and new names / pictures (`gummyChars`, `gummyCharNames`, `gummyCharPics`), mute (`gummyMuted`), the kilo record (`gummyBestKg`) and a round counter (`gummyStats`).

### 9.4 Code that is present but switched off
- **Phone mode** (players join with a QR code and answer on their phones) and **Developer mode** ("Finish with false / correct answers" buttons) are still in the code, but their switches were in a Settings panel that is no longer in the lobby.
- **Money, rarities, Tackle shop (rods, baits) and achievements** come from an older version. A hidden dollar value is still calculated for each catch: `100 × (1 + 0.5 × size) × round multiplier × (0.75 + 0.5 × share of right answers)`. It is saved, but the money button is hidden.
- A wooden **leaderboard sign** screen (`showBoard`) exists but is not opened anywhere.
- Test helper: adding `?dev=weigh` to the address jumps straight to a test weigh-in. With `?dev`, catches are not saved to the Fish Index.

---

## 10. Short version history

| Date | Milestone |
|---|---|
| 2026-10-12 | Download ZIPs made (Production v2). |
| 2026-10-15 | Production-ready for school testing; the app was renamed. |
| 2026-10-17 | Overnight test: 25 games, no crashes; bugs listed (scoring, ties, typos). |
| 2026-10-19 | The game reduced to a single fill-in-the-gap mode. |
| 2026-10-20 | No question repeats within one game. |
| 2026-10-24 | Gold Fish + bonus round + its cutscene; character profiles back; right/wrong sounds no longer cut out; map with 3 places (only Glimmerwater open). |
| 2026-10-27 | Frostfall Lake and Sapphire Sea opened, with their own round pictures. |
| 2026-10-28 | New full-size round backgrounds for all 3 places, preloaded on the loading screen. |
| 2026-10-31 | New Gummy icon in the fugio.co menu; the Test and Phone versions left the menu. |
| 2026-11-06 | **v18:** the catch bar minigame and the points system; catch bar art per place; GitHub repo started (private, `gummy-the-fisherman`). |
| by 2026-11-07 | Every place has its own fish and junk (50 / 40 / 35). |
| 2026-11-13 | **v20:** painted lobby icons per place; a faster catch bar (shorter pauses). **v21:** the fish stops exactly where it is when you tap CATCH!; confetti from the fish and the button. |
| 2026-11-15 | **v22:** fix: the CATCH! button no longer jumps after a tap. Last change to the PC game file. |

Version numbers count only Gummy changes. v1–v18 were one number per day Production was published. From v19, every Gummy publish gets the next number, a git tag and a release.

Note: the separate **phone version** (fugio.co/gummy-fisherman-mobile, a solo student game with Foxino as the fisherman, remade on 2026-11-07) is a different game and is not described here.

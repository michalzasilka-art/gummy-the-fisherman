#!/usr/bin/env python3
# Writes the question packages into the Obsidian vault, linked together:
#   fugio.co/AI Games/Question Packages/Question Packages.md          hub: curriculum, how they're chosen and made, all topics
#   fugio.co/AI Games/Question Packages/<lv>/<lv> Packages.md          one per level: its topics as links
#   fugio.co/AI Games/Question Packages/<lv>/<lv> <G|V><nn> <title>.md  one per package: every question, prev/next links
# usage: python3 vault_notes.py   (run after build.py; it rewrites only these notes)
import json, os, re, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
AG = '/Users/kroupek/Documents/Obsidian Vault/fugio.co/AI Games'
ROOT = f'{AG}/Question Packages'
LINK = 'fugio.co/AI Games/Question Packages'
js = open(os.path.join(HERE, '../../../fugio-site/gummy-fisherman-copy/packages.js'), encoding='utf-8').read()
packs = json.loads(js[js.index('= [') + 2:js.rindex(']') + 1])
LV = {'A0': ('Pre-A1', 'complete beginners · roughly grades 1–3'), 'A1': ('Beginner', 'roughly grades 3–6'), 'A2': ('Elementary', 'roughly grades 6–9')}
GAMES = '[[Gummy the Fisherman]] · [[Defeat the Rob|Defeat the Monster]]'

num = lambda p: (f'{int(p["n"]):02d}+') if p['n'] % 1 else f'{int(p["n"]):02d}'
def fname(p):
    t = re.sub(r'[\\/:*?"<>|#^\[\]]', '-', p['title']).replace(' - ', ' – ')
    return f'{p["level"]} {p["kind"][0]}{num(p)} {t}'
def md(q):
    m = re.search(r'\[([^\]]+)\]', q); opts = m.group(1).split('|')
    return q[:m.start()] + '**' + opts[0] + '**' + ''.join(' ~~' + o + '~~' for o in opts[1:]) + q[m.end():]
link = lambda p, txt=None: f'[[{LINK}/{p["level"]}/{fname(p)}|{txt or p["title"]}]]'

if os.path.isdir(ROOT): shutil.rmtree(ROOT)
for lv in LV: os.makedirs(f'{ROOT}/{lv}')
order = packs  # already in curriculum order (level, Grammar before Vocabulary, number)

for i, p in enumerate(order):
    same = [x for x in order if x['level'] == p['level']]
    k = same.index(p); prev = same[k - 1] if k else None; nxt = same[k + 1] if k + 1 < len(same) else None
    nav = ' · '.join(x for x in [f'← {link(prev)}' if prev else '', f'[[{LINK}/{p["level"]}/{p["level"]} Packages|{p["level"]} topics]]', f'{link(nxt)} →' if nxt else ''] if x)
    foxino = p.get('source') == 'Foxino'
    lines = [
        '---', f'tags: [question-package, {p["level"].lower()}, {p["kind"].lower()}]', f'level: {p["level"]}', f'kind: {p["kind"]}',
        f'number: {num(p).lstrip("0") or "0"}', f'topic: "{p["title"]}"', f'example: "{p["subtitle"]}"', f'questions: {p["count"]}',
        f'package_id: {p["id"]}', f'source: {"Foxino" if foxino else "curriculum 2026-10-31"}', '---',
        f'# {p["level"]} · {p["kind"]} {num(p).lstrip("0")} · {p["title"]}', '',
        nav, '', f'> **Example:** {p["subtitle"]}  ', f'> **{p["count"]} questions** · used in {GAMES} · overview: [[{LINK}/Question Packages|Question Packages]]', '',
        ("Foxino's own package, kept with its larger question set." if foxino else
         'Questions 1–15 are easy (round 1 in Defeat the Monster), 16–30 medium (round 2), 31–45 harder (round 3). Gummy mixes them over its rounds.'),
        'The right answer is **bold**; the wrong choices are ~~struck through~~. A word in brackets is the hint the game shows.', '']
    names = ['Easy', 'Medium', 'Harder'] if not foxino else ['Round 1', 'Round 2', 'Round 3']
    n0 = 0
    for r, qs in enumerate(p['rounds']):
        lines.append(f'## {names[r]} ({len(qs)})')
        lines += [f'{n0 + j + 1}. {md(q)}' for j, q in enumerate(qs)]
        n0 += len(qs); lines.append('')
    open(f'{ROOT}/{p["level"]}/{fname(p)}.md', 'w', encoding='utf-8').write('\n'.join(lines))

for lv, (name, sub) in LV.items():
    ps = [x for x in order if x['level'] == lv]
    out = ['---', f'tags: [question-package, {lv.lower()}]', '---', f'# {lv} Packages · {name}', '',
           f'Back to [[{LINK}/Question Packages|Question Packages]] · {sub} · {len(ps)} packages, {sum(x["count"] for x in ps):,} questions', '']
    for kind in ['Grammar', 'Vocabulary']:
        ks = [x for x in ps if x['kind'] == kind]
        out += [f'## {kind} ({len(ks)})', '', '| # | Topic | Example | Questions |', '|---|---|---|---|']
        out += [f'| {num(x).lstrip("0")} | {link(x)} | {x["subtitle"]} | {x["count"]} |' for x in ks]
        out.append('')
    open(f'{ROOT}/{lv}/{lv} Packages.md', 'w', encoding='utf-8').write('\n'.join(out))

total = sum(p['count'] for p in packs)
rows = []
for lv in LV:
    for kind in ['Grammar', 'Vocabulary']:
        ps = [x for x in packs if x['level'] == lv and x['kind'] == kind]
        rows.append(f'| [[{LINK}/{lv}/{lv} Packages|{lv}]] | {kind} | {len(ps)} | {sum(x["count"] for x in ps):,} |')
hub = f'''---
tags: [question-package, gummy, defeat-the-rob, foxino]
updated: 2026-10-31
---
# Question Packages

Used by {GAMES} · Part of [[Foxino]] · [[AI Games]]

The English questions for both games follow the **Czech school curriculum, A0–A2** (the topic list from 2026-10-31). There is **one package for every grammar and vocabulary topic**: **{len(packs)} packages, {total:,} questions**.

Every question is a sentence with one gap: the player picks the word that fits from the right answer and 1–2 wrong ones. A hint in brackets, like `(sleep)`, gives the base verb when the gap is a verb form.

## Levels
| Level | Kind | Packages | Questions |
|---|---|---|---|
{chr(10).join(rows)}

- [[{LINK}/A0/A0 Packages|A0 · Pre-A1]]: complete beginners, roughly grades 1–3
- [[{LINK}/A1/A1 Packages|A1 · Beginner]]: roughly grades 3–6
- [[{LINK}/A2/A2 Packages|A2 · Elementary]]: roughly grades 6–9

## Choosing packages in the games
- The **Package** button (Gummy lobby) or the **QUESTIONS** card next to Start game (Defeat the Monster) opens the package browser, styled like the game.
- It has level tabs (A0 / A1 / A2), Grammar / Vocabulary, the numbered topics and a search over all topics.
- **Several packages can be ticked (up to 12).** The game mixes their questions. The choice is remembered in the browser.
- **Defeat the Monster:** round 1 asks the easy questions of the chosen packages, round 2 the medium ones and round 3 the harder ones. Nothing repeats until everything has been asked.
- **Gummy:** mixes the questions over its 3 rounds. The golden bonus round takes sentences that haven't been asked yet.
- [[Hop Rush]] uses all the packages too (pixel-style browser); the further a player is along the road, the harder the third they get.
- [[Odyssey]] uses them too (paper-style browser): adventures 1–2 ask the easy third, 3–4 the middle, 5–6 the hardest.
- [[Star Hoppers]] and [[Tug of Words]] still use Foxino's first 5 packages.

## How they were made (2026-10-31)
- **Writing:** 11 writers wrote the 191 new topics from one guide. The rules:
  - exactly one right answer, written first;
  - 45 questions, from easy to hard;
  - the right level, British English, child-friendly;
  - the Foxino characters as in [[Foxino/Character Creation Rules|Character Creation Rules]] (Pix is a girl elf).
- **Second check:** an independent reviewer tried every wrong option in its gap. About 130 questions were fixed that way, about 60 words that were too hard for A2 were replaced, and the character facts were corrected.
- **Kept from Foxino:** four topics keep Foxino's own, larger sets:
  - A0 Articles (160)
  - A1 Present simple questions (310)
  - A1 Comparatives (172)
  - A2 Past continuous (160)
- **Extra package:** Foxino's "Connecting words – because / so" (160) is an extra A2 grammar package after topic 46.
- **Worth a teacher's look:** will vs going to (A2 G14), in/on/under (A0 G14), classroom instructions (A0 V08), the harder sums in A0 V02, and British-only words (terraced house, detention).

## Files
- Source: `Claude Folder/Foxino/Gummy the Fisherman/content/curriculum/`:
  - `topics.json`
  - one JSON per topic
  - `WRITING-GUIDE.md`, `validate.py`, `build.py`, and `vault_notes.py` (writes these notes)
- `build.py` writes `gummy-fisherman-copy/packages.js`, `defeatthemonster/assets/packages.js`, `hop-rush/packages.js` and `odyssey/packages.js`. The package browser is `fugio-site/shared/pack-picker.js`.
'''
open(f'{ROOT}/Question Packages.md', 'w', encoding='utf-8').write(hub)
print('written:', len(packs), 'package notes + 3 level notes + hub')

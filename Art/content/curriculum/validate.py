#!/usr/bin/env python3
# Checks curriculum topic files (one JSON per topic) for the Gummy / Defeat the Monster gap-fill packages.
# usage: python3 validate.py <file.json> [more files…]     (prints OK or every problem found)
#
# File format:
# {"level": "A0", "kind": "Grammar" | "Vocabulary", "n": 6, "title": "Articles – a/an", "example": "a cat, an apple",
#  "questions": ["It is [a|an] cat.", "She [plays|play|playing] (play) tennis.", …]}   ← 45 questions
# Each question has exactly ONE gap: [right|wrong1|wrong2]. The first option is the right one.
import json, re, sys

GAP = re.compile(r'\[([^\[\]]+)\]')
LIMIT = {'A0': 10, 'A1': 14, 'A2': 18}  # most words a sentence may have (a dialogue counts both parts)

def check(path):
    errs = []
    try:
        d = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        return [f'not valid JSON: {e}']
    for k in ['level', 'kind', 'n', 'title', 'example', 'questions']:
        if k not in d: errs.append(f'missing "{k}"')
    if errs: return errs
    if d['level'] not in LIMIT: errs.append(f'level must be A0, A1 or A2 (is {d["level"]!r})')
    if d['kind'] not in ('Grammar', 'Vocabulary'): errs.append('kind must be "Grammar" or "Vocabulary"')
    qs = d['questions']
    if not isinstance(qs, list) or len(qs) != 45: errs.append(f'need exactly 45 questions (has {len(qs) if isinstance(qs, list) else "?"})')
    seen = set()
    for i, q in enumerate(qs if isinstance(qs, list) else [], 1):
        where = f'question {i}: {q!r}'
        if not isinstance(q, str): errs.append(f'{where}: not a string'); continue
        gaps = GAP.findall(q)
        if len(gaps) != 1: errs.append(f'{where}: needs exactly one [gap] (has {len(gaps)})'); continue
        opts = [o.strip() for o in gaps[0].split('|')]
        if len(opts) < 2 or len(opts) > 4: errs.append(f'{where}: needs the right answer + 1 to 3 wrong ones')
        if any(not o for o in opts): errs.append(f'{where}: an empty option')
        if len(set(o.lower() for o in opts)) != len(opts): errs.append(f'{where}: two options are the same')
        if q.count('[') != 1 or q.count(']') != 1: errs.append(f'{where}: stray [ or ]')
        rest = GAP.sub('', q)
        if '|' in rest: errs.append(f'{where}: "|" outside the gap')
        if not re.search(r'[.?!"]\s*$', q.strip()): errs.append(f'{where}: should end with . ? or !')
        words = len(GAP.sub(opts[0] if opts else 'x', q).split())
        if d['level'] in LIMIT and words > LIMIT[d['level']] + (6 if ' — ' in q else 0):
            errs.append(f'{where}: too long for {d["level"]} ({words} words)')
        full = GAP.sub(opts[0] if opts else '', q).lower()
        if full in seen: errs.append(f'{where}: the same sentence twice')
        seen.add(full)
        for o in opts:
            if re.search(r'[^\w\s\'’\-.,!?]', o): errs.append(f'{where}: odd character in option {o!r}')
    return errs

if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        e = check(p)
        if e:
            bad += 1; print(f'✗ {p}'); [print('   ', x) for x in e[:25]]
        else:
            print(f'OK {p}')
    sys.exit(1 if bad else 0)

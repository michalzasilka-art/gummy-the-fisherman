#!/usr/bin/env python3
# Builds the question packages (A0–A2 curriculum, one package per topic) for Gummy the Fisherman and Defeat the Monster.
# usage: python3 build.py            → writes the games' packages.js (Gummy, Defeat the Monster, Hop Rush, Odyssey, Arrow Isles, Lantern Sky, Word Garden, Round the Corner) and prints a summary
# Sources: topics.json (the topic list), <level>-<G|V><nn>.json (45 questions each, written by hand, checked by validate.py),
# and ../foxino-packages-original.js (Foxino's first 5 packages: 4 of them are curriculum topics, kept with their own
# questions and ids; "Connecting words – because/so" stays as an extra A2 grammar package after topic 46).
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '../../../fugio-site')
OUTS = [os.path.join(SITE, 'gummy-fisherman-copy/packages.js'), os.path.join(SITE, 'defeatthemonster/assets/packages.js'),
        os.path.join(SITE, 'hop-rush/packages.js'), os.path.join(SITE, 'odyssey/packages.js'),
        os.path.join(SITE, 'isles/packages.js'), os.path.join(SITE, 'lantern/packages.js')]
topics = json.load(open(os.path.join(HERE, 'topics.json'), encoding='utf-8'))
orig_js = open(os.path.join(HERE, '../foxino-packages-original.js'), encoding='utf-8').read()
orig = json.loads(orig_js[orig_js.index('['):orig_js.rindex(']') + 1])
by_title = {(p['level'], p['title']): p for p in orig}
REUSE = {('A0', 6): ('A0', 'Articles'), ('A1', 11): ('A1', 'Present simple'), ('A1', 29): ('A1', 'Comparative adjectives'), ('A2', 8): ('A2', 'Past continuous')}
packs, missing, problems = [], [], []
for t in topics:
    key = (t['level'], t['n']) if t['kind'] == 'Grammar' else None
    if t['reuse']:
        o = by_title[REUSE[key]]
        packs.append({'id': o['id'], 'level': t['level'], 'kind': t['kind'], 'n': t['n'], 'title': t['title'], 'subtitle': t['example'],
                      'count': o['count'], 'rounds': o['rounds'], 'source': 'Foxino'})
        continue
    path = os.path.join(HERE, t['file'])
    if not os.path.exists(path): missing.append(t['file']); continue
    r = subprocess.run([sys.executable, os.path.join(HERE, 'validate.py'), path], capture_output=True, text=True)
    if r.returncode: problems.append(r.stdout.strip()); continue
    d = json.load(open(path, encoding='utf-8'))
    qs = d['questions']
    packs.append({'id': t['file'][:-5], 'level': t['level'], 'kind': t['kind'], 'n': t['n'], 'title': t['title'], 'subtitle': t['example'],
                  'count': len(qs), 'rounds': [qs[0:15], qs[15:30], qs[30:45]]})
o = by_title[('A2', 'Connecting words')]
packs.append({'id': o['id'], 'level': 'A2', 'kind': 'Grammar', 'n': 46.5, 'title': 'Connecting words – because / so', 'subtitle': 'I was late because I missed the bus.',
              'count': o['count'], 'rounds': o['rounds'], 'source': 'Foxino'})
KIND = {'Grammar': 0, 'Vocabulary': 1}
packs.sort(key=lambda p: (p['level'], KIND[p['kind']], p['n']))
js = ('// Question packages: the A0–A2 curriculum, one package per topic (built by Gummy the Fisherman/content/curriculum/build.py'
      ' — do not edit by hand). Each question: "text [right|wrong|wrong] (hint) text"; the first option is the right one.\n'
      'window.GUMMY_PACKAGES = ' + json.dumps(packs, ensure_ascii=False, separators=(',', ':')) + ';\n')
for out in OUTS: open(out, 'w', encoding='utf-8').write(js)
from collections import Counter
print('packages:', len(packs), dict(Counter((p['level'], p['kind']) for p in packs)), '| questions:', sum(p['count'] for p in packs), '| size', round(len(js) / 1024), 'KB')
if missing: print('not written yet:', len(missing), ' '.join(missing))
if problems: print('NOT PASSING validate.py (left out):'); [print(p) for p in problems]

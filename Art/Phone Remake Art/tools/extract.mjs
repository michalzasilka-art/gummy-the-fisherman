// Pulls the fish, junk and descriptions out of Production (read only) and writes the phone game's data.js
import fs from 'node:fs';
const SRC = process.argv[2], OUT = process.argv[3];
const src = fs.readFileSync(SRC, 'utf8');
const grab = (start, endRe = /\n\];/) => { const i = src.indexOf(start); if (i < 0) throw new Error('missing ' + start); const rest = src.slice(i); const m = rest.match(endRe); return rest.slice(0, m.index + m[0].length); };
const code = [grab('const FISH_LAKE = ['), grab('const FISH_FROST = ['), grab('const FISH_SEA = ['),
  grab("const BOOT = [", /\n/), grab("const junkOf = ", /\n/), grab('const JUNK = {', /\n\};/), grab('const FISH_DESC = {', /\n *\};/)].join('\n');
const out = new Function(code.replace(/\n(?=const|let)/g, '\n') + '\nreturn {FISH_LAKE, FISH_FROST, FISH_SEA, JUNK, FISH_DESC};')();
const slim = (f) => ({name: f[0], min: f[2], max: f[3], file: f[5].replace(/^fish\//, '').replace(/\.webp$/, ''), mouth: f[6] ? f[6].slice(0, 2) : null});
const desc = {};
for (const [k, v] of Object.entries(out.FISH_DESC)) desc[k] = v.replace(/Gummy will land/g, 'Foxino will land').replace(/that Gummy once/g, 'that Foxino once').replace(/next round/g, 'next time');
const data = {
  fish: {lake: out.FISH_LAKE.map(slim), mountain: out.FISH_FROST.map(slim), sea: out.FISH_SEA.map(slim)},
  junk: Object.fromEntries(Object.entries(out.JUNK).map(([k, l]) => [k, l.map((f) => ({name: f[0], file: f[5].replace(/^fish\//, '').replace(/\.webp$/, '')}))])),
  desc,
};
const files = new Set([...Object.values(data.fish).flat(), ...Object.values(data.junk).flat()].map((f) => f.file));
fs.writeFileSync(OUT, `// Gummy the Fisherman (phone, solo): fish, junk and descriptions copied from Production (gummy-fisherman-copy/index.html:
// FISH_LAKE, FISH_FROST, FISH_SEA, JUNK, FISH_DESC) on 2026-11-07 by build/extract.mjs. kg range = min..max, mouth = [x, y] in parts of the picture.
// Pictures: fish2/<file>.webp. Re-run the script after Production adds fish.
window.GF_DATA = ${JSON.stringify(data)};\n`);
fs.writeFileSync(process.argv[4] || (OUT + '.files.txt'), [...files].join('\n'));
console.log('fish', Object.values(data.fish).map((l) => l.length), 'junk', Object.values(data.junk).map((l) => l.length), 'desc', Object.keys(desc).length, 'files', files.size);
const missing = [...Object.values(data.fish).flat(), ...Object.values(data.junk).flat()].filter((f) => !desc[f.name]).map((f) => f.name);
console.log('no desc:', missing);

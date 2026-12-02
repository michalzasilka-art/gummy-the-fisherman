Build tools for the phone remake (fugio-site/gummy-fisherman-mobile), 2026-11-07. Run from Claude Folder/Foxino:
1. node "Gummy the Fisherman/Phone Remake Art/tools/extract.mjs" fugio-site/gummy-fisherman-copy/index.html fugio-site/gummy-fisherman-mobile/data.js /tmp/fishfiles.txt
   -> data.js (fish, junk, descriptions copied from Production) + the list of fish picture names
2. fish pictures: for f in $(cat /tmp/fishfiles.txt); do sh ".../tools/fish.sh" fugio-site/gummy-fisherman-copy/fish/$f.webp fugio-site/gummy-fisherman-mobile/fish2/$f.webp; done
3. python3 ".../tools/assets.py" fugio-site "Gummy the Fisherman/Phone Remake Art"
   -> art2/: Foxino scenes, menu, poses (uses out/*.png when they exist, else placeholders), titles, scales, catch bar parts

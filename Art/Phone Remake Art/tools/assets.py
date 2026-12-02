# Builds the phone game's pictures (art2/, fish2/) from Production's pictures (read only) and the new Foxino art.
# python3 assets.py <fugio-site> <phone-remake-art-folder>
import sys, os, shutil
from PIL import Image, ImageFilter, ImageEnhance
SITE, ART = sys.argv[1], sys.argv[2]
PROD = os.path.join(SITE, 'gummy-fisherman-copy')
OUT = os.path.join(SITE, 'gummy-fisherman-mobile')
A2, F2 = os.path.join(OUT, 'art2'), os.path.join(OUT, 'fish2')
os.makedirs(os.path.join(A2, 'catchbar'), exist_ok=True); os.makedirs(F2, exist_ok=True)
NEW = os.path.join(ART, 'out')

def save(im, path, q=80):
    im.save(path, 'WEBP', quality=q, method=4)

def fit_h(im, h):
    if im.height <= h: return im
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

# fish + junk: fish.sh (cwebp, at most 384 px wide)

# catch bar parts (already small)
for f in os.listdir(os.path.join(PROD, 'art', 'catchbar')):
    im = Image.open(os.path.join(PROD, 'art', 'catchbar', f)).convert('RGBA')
    save(im, os.path.join(A2, 'catchbar', f), 85)

# titles, 800 px wide
for src, dst in [('title.webp', 'title-lake.webp'), ('title-frostfall.webp', 'title-frost.webp'), ('title-sapphire.webp', 'title-sea.webp')]:
    im = Image.open(os.path.join(PROD, 'art', src)).convert('RGBA')
    im = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
    save(im, os.path.join(A2, dst), 85)

# the weigh-in scales: a portrait 2:3 crop around the scale
for src, dst in [('scale.webp', 'scale-lake.webp'), ('scale-frostfall.webp', 'scale-frost.webp'), ('scale-sapphire.webp', 'scale-sea.webp')]:
    im = Image.open(os.path.join(PROD, 'art', src)).convert('RGB')
    w = round(im.height * 2 / 3); x = (im.width - w) // 2
    save(im.crop((x, 0, x + w, im.height)), os.path.join(A2, dst), 80)

# Foxino scenes: the new pictures when they exist, else placeholders (a portrait crop of Production's empty round
# pictures with the original Foxino standing on the dock / in the boat)
fox = Image.open(os.path.join(ART, 'refs', 'foxino-original.png')).convert('RGBA')
fox = fox.crop(fox.getbbox())
PH = {  # name: (production picture, crop centre x, foxino feet [x, y] in the crop (parts), foxino height (parts of crop height))
    'lake-day': ('r1-empty.webp', .62, (.42, .44), .16), 'lake-sunset': ('r2-empty.webp', .62, (.42, .44), .16), 'lake-night': ('r3-empty.webp', .62, (.42, .44), .16),
    'frost-day': ('frost-day-empty.webp', .48, (.5, .47), .12), 'frost-sunset': ('frost-sunset-empty.webp', .48, (.5, .47), .12), 'frost-night': ('frost-night-empty.webp', .48, (.5, .47), .12),
    'sea-day': ('sea-day-empty.webp', .43, (.5, .44), .12), 'sea-sunset': ('sea-sunset-empty.webp', .43, (.5, .44), .12), 'sea-night': ('sea-night-empty.webp', .43, (.5, .44), .12),
}
status = {}
for name, (src, cx, feet, fh) in PH.items():
    new = os.path.join(NEW, name + '.png')
    if os.path.exists(new):
        im = fit_h(Image.open(new).convert('RGB'), 1080); status[name] = 'new'
    else:
        im = Image.open(os.path.join(PROD, 'art', src)).convert('RGB')
        w = round(im.height * 2 / 3); x = min(max(0, round(im.width * cx - w / 2)), im.width - w)
        im = im.crop((x, 0, x + w, im.height))
        h = round(im.height * fh); f = fox.resize((round(fox.width * h / fox.height), h), Image.LANCZOS)
        if 'night' in name: f = ImageEnhance.Brightness(f).enhance(.6)
        if 'sunset' in name: f = ImageEnhance.Color(f).enhance(1.1)
        im.paste(f, (round(im.width * feet[0] - f.width / 2), round(im.height * feet[1] - f.height)), f)
        status[name] = 'placeholder'
    save(im, os.path.join(A2, name + '.webp'), 80)

# menu
new = os.path.join(NEW, 'menu.png')
if os.path.exists(new): im = fit_h(Image.open(new).convert('RGB'), 1080); status['menu'] = 'new'
else:
    im = Image.open(os.path.join(ART, 'refs', 'foxino-on-the-dock-style.jpg')).convert('RGB')
    h = round(im.width * 1.5); y = (im.height - h) // 2 - 120; im = fit_h(im.crop((0, y, im.width, y + h)), 1080); status['menu'] = 'placeholder'
save(im, os.path.join(A2, 'menu.webp'), 80)

# Foxino poses (transparent squares)
for name in ['foxino-catch', 'foxino-miss']:
    new = os.path.join(NEW, name + '.png')
    if os.path.exists(new):
        im = Image.open(new).convert('RGBA'); bb = im.getbbox(); status[name] = 'new'
        im = im.resize((700, 700), Image.LANCZOS)
    else:
        im = Image.new('RGBA', (560, 560)); f = fox.resize((round(fox.width * 540 / fox.height), 540), Image.LANCZOS)
        if name == 'foxino-miss': f = f.rotate(6, resample=Image.BICUBIC, expand=True)
        im.paste(f, ((560 - f.width) // 2, 560 - f.height), f); status[name] = 'placeholder'
    save(im, os.path.join(A2, name + '.webp'), 82)
print(status)

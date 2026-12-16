"""Preview a 9:16 reel cover with Instagram's 3:4 profile-grid crop (added 16 Dec 2026).
usage: python3 tools/cover_gridcheck.py cover.jpg  -> cover_gridcheck.jpg next to it
Only y 240-1680 of a 1080x1920 cover shows in the grid; keep all text inside y 270-1650."""
import sys, os
from PIL import Image, ImageDraw, ImageEnhance
src = sys.argv[1]; im = Image.open(src).convert('RGB').resize((1080, 1920))
dark = ImageEnhance.Brightness(im).enhance(0.3)
out = dark.copy(); out.paste(im.crop((0, 240, 1080, 1680)), (0, 240))
d = ImageDraw.Draw(out)
for y in (240, 1680): d.line([(0, y), (1080, y)], fill=(255, 40, 40), width=6)
for y in (270, 1650): d.line([(0, y), (1080, y)], fill=(255, 200, 0), width=2)
dst = os.path.splitext(src)[0] + '_gridcheck.jpg'; out.save(dst, quality=88); print(dst)

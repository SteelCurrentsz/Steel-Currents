"""The markings, drawn as stencils are cut: pictures with clear ground, laid on the paint by tankfinish."""
import math, os, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
DIR = os.path.join(tempfile.gettempdir(), 'tank-marks'); os.makedirs(DIR, exist_ok=True)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; COND = 'cond'      # the same, drawn narrower
def _save(im, n): p = f'{DIR}/{n}.png'; im.filter(ImageFilter.GaussianBlur(1.2)).save(p); return p
def star(n='star', col=(214, 210, 196), ring=False, S=512):
    im = Image.new('RGBA', (S, S), col+(0,)); d = ImageDraw.Draw(im); R = S*.48 if not ring else S*.37; P = []
    for i in range(10): a = -math.pi/2+math.pi*i/5; r = R if i % 2 == 0 else R*.382; P.append((S/2+r*math.cos(a), S/2+r*math.sin(a)))
    d.polygon(P, fill=col+(255,))
    if ring: d.ellipse((S*.02, S*.02, S*.98, S*.98), outline=col+(255,), width=int(S*.045))
    return _save(im, n)
def text(t, n, col=(214, 210, 196), edge=None, font=COND, stencil=False, H=300):
    cond = font == COND; f = ImageFont.truetype(FONT, H); b = f.getbbox(t, stroke_width=int(H*.06) if edge else 0); W, h = b[2]-b[0]+20, b[3]-b[1]+20
    im = Image.new('RGBA', (W, h), (edge or col)+(0,)); d = ImageDraw.Draw(im); d.text((10-b[0], 10-b[1]), t, font=f, fill=col+(255,), stroke_width=int(H*.06) if edge else 0, stroke_fill=(edge+(255,)) if edge else None)
    if stencil:
        for y in (h*.5,): d.rectangle((0, y-H*.018, W, y+H*.018), fill=(edge or col)+(0,))
    if cond: W = int(W*.78); im = im.resize((W, h), Image.LANCZOS)
    return _save(im, n), W/h
def balken(n='balken', S=512):
    w, k = (222, 218, 204), (26, 26, 26); im = Image.new('RGBA', (S, S), w+(0,)); d = ImageDraw.Draw(im); a, b, e = S*.30, S*.36, S*.02
    for r in ((a, e, S-a, S-e), (e, a, S-e, S-a)): d.rectangle(r, fill=w+(255,))
    for r in ((b, e, S-b, S-e), (e, b, S-e, S-b)): d.rectangle(r, fill=k+(255,))
    return _save(im, n)

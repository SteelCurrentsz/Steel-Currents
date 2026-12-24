"""Her searchlights. Each stands on the deck at 0: a base, a yoke that trains (part `yaw`),
a drum that elevates (part `tilt`, at its trunnions). Sizes are the glass, off the real ones."""
from shapes import *
from fittings import P, piece, feet
def light(p, b, D, L, H, base, slot='paint', spokes=0, shutter='iris', back='dome', arm=.05, finder=False, foot=None):
    """D glass, L drum's length, H trunnion height over the deck."""
    R = D/2+.045; fr = foot or D*.42; yh = H-R-.16
    # the base: a drum, or a pedestal
    if base == 'drum': b.lathe(slot, [(0, 0), (fr*1.12, 0), (fr*1.12, .03), (fr, .05), (fr, yh-.05), (fr*1.06, yh-.03), (fr*1.06, yh), (0, yh)], seg=32); b.box(slot, (0, yh*.25, -fr), (.3, yh*.5, .04), .012); [b.tube('steel', [(x, yh*.3, -fr), (x, yh*.3, -fr-.05), (x, yh*.7, -fr-.05), (x, yh*.7, -fr)], .01, 6) for x in (-.24, .24)]
    else: b.lathe(slot, [(0, 0), (fr, 0), (fr, .025), (fr*.93, .04), (fr*.55, .1), (fr*.42, .2), (fr*.4, yh-.1), (fr*.6, yh-.03), (fr*.6, yh), (0, yh)], seg=28); [b.box(slot, (math.sin(a)*fr*.62, .03, math.cos(a)*fr*.62), (.016, .17, fr*.5), .003, (0, a, 0)) for a in [k*PI/3 for k in range(6)]]
    b.bolts('steel', (0, .035, 0), fr*1.06 if base == 'drum' else fr*.84, 12, .013, .014)
    # the yoke
    y = p.part('yaw', (0, yh, 0)); w = R+arm*.5+.02; y.lathe('trim', [(0, 0), (fr*.7, 0), (fr*.7, .05), (0, .05)], seg=28)
    for s in (-1, 1):
        y.plate(slot, [(-.05-D*.16, 0), (.05+D*.16, 0), (.06, H-yh-.05), (.05, H-yh+.05), (0, H-yh+.075), (-.05, H-yh+.05), (-.06, H-yh-.05)], -arm*.4, arm*.4, .004, Matrix.Translation((s*w, .04, 0)) @ Matrix(((0, 1, 0, 0), (0, 0, 1, 0), (1, 0, 0, 0), (0, 0, 0, 1))))
        y.lathe('steel', [(0, 0), (.055, 0), (.055, .03), (.035, .045), (0, .045)], (s*(w+arm*.4), H-yh, 0), (s, 0, 0), 18)
    y.box(slot, (0, .04, 0), (2*w+arm*.8, .06, .1+D*.3), .012); hx = w+.09; y.box(slot, (w+.05, .22, -.08), (.09, .16, .16), .012); y.torus('steel', (hx+.05, .3, -.08), .1, .009, 'x', 24, 6); [y.cyl('steel', (hx+.05, .3, -.08), (hx+.05, .3+math.sin(a)*.1, -.08+math.cos(a)*.1), .006, seg=6) for a in (0, 2.1, 4.2)]; y.cyl('steel', (hx, .3, -.08), (hx+.06, .3, -.08), .012)
    # the drum: skin, bands, cooling hood, back
    t = p.part('tilt', (0, H, 0)); f, a = L*.46, -L*.54
    prof = {'dome': [(0, a-D*.13), (R*.35, a-D*.115), (R*.7, a-D*.065), (R*.95, a-.004), (R, a+.02)], 'flat': [(0, a-.03), (R*.9, a-.03), (R*.97, a-.012), (R, a+.02)]}[back]
    t.lathe(slot, prof+[(R, f-.03), (R+.022, f-.025), (R+.022, f+.02), (R-.02, f+.025), (R-.03, f+.01), (R-.035, f-.05)], (0, 0, 0), 'z', 40)
    for z in (a+.03, a+L*.33, f-L*.22): t.torus('trim', (0, 0, z), R+.002, .009, 'z', 40, 4)
    t.lathe('mirror', [(R-.05, a+.3*L), (R*.8, a+.2*L), (R*.5, a+.1*L), (0, a+.06*L)], (0, 0, 0), 'z', 32, smooth=80); t.lathe('trim', [(R-.03, f-.05), (R-.03, a+.3*L)], (0, 0, 0), 'z', 32)       # her mirror, seen through the glass
    t.cyl('steel', (0, -R*.9, -L*.02), (0, -.05, -L*.02), .018); t.cyl('black', (0, 0, -L*.12), (0, 0, .06), .012); t.cyl('steel', (0, 0, .06), (0, -R*.9, .06), .01)            # the arc's carbons and their holders
    t.box(slot, (0, R-.015, -L*.05), (D*.3, .11, L*.52), .02, None, 2); [t.box('trim', (0, R+.02, -L*.05-L*.2+i*L*.1), (D*.305, .05, .012), 0) for i in range(5)]     # ventilator
    t.box(slot, (0, -R-.09, -L*.05), (D*.34, .1, L*.6), .014); t.box('steel', (R*.72, -R*.72-.02, -L*.1), (.1, .12, .2), .01, (0, 0, PI/4))    # arc machinery under her
    p.dial('amps', (-R*.707-.012, R*.707+.0, a+.2*L), V((-.707, .707, 0)), .045, 'tilt', (0, 0, 1)); t.lathe('steel', [(0, 0), (.052, 0), (.052, .008), (.046, .01), (0, .01)], (-R*.707, R*.707, a+.2*L), V((-.707, .707, 0)), 18)
    if shutter == 'louvre':
        n = 9
        for i in range(n):
            q = -R+.05+(2*R-.1)*(i+.5)/n; hw = math.sqrt(max(.001, (R-.045)**2-q*q)); t.box('trim', (q, -hw, f-.012), (.006, 2*hw, .05), 0, (0, .0, 0))
        t.tube('steel', [(R+.03, -.12, f-.01), (R+.07, -.12, f-.1), (R+.07, .12, f-.1), (R+.03, .12, f-.01)], .011, 6)
    elif shutter == 'bars': [t.box('trim', (q, -math.sqrt((R-.03)**2-q*q), f+.006), (.012, 2*math.sqrt((R-.03)**2-q*q), .012), 0) for q in [(-R+.04)+(2*R-.08)*(i+.5)/spokes for i in range(spokes)]]
    else:
        t.torus('trim', (0, 0, f+.02), R-.012, .012, 'z', 40, 6)
        for i in range(8): u = i*PI/4+.2; t.box('trim', (math.cos(u)*(R-.045), math.sin(u)*(R-.045)-.02, f-.02), (.03, .04, .02), .004)
        t.box('steel', (0, R+.0, f-.05), (.12, .07, .08), .01)
    if finder: t.cyl('trim', (-R-.03, R*.4, a+.1), (-R-.03, R*.4, f), .03, .036, 16); t.box('steel', (-R, R*.36, 0), (.08, .05, .1), .006); t.cyl('black', (-R-.03, R*.4, a+.1), (-R-.03, R*.4, a+.04), .022)
    [t.tube('steel', [(s*R*.75, R*.66, a+.02), (s*R*.75, R*.66, a-.1), (s*R*.75, -R*.2, a-.12), (s*R*.75, -R*.2, a+.0)], .011, 6) for s in (-1, 1)]
    b.tube('black', [(fr*.9, .03, -.05), (fr*1.0, .05, -.2), (fr*.5, yh*.7, -fr*.75), (0, yh+.02, -fr*.35)], .022, 8); p.size = dict(D=D, H=H, f=round(f+.03, 3))
@piece
def sl_us36(p, b): light(p, b, .914, .78, 1.75, 'drum', spokes=0, shutter='louvre', back='dome')            # Sperry 36-inch
@piece
def sl_us24(p, b): light(p, b, .61, .56, 1.42, 'post', shutter='louvre', back='dome')                       # 24-inch signalling searchlight
@piece
def sl_us12(p, b): light(p, b, .305, .34, 1.3, 'post', shutter='louvre', back='dome', arm=.03, foot=.17)     # 12-inch, on the bridge wing
@piece
def sl_gb44(p, b): light(p, b, 1.118, .92, 1.95, 'drum', shutter='iris', back='flat', finder=True)          # 44-inch power-controlled
@piece
def sl_gb20(p, b): light(p, b, .508, .5, 1.4, 'post', shutter='louvre', back='flat')                        # 20-inch signalling projector
@piece
def sl_ger150(p, b): light(p, b, 1.5, 1.0, 2.05, 'drum', shutter='iris', back='flat')                      # G 150
@piece
def sl_ger60(p, b): light(p, b, .6, .56, 1.42, 'post', shutter='louvre', back='flat')
@piece
def sl_jpn110(p, b): light(p, b, 1.1, .95, 1.9, 'drum', shutter='iris', back='dome', finder=True)           # Type 92, 110 cm
@piece
def sl_jpn60(p, b): light(p, b, .6, .6, 1.45, 'post', shutter='louvre', back='dome')                       # 60 cm signalling
@piece
def sl_eu120(p, b): light(p, b, 1.2, .95, 1.95, 'drum', spokes=7, shutter='bars', back='dome')              # French, Italian, Dutch, Russian
@piece
def sl_eu75(p, b): light(p, b, .75, .66, 1.5, 'post', spokes=5, shutter='bars', back='dome')
@piece
def sl_modern(p, b): light(p, b, .32, .42, 1.35, 'post', shutter='iris', back='flat', arm=.03, foot=.18)     # a sealed xenon light

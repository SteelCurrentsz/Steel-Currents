"""The guns' shells, by the navy that fired them: a piercing round and a high-explosive one for
each. One metre long whatever the bore (the game stretches each to its own), in the true
proportions of that navy's heavy shell. The stripe that says what a round is in the game is a
part of its own, so that it can be coloured as it is drawn.

Lengths over bore: 16-inch Mk 8 4.5, 38 cm L/4.4, 46 cm Type 91 4.25, 15-inch 6 crh 4.2; the
rest are of their kind. No anti-aircraft rounds: those stay the game's own."""
from kit import *
from skin import *
COPPER, STEEL, WHITE = hx(0x9a5a38), hx(0x777b7e), hx(0xd9d6cb)

def shell(id, bore, pts, bands, joints, paint, stripe, words, fuze=None, grooves=24, tail=None, collar=None):
    """bore: lengths over its bore. pts: its outline, r in bores. bands: (from, to) of each driving band."""
    m = Round(id, 1., fine=1.); D = 1/bore; P = [(s, r*D) for s, r in pts]
    out = []
    for s, r in P:
        out.append((s, r))
    # the driving bands stand a hair proud, bevelled fore and aft
    f = lambda x: float(np.interp(x, [p[0] for p in P], [p[1] for p in P])); B = [p for p in P if not any(a-.004 <= p[0] <= b+.004 for a, b in bands)]
    for a, b in bands: h = .018*D; B += [(a, f(a)), (a+.0001, f(a)+h*.35), (a+.006, f(a)+h), (b-.004, f(b)+h), (b, f(b)+h*.2), (b+.0001, f(b))]
    base = [p for p in B if p[0] < 1-1e-6]; end = [p for p in P if p[0] >= 1-1e-6]; base.sort(key=lambda p: p[0]); r = end[0][1]
    line = base+[(1-.006, base[-1][1]*.5+r*.5+.002), (1., r-.004), (1., r*.42), (.992, r*.40), (.992, r*.13), (.999, r*.12), (.999, 0)]
    m.lathe('body', line, n=56, sharp=20); a, b = stripe; h = .0016; m.lathe('stripe', [(a, f(a)-.001), (a+.0006, f(a)+h), *((x, f(x)+h) for x in np.linspace(a, b, 7)[1:-1]), (b-.0006, f(b)+h), (b, f(b)-.001)], part='stripe', n=56, tol=.4, cuts=(0, 1, 2))
    def body(c):
        paint(c)
        for z, k in joints: c.ring(z, k=k)
        for a, b in bands:                     # copper, cut by the rifling on its way up the barrel
            c.zone(a, b, COPPER, .30, .95); on = c.soft(np.maximum(a-c.S, c.S-b))*c.on; g = np.cos((c.T/360*grooves+(c.S-a)*1.1*grooves*.5)*2*math.pi); w = np.clip((g-.25)*3, 0, 1)*on; c.hgt = c.hgt-w*.65; c.tint(w*.55, COPPER*.55, .5)
            c.tint(np.exp(-((c.S-b-.004)/.006)**2)*c.on*.7, hx(0x14110e), .8); c.edge = np.maximum(c.edge, on*.5)
        c.scorch(min(a for a, _ in bands)-.05, 1.0, .72); c.tint((1-c.on)*0+np.clip((c.X[0]-c.i.out[1]+.05)/.03, 0, 1)[None]*.6, hx(0x1b1712), .85)
        for j, (t, z, ang, high, col, turn) in enumerate(words):
            z = z if ang != 90 else (.545 if j == 0 else .725); c.text(t, z, ang, high, col, turn); c.text(t, z, (ang+180) % 360, high, col, (turn+180) % 360)
    def ring(c): c.base(hx(0xf2f0ea), .5); c.inst = True
    m.paint = dict(body=body, stripe=ring); m.wear = dict(body=(.62, .45), stripe=(.35, .4)); return m

def ap(nose, joint, bour, boat=None, tipr=.02, base=.49, r=.495):
    """A capped round: its windscreen, the cap under it, bourrelet, body and base."""
    P = ogive(0, tipr, nose, r, 30); P[0] = (0, 0); P.insert(1, (.0015, tipr*.7)); P += [(bour, r), (bour+.002, .5), (bour+.045, .5), (bour+.047, r)]
    if boat: P += [(boat, r)]+[(boat+(1-boat)*u, r+(base-r)*u**1.5) for u in np.linspace(.2, 1, 6)]
    else: P += [(.985, r), (1., base)]
    return P
def he(nose, bour, fuze=.045, fr=.10, boat=None, base=.49, r=.495):
    """A nose-fuzed round: the fuze, its ogive and its body."""
    P = [(0, 0), (.0005, fr*.42), (.004, fr*.52), (fuze*.5, fr*.80), (fuze*.52, fr*.9), (fuze*.97, fr*1.0), (fuze, fr*1.12)]+ogive(fuze+.001, fr*1.12, nose, r, 28)+[(bour, r), (bour+.002, .5), (bour+.045, .5), (bour+.047, r)]
    if boat: P += [(boat, r)]+[(boat+(1-boat)*u, r+(base-r)*u**1.5) for u in np.linspace(.2, 1, 6)]
    else: P += [(.985, r), (1., base)]
    return P

def two(c, col, nose=None, at=0, rough=.5, tip=None, tipat=.03, rings=()):
    c.base(hx(col), rough)
    if nose is not None: c.zone(-.1, at, hx(nose))
    if tip is not None: c.zone(-.1, tipat, hx(tip))
    for z, w, k in rings: c.zone(z, z+w, hx(k))
def fuzed(c, z=.045, k=0x8a7a4c): c.zone(-.1, z, hx(k), .34, .9); c.ring(z*.51, z); c.dots([c.x_of(z*.75)]*2, [0, c.i.h/2], .004)

W = 0xd8d5ca
def build():
    S = []
    # United States: the Navy's own chart of markings (black for piercing, green for high capacity, the yellow of
    # Explosive D over the ogive, white stencils round it above the band, the band never painted).
    S.append(shell('us_ap', 4.5, ap(.42, 0, .45), [(.855, .925)], [(.205, .8), (.335, .7), (.945, .5)], lambda c: two(c, 0x1f2123, 0xc79a1e, .16), (.36, .40), [('16 INCH AP\nMK 8 MOD 6', .72, 90, .017, W, 0), ('LOT 214-43\nEXPL. D  2700 LBS', .80, 90, .011, W, 0), ('16\n50', .56, 200, .02, W, 90)]))
    S.append(shell('us_he', 4.0, he(.44, .47), [(.845, .92)], [(.30, .5), (.94, .5)], lambda c: (two(c, 0x4c5238, 0xc79a1e, .20), fuzed(c)), (.37, .41), [('16 INCH HC\nMK 13 MOD 4', .71, 90, .017, W, 0), ('LOT 88-44  EXPL. D\nFUZE MK 29', .79, 90, .011, W, 0)]))
    S.append(shell('gb_ap', 4.2, ap(.40, 0, .44, boat=.95, base=.45), [(.80, .835), (.85, .885)], [(.17, .8), (.30, .7), (.93, .5)], lambda c: two(c, 0x2a2a29, 0xd6d2c4, .10, rings=[(.13, .018, 0xa3221b)]), (.345, .385), [('A.P.C.\nXXIIB', .56, 90, .024, W, 0), ('15 IN  GUN\nWOOLWICH  4/41', .69, 90, .014, W, 0), ('N.T.', .56, 0, .022, 0xb3261e, 0)]))
    S.append(shell('gb_he', 4.2, he(.42, .455, .05, .11), [(.80, .835), (.85, .885)], [(.24, .5), (.93, .5)], lambda c: (two(c, 0xb9964a, rings=[(.085, .02, 0xa3221b), (.62, .016, 0x3c7a3f)]), fuzed(c, .05)), (.35, .39), [('H.E.', .52, 90, .028, 0x201f1c, 0), ('15 IN VIIIB\nT.N.T. 6/40', .70, 90, .015, 0x201f1c, 0)]))
    S.append(shell('de_ap', 4.4, ap(.41, 0, .435, tipr=.03), [(.80, .83), (.845, .875)], [(.20, .8), (.31, .7), (.955, .5)], lambda c: two(c, 0x56636c, 0x23282b, .205, tip=0x9f241d, tipat=.035), (.35, .39), [('38 cm Psgr.\nL/4,4', .56, 90, .022, 0x15171a, 0), ('800 kg   Kp 14\nJe 17.3.41', .70, 90, .013, 0x15171a, 0), ('S', .56, 180, .05, W, 90)]))
    S.append(shell('de_he', 4.6, he(.40, .43, .05, .105, boat=.94, base=.45), [(.80, .83), (.845, .875)], [(.26, .5), (.95, .5)], lambda c: (two(c, 0xb08f3c, rings=[(.60, .012, 0x26241f)]), fuzed(c, .05, 0x8d9093)), (.33, .37), [('38 cm Spr.Gr.\nL/4,6', .54, 90, .022, 0x1c1a16, 0), ('800 kg   Fp.02\nKiel 9.11.40', .70, 90, .013, 0x1c1a16, 0)]))
    # Japan: the Type 91's boat tail and its flat cap head under the windscreen, that came off as it met the water.
    S.append(shell('jp_ap', 4.25, ap(.43, 0, .46, boat=.90, base=.40, tipr=.015), [(.80, .87)], [(.185, 1.), (.255, .8), (.345, .5), (.90, .5)], lambda c: two(c, 0xb9b8ad, 0x8f938e, .185, rings=[(.265, .012, 0x2f6a46)]), (.37, .41), [('T91  46', .56, 90, .026, 0x26292b, 0), ('1460 KG\n16.11', .70, 90, .014, 0x26292b, 0)]))
    S.append(shell('jp_he', 3.7, he(.44, .47, .055, .12, boat=.92, base=.43), [(.81, .875)], [(.27, .5), (.91, .5)], lambda c: (two(c, 0x6e2a24, 0xa8a496, .075), fuzed(c, .055)), (.35, .39), [('0  46', .56, 90, .026, W, 0), ('1360 KG\n17.4', .70, 90, .014, W, 0)]))
    S.append(shell('fr_ap', 4.6, ap(.44, 0, .47, boat=.94, base=.44), [(.80, .828), (.842, .87)], [(.22, .8), (.33, .7), (.95, .5)], lambda c: two(c, 0x39434a, 0xb7b2a0, .12), (.365, .405), [('380 Mle 1935', .58, 90, .022, W, 0), ('OPfK  884 kg\nLOT 12-39', .70, 90, .013, W, 0)]))
    S.append(shell('fr_he', 4.4, he(.42, .45, .05, .11, boat=.95, base=.45), [(.80, .828), (.842, .87)], [(.26, .5), (.95, .5)], lambda c: (two(c, 0xa98f4d, 0x5b6b58, .14), fuzed(c, .05)), (.345, .385), [('OEA  Mle 1936', .58, 90, .02, 0x1d1c19, 0), ('LOT 4-40', .70, 90, .013, 0x1d1c19, 0)]))
    S.append(shell('it_ap', 4.45, ap(.43, 0, .455), [(.815, .85), (.862, .885)], [(.20, .8), (.32, .7), (.955, .5)], lambda c: two(c, 0x7d8384, 0x8e2a22, .09, rings=[(.225, .012, 0x8e2a22)]), (.355, .395), [('PALLA 381/50', .57, 90, .022, 0x17191b, 0), ('885 KG   OTO\nXVIII', .70, 90, .013, 0x17191b, 0)]))
    S.append(shell('it_he', 4.3, he(.42, .45, .05, .11), [(.815, .85), (.862, .885)], [(.25, .5), (.955, .5)], lambda c: (two(c, 0x6d7a6c, 0xb99a35, .13), fuzed(c, .05)), (.345, .385), [('GRANATA 381', .57, 90, .02, 0x17191b, 0), ('TRITOLO\n1940', .70, 90, .013, 0x17191b, 0)]))
    S.append(shell('su_ap', 4.4, ap(.43, 0, .455, tipr=.025), [(.81, .838), (.85, .878)], [(.21, .8), (.32, .7), (.95, .5)], lambda c: two(c, 0x4b5350, rings=[(.57, .014, 0x274f86)]), (.355, .395), [('ОФ БЧ 305', .52, 90, .02, 0xc9c6bb, 0), ('ТНТ  13-41\n471 КГ', .70, 90, .014, 0xc9c6bb, 0)]))
    S.append(shell('su_he', 4.4, he(.42, .45, .05, .11, boat=.93, base=.44), [(.80, .828), (.842, .87)], [(.25, .5), (.94, .5)], lambda c: (two(c, 0x5d6650), fuzed(c, .05)), (.345, .385), [('ФУГАСНЫЙ', .56, 90, .02, 0x1a1c18, 0), ('ТНТ  4-42', .70, 90, .014, 0x1a1c18, 0)]))
    return S

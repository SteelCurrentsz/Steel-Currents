"""Aeroplanes' bombs, at their own sizes. American figures from OP 1664, German from TM 9-1985-2,
British from British Explosive Ordnance (OP 1665); Japanese from TM 9-1985-4's published figures."""
from kit import *
from skin import *
X, PL = [45, 135, 225, 315], [0, 90, 180, 270]
OD, YEL, STL = hx(0x4a4d33), hx(0xc59a22), hx(0x84878a)

def vane(m, z, r, n=4, cant=35, size=.03, t=.0018):
    """The little airscrew that arms a fuze as it falls."""
    m.fin('vane', [i*360/n+20 for i in range(n)], [(r*.4, z, z+size*.55), (r+size, z+size*.08, z+size*.5)], t, part='body', cant=cant, cuts=(0, 1)); m.paint['vane'] = lambda c: c.base(hx(0xa39a76), .35, .85)
def plain(col, rough=.6, metal=0.): return lambda c: c.base(col if isinstance(col, np.ndarray) else hx(col), rough, metal)
def steel(m, *names, col=0x5d6062):
    for n in names: m.paint[n] = plain(col, .5, .7)

def us_gp(id, L, body, R, tail, W, words, small=False):
    """The M-series general purpose bomb: a round nose, straight sides, a cone and the box fin."""
    m = Round(id, L); f = .075*min(1.3, R/.18)+.02; n0 = f; b1 = L-tail
    P = [(0, 0), (.001, .012), (.012, .016), (.014, .027), (f*.55, .029), (f*.56, .035), (f*.98, .037), (n0, R*.24)]+ogive(n0+.001, R*.26, n0+R*1.55, R, 20)+[(b1-R*.85, R)]+arc(b1-R*.85, R, b1, R*.56, 8)+[(b1+.002, R*.50), (L-.05, R*.20), (L-.048, R*.24), (L-.02, R*.24), (L-.018, .02), (L, .018), (L, 0)]
    m.lathe('body', P, n=44); h = W/2; c0, c1 = L-tail*.60, L-.004; m.fin('fin', X, [(R*.18, b1+tail*.10, c1-.01), (R*.50, b1+tail*.14, c1), (h*1.40, c0, c1)], .0035, both=True)
    for a in PL: m.box('box', a, (c0+c1)/2, (W, .0035, c1-c0), h-.0035, part='fins', bevel=0, cuts=(0, 1, 2))
    vane(m, .004, .02); m.lugs([L*.5-.178, L*.5+.178], R); m.lugs([L*.5], R, 180)
    def body(c):
        c.base(OD, .62); c.zone(-.1, f, hx(0x9c9270), .35, .85); c.zone(n0+R*.42, n0+R*.42+.026, YEL); c.zone(b1-R*.55, b1-R*.55+.026, YEL); c.ring(f*.56, f, b1, L-.049); c.screws(b1+.012, 8, .004); c.ring(n0+R*1.6, k=.35); c.ring(b1-R*.86, k=.35)
        for j, (t, z, hh) in enumerate(words): c.both(t, words[0][1], hh, 0xc59a22, dy=j*26)
    def fin(c): c.base(OD*.96, .6); c.dots(np.full(5, c.i.w*.88), np.linspace(.1, .9, 5)*c.i.H, .004)
    m.paint.update(body=body, fin=fin, box=fin2(OD*.98)); steel(m, 'lug'); m.wear = dict(body=(.5, .75), fin=(.7, .6), box=(.7, .6)); return m
def fin2(col):
    def f(c): c.base(col, .6); c.groove(c.X-c.i.w*.5, .5); c.dots(np.full(6, c.i.w*.5+.012), np.linspace(.06, .94, 6)*c.i.h, .0035)
    return f

def sc(id, L, body, R, W, words, kopf=False, col=0x7d95a3):
    """The German SC: blunt ogive, thin walls, a sheet tail cone with four braced fins and yellow stripes between them."""
    m = Round(id, L); b0 = .015; b1 = b0+body
    P = [(0, 0), (0, R*.10), (.008, R*.16)]+ogive(.012, R*.20, R*1.9, R, 22)+[(b1-R*.9, R)]+arc(b1-R*.9, R, b1-R*.25, R*.82, 7)+[(b1-R*.24, R*.86), (L-.02, R*.16), (L, R*.10), (L, 0)]
    m.lathe('body', P, n=44)
    if kopf: m.lathe('kopf', [(R*.52, R*.66), (R*.50, R*.80), (R*.56, R*.83), (R*.66, R*.83), (R*.72, R*.80), (R*.72, R*.60)], n=44); m.paint['kopf'] = plain(0x3f4547, .5, .5)
    h = W/2; t0 = b1+R*.10; m.fin('fin', X, [(R*.12, t0, L-.012), (R*.72, t0+.02, L-.012), (h*.99, t0+(L-t0)*.42, L-.012), (h, t0+(L-t0)*.46, L-.012)], .004, both=True)
    for i in range(4):
        a, b = rad(45+90*i), rad(135+90*i); z = L-(L-t0)*.22
        for zz in (z, L-.03): m.rod('brace', (h*.93*math.sin(a), h*.93*math.cos(a), zz), (h*.93*math.sin(b), h*.93*math.cos(b), zz), .006, part='fins')
    zf = L*.36
    m.lugs([zf+.09], R); C = hx(col)
    def body(c):
        c.base(C, .55); u = c.S > b1-R*.24
        for a in PL: c.zone(b1+.0, L-.03, hx(0xc9a42a), t=(a, 13))
        c.ring(b1-R*.25, R*1.9, k=.7); c.screws(b1-R*.25+.014, 12, .004); c.zone(-.1, .02, hx(0x55595b), .45, .6)
        d = np.hypot(c.around(90)/360*c.i.h, c.S-zf); c.tint(c.soft(d-.034), hx(0xa9a690), .35, .85); c.groove(d-.034, .9); c.groove(d-.022, .6); c.tint(c.soft(np.maximum(np.abs(c.around(90)/360*c.i.h)-.003, d-.02)), hx(0x1a1a18)); c.groove(np.minimum(np.abs(c.around(0)), 99)/360*c.i.h-0, .25, on=c.on*(c.S < b1))
        for j, (t, z, hh) in enumerate(words): c.both(t, words[0][1], hh, 0x15181a, dy=j*26)
    m.paint.update(body=body, fin=lambda c: (c.base(C*.97, .55), c.dots(np.linspace(.12, .9, 7)*c.i.w, np.full(7, .02), .003)), brace=plain(C*.8, .5)); steel(m, 'lug'); m.wear = dict(body=(.5, .7), fin=(.7, .6)); return m

def jp(id, L, body, R, W, words, col=0x6f7674, land=False):
    """The Navy's ordinary bomb: a forged nose, a slim body and a long riveted tail cone, its fins held by struts."""
    m = Round(id, L); b1 = body+.05
    P = [(0, 0), (0, .014), (.02, .018), (.022, .03), (.048, .032), (.05, R*.30)]+ogive(.051, R*.32, R*2.6, R, 22)+[(b1, R), (b1+.001, R*.985)]+[(b1+(L-b1)*u, R*(.985-.80*u**1.15)) for u in np.linspace(.08, .97, 8)]+[(L, R*.17), (L, 0)]
    m.lathe('body', P, n=40); h = W/2; t0 = L-(L-b1)*.62; m.fin('fin', X, [(R*.12, t0-.02, L-.03), (R*.60, t0, L-.012), (h*.99, L-.176, L), (h, L-.17, L)], .0035, both=True); vane(m, .002, .016)
    for i in range(4):
        a, b = rad(45+90*i), rad(135+90*i); m.rod('strut', (h*.9*math.sin(a), h*.9*math.cos(a), L-.09), (h*.9*math.sin(b), h*.9*math.cos(b), L-.09), .006, part='fins')
    m.lugs([L*.36], R); C = hx(col)
    def body(c):
        c.base(C, .55); c.zone(-.1, .05, hx(0xa39a76), .35, .85); c.zone(.05, .05+R*.55, hx(0x2f6a45)); c.ring(.05, R*2.6, b1); c.screws(b1+.014, 12, .004); c.screws(b1-.014, 12, .004); c.ring(b1+(L-b1)*.5, k=.6); c.screws(b1+(L-b1)*.5-.01, 10, .003); c.groove(np.abs(c.around(45))/360*c.i.h, .5, on=c.on*(c.S > b1))
        for j, (t, z, hh) in enumerate(words): c.both(t, words[0][1], hh, 0xd8d6cc, dy=j*26)
    m.paint.update(body=body, fin=lambda c: (c.base(C*.95, .55), c.dots(np.linspace(.1, .9, 8)*c.i.w, np.full(8, .02), .003)), strut=plain(0x2f6a45, .5)); steel(m, 'lug'); m.wear = dict(body=(.45, .7), fin=(.6, .6)); return m

def gb_mc(id, L, body, R, W, words, col=0x39422f, red=True, ring=True, noses=()):
    """The British MC, and others of its shape: a blunt ogive, straight sides, a sheet cone and a drum round its fins."""
    m = Round(id, L); b1 = body+.03
    P = [(0, 0), (0, .02), (.006, .03), (.028, .034), (.03, R*.38)]+ogive(.031, R*.40, R*1.5, R, 20)+[(b1-R*.5, R)]+arc(b1-R*.5, R, b1, R*.80, 6)+[(b1+.001, R*.84), (L-.06, R*.22), (L-.02, R*.18), (L-.018, .02), (L, .018), (L, 0)]
    m.lathe('body', P, n=44); h = W/2; c0 = L-(L-b1)*.40
    if ring: m.lathe('drum', [(c0, h-.004), (c0-.001, h-.001), (c0+.006, h), (L-.012, h), (L-.008, h-.002), (L-.008, h-.005), (c0+.004, h-.005)], part='fins', n=40, sharp=40)
    m.fin('fin', X, [(R*.16, b1+(L-b1)*.30, L-.015), (R*.55, b1+(L-b1)*.36, L-.015), (h-.003, c0, L-.012)], .004, both=True); vane(m, .002, .02); m.lugs([L*.36], R); C = hx(col)
    def body(c):
        c.base(C, .6); c.zone(-.1, .03, hx(0x9b8f63), .35, .85); c.ring(.03, R*1.5, b1); c.screws(b1+.014, 10, .004)
        for z, w, k in noses or [(R*.62, .0127, 0x9c241d), (R*1.35, .0254, 0x7fa56b)]: c.zone(z, z+w, hx(k))
        for j, (t, z, hh) in enumerate(words): c.both(t, words[0][1], hh, 0xd8d5c8, dy=j*26)
    m.paint.update(body=body, fin=plain(C*.95, .6), drum=lambda c: (c.base(C*.98, .6), c.screws(c.i.P[0][0]+.05, 12, .004))); steel(m, 'lug'); m.wear = dict(body=(.5, .8), fin=(.6, .6), drum=(.7, .6)); return m

def mk80(id, L, R, W, words, rough=True, M117=False):
    """The low-drag American bomb since the fifties: a long ogive, no straight side to speak of, a conical fin."""
    m = Round(id, L); t = L*.30; b1 = L-t; mid = L*.44
    if M117: P = [(0, 0), (0, .02), (.02, .03), (.075, .042), (.077, .05)]+ogive(.078, .052, L*.27, R, 24)+[(L*.56, R)]+[(L*.56+(b1-L*.56)*u, R*(1-.34*u**1.8)) for u in np.linspace(.12, 1, 8)]
    else: P = [(0, 0), (0, .016), (.004, .022), (.03, .030), (.07, .038), (.072, .042)]+ogive(.073, .044, mid, R, 30)+[(mid+.06, R)]+[(mid+.06+(b1-mid-.06)*u, R*(1-.24*u**2)) for u in np.linspace(.12, 1, 8)]
    r1 = P[-1][1]; P += [(b1+.001, r1*.965), (b1+.02, r1*.95), (L-.03, r1*.42), (L, r1*.40), (L, r1*.30), (L-.02, r1*.28), (L-.02, 0)]
    m.lathe('body', P, n=44); f0 = b1+t*.14; h = W/2; m.fin('fin', X, [(r1*.35, f0, L-.012), (r1*.85, f0+.01, L-.012), (h, f0+t*(.36 if M117 else .46), L-.004-t*(.0 if M117 else .10))], .007 if L < 3 else .010, both=True, le=.12, te=.1); m.lugs([L*.445-.178, L*.445+.178] if L < 3 else [L*.445-.381, L*.445+.381], R); m.box('well', 0, L*.445, (.05, .006, .07), R-.004)
    col = hx(0x4b4e36)
    def body(c):
        c.base(col, .8 if rough else .6); c.zone(-.1, .072, hx(0x7f8284), .4, .8)
        if rough: n = cloud((c.h, c.w), .5, c.seed+77); on = c.soft(np.maximum(.085-c.S, c.S-b1)); c.hgt = c.hgt+on*(n-.5)*1.2; c.col *= (1+on[..., None]*(n[..., None]-.5)*.22)       # the Navy's heat-proof coat, laid on like stucco
        for z in ([L*.16] if not M117 else [L*.13, L*.62]): c.zone(z, z+.076, YEL)
        c.ring(.072, b1); c.screws(b1+.03, 8, .005); c.zone(L-.025, L+1, hx(0x2b2c28), .6)
        for j, (t_, z, hh) in enumerate(words): c.both(t_, words[0][1], hh, 0xc59a22, dy=j*26)
    m.paint.update(body=body, fin=lambda c: (c.base(col*.98, .6), c.dots(np.linspace(.2, .9, 6)*c.i.w, np.full(6, .03), .004))); steel(m, 'lug', 'well'); m.wear = dict(body=(.4, .7), fin=(.6, .6)); return m

def fab(id, L, R, W):
    """The Soviet M-62: slim, a ballistic ring on its nose, a tail cone with four fins in a ring."""
    m = Round(id, L); b1 = L*.66
    P = [(0, 0), (0, .03), (.03, .04), (.032, .055)]+ogive(.033, .057, L*.36, R, 26)+[(L*.42, R)]+[(L*.42+(b1-L*.42)*u, R*(1-.22*u**1.8)) for u in np.linspace(.12, 1, 8)]+[(b1+.001, R*.75), (L-.02, R*.26), (L, R*.22), (L, 0)]
    m.lathe('body', P, n=44); zr = .11; rr = float(np.interp(zr, [p[0] for p in P], [p[1] for p in P])); m.lathe('ring', [(zr-.004, rr-.01), (zr-.004, rr+.022), (zr+.004, rr+.024), (zr+.012, rr+.022), (zr+.03, rr+.002)], n=40)
    h = W/2; c0 = L-.15; m.fin('fin', X, [(R*.2, b1+.06, L-.02), (R*.6, b1+.09, L-.012), (h, c0+.02, L-.01)], .006, both=True); m.lathe('drum', [(c0, h*.86), (c0-.001, h*.875), (L-.03, h*.875), (L-.03, h*.855), (c0+.002, h*.855)], part='fins', n=36, sharp=40); m.lugs([L*.40-.125, L*.40+.125], R); C = hx(0x6f7a72)
    def body(c): c.base(C, .55); c.zone(-.1, .032, hx(0x8a7f5a), .4, .8); c.ring(.032, b1, L*.36); c.screws(b1+.02, 8, .005); c.both('ФАБ-250 М-62', L*.30, .035, 0x15181a); c.both('ТГА-16   4-88-15', L*.50, .02, 0x15181a)
    m.paint.update(body=body, ring=plain(C*.95), fin=plain(C*.96), drum=plain(C)); steel(m, 'lug'); m.wear = dict(body=(.45, .6), fin=(.6, .5), drum=(.6, .5), ring=(.8, .5)); return m

def fatman():
    """Mark III, as she went to Nagasaki: mustard primer, joints sealed with red-brown and black paint laid on with a spray, the
    box of plates behind her to hold her steady, radar and barometer on her shoulders."""
    L, R = 3.25, .76; m = Round('fatman', L); f = lambda x: R*math.sqrt(max(0, 1-((x-1.12)/1.12)**2)) if x < 1.12 else R*math.sqrt(max(0, 1-((x-1.12)/1.42)**2))
    zz = [1.12-1.12*math.cos(a) for a in np.linspace(0, math.pi/2, 26)]+[1.12+1.42*math.sin(a) for a in np.linspace(0, math.pi*.40, 20)[1:]]; P = [(z, f(z)) for z in zz]+[(2.70, .30), (3.02, .20), (3.02, 0)]
    m.lathe('body', P, n=64); m.lathe('waist', [(1.02, f(1.02)-.002), (1.02, R+.012), (1.03, R+.016), (1.21, R+.016), (1.22, R+.012), (1.22, f(1.22)-.002)], n=64)
    for i, (x, y) in enumerate([(0, .2), (.19, -.12), (-.19, -.12)]):
        z = 1.12*(1-math.sqrt(1-(math.hypot(x, y)/R)**2)); m.lathe('plug', [(z-.045, 0), (z-.045, .035), (z-.03, .045), (z+.03, .05)], n=18, at=(x, y))
    for a in (60, 120, 240, 300): m.box('radar', a, .80, (.10, .05, .16), f(.80)-.012); m.fin('antenna', [a], [(f(.80)+.02, .775, .79), (f(.80)+.16, .778, .787)], .006, part='body', cuts=(0, 1))
    side = 1.50; z0, z1 = 2.30, 3.25
    for a in PL: m.box('plate', a, (z0+z1)/2+.02, (side, .008, z1-z0), side/2-.008, part='fins', bevel=0, cuts=(0, 1, 2)); m.box('baffle', a, 2.86, (.62, .008, .34), .33, part='fins', bevel=0, cuts=(0, 1))
    m.fin('web', X, [(.16, 2.22, 3.0), (.46, 2.36, 3.0), (side*.7071-.004, 2.42, 3.22)], .008, both=True); m.box('lug', 0, 1.12, (.10, .10, .12), R+.012); C = hx(0xb98f36)
    def body(c):
        c.base(C, .55)
        for z in (.30, 1.0, 1.24, 1.98, 2.62): c.zone(z-.035, z+.035, hx(0x27201b), .7, on=c.on*np.clip(.55+cloud((c.h, c.w), 1.6, 5)*.7, 0, 1), w=.03)
        c.ring(.30, 1.98, 2.62); c.screws(1.94, 24, .008); c.screws(.34, 16, .008); c.screws(2.58, 16, .008)
        for a in (0, 90, 180, 270): c.hatch(1.45, 1.75, a+45, .3, .07)
        c.both('F31', .62, .14, 0x1b1a18); c.text('JANCFU', .22, 0, .07, 0x1b1a18, 90)
    def sheet(c): c.base(C*.98, .6); c.groove(c.Y-c.i.h/2, .7); c.groove(c.X-c.i.w*.34, .7); [c.dots(np.linspace(.04, .96, 14)*c.i.w, np.full(14, c.i.h*k), .007) for k in (.05, .47, .53, .95)]
    m.paint.update(body=body, waist=lambda c: (c.base(C*.95, .55), c.screws(1.05, 28, .010), c.screws(1.19, 28, .010)), plug=plain(0x8b8f92, .35, .85), radar=plain(0x2a2d2f), antenna=plain(0xa8abad, .3, .9), plate=sheet, baffle=sheet, web=plain(C*.93)); steel(m, 'lug'); m.wear = dict(body=(.35, .55), plate=(.45, .55), waist=(.6, .5)); return m

def build():
    i = .0254
    ww2 = [us_gp('us100', 38.3*i, 0, 4.1*i, 9.6*i, 10.9*i, [('100 LB\nAN-M30', .42, .03)]), us_gp('us500', 56.8*i, 0, 7.1*i, 13.9*i, 18.9*i, [('500 LB. AN-M64', .62, .042), ('TNT  LOT 57  4-43', .74, .022)]),
        us_gp('us1000', 67.1*i, 0, 9.4*i, 18.5*i, 25.4*i*.95, [('1000 LB. AN-M65', .74, .055), ('TNT  LOT 112  8-44', .90, .028)]),
        sc('sc50', 1.10, .762, .1016, .279, [('SC 50', .42, .03)]), sc('sc250', 1.638, 1.194, .184, .508, [('SC 250', .80, .05), ('L2  Rh.S. 41', .92, .025)], True), sc('sc500', 2.03, 1.448, .2286, .64, [('SC 500', .95, .06), ('K  L2  12', 1.10, .03)], True, 0x74807a),
        jp('jp250', 68*i, 39.75*i, 5.75*i, 16.25*i, [('25  99', .62, .04)]), jp('jp60', 1.08, .62, .1, .28, [('6  97', .42, .03)]),
        gb_mc('gb500', 70.6*i, 41*i, 6.45*i, 12.5*i*1.0, [('500 LB. M.C.', .66, .04), ('AMATEX 9  4/43', .80, .022)]), gb_mc('gb250', 1.42, .70, .127, .254, [('250 LB. G.P.', .45, .032)]),
        gb_mc('it250', 1.61, 1.0, .18, .40, [('250', .62, .05)], 0x7a807c, noses=[(.07, .04, 0x9c241d)]), gb_mc('fr225', 1.65, 1.02, .175, .40, [('225 KG', .62, .045)], 0x4f4a3a, noses=[(.09, .03, 0xc59a22)]), fatman()]
    return ww2, dict(us=[mk80('mk82', 2.22, .1365, .38, [('MK 82 MOD 1', .98, .035), ('LOT 7-86 TRITONAL', 1.12, .02)]), mk80('mk84', 3.28, .2285, .64, [('MK 84 MOD 2', 1.45, .055), ('TRITONAL 80/20', 1.65, .03)]), mk80('m117', 2.13, .2045, .56, [('750 LB M117', .95, .05), ('TRITONAL  3-68', 1.10, .025)], False, True)], ru=[fab('fab250', 2.1, .15, .40)])

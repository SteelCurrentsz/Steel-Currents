"""Steel Currents: Naval Battles. The Yumihari, a battlecruiser of the game's own invention: what the Amagi's yard might
have built next, eight 41 cm in four twins, fourteen 14 cm in casemates, eight twin 12.7 cm, one trunked funnel whose two
uptakes straddle her deck, and an open deck abaft it for her aeroplanes and their catapult.

She is the Amagi's near relation, so yumihari_base.py is read here with her own places put in: the lines (yumihari_lines.py), the
turrets, casemates and gear, the tower bridge moved to stand abaft her No.2 and the after tower moved to stand before her
No.3. Her funnel, the long tubs of light guns at the foot of the bridge, the guns down her forecastle and her quarterdeck,
the aircraft deck and the boats are her own. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, re, types
_pd = os.path.dirname(os.path.abspath(__file__)); _pa = os.path.join(_pd, 'yumihari_base.py'); _t = open(_pa).read()
def _q(a, b, n=1):
    global _t; assert _t.count(a) == n, (_t.count(a), a); _t = _t.replace(a, b)
_q("'from amagi_lines import'", "'from yumihari_lines import'"); _q("'TT = [(66.3, 7.6), (51.9, 10.85), (-27.9, 8.7), (-56.0, 8.05), (-70.4, 4.75)]'", "'TT = [(61.3, 7.6), (48.5, 10.85), (-55.1, 8.0), (-70.9, 4.75)]'")
_q("C1 = [(11.0, 36.4), (12.0, 26.4), (12.9, 15.2), (13.35, 4.0), (13.45, -7.2), (13.4, -18.4), (13.1, -28.0), (12.3, -35.6)]", "C1 = [(11.8, 35.4), (13.0, 24.2), (13.9, 12.0), (14.2, -.2), (14.3, -12.4), (14.1, -24.6), (13.4, -34.6)]"); _q("XW = [12.15, 13.15, 14.05, 14.5, 14.6, 14.55, 14.25, 13.45]", "XW = [12.95, 14.15, 15.05, 15.35, 15.45, 15.25, 14.55]")
_q("(('t41', 't41a', 't41a', 't41a', 't41')[i]", "(('t41', 't41', 't41', 't41')[i]"); _q("HAG = [(8.2, 10.3, 23.9), (12.35, 7.55, 8.6), (12.3, 7.35, -2.0), (6.9, 10.0, -8.2)]", "HAG = [(8.2, 10.3, 20.6), (12.6, 7.2, 9.0), (12.6, 7.2, -4.0), (6.4, 10.0, -28.7)]"); _q("\"('t100h', f'Flak\"", "\"('h127t', f'Flak\"")
_q("A3 = [(7.0, None, 82.0, .4), (10.2, None, 58.6, .9), (12.3, None, -14.0, 1.57), (12.0, None, -23.6, 1.7), (10.6, None, -63.4, 1.9), (8.7, None, -84.0, 2.2)]", "A3 = [(10.7, None, 27.2, .7), (10.2, None, 30.6, .7), (9.2, None, 34.0, .7), (7.8, None, 37.2, .7), (6.2, None, -85.4, 2.3), (4.2, None, -88.8, 2.4), (2.2, None, -92.2, 2.6)]")
_q("AG1 = [(4.6, 92.6, .4), (10.6, 46.0, 1.3), (12.9, 21.4, 1.5), (11.4, -40.0, 1.9), (7.6, -92.6, 2.4), (6.2, -99.4, 2.6)]", "AG1 = [(8.6, 76.8, 1.57), (7.7, 82.6, 1.57), (6.7, 88.4, 1.57), (5.4, 95.2, 1.57), (4.4, 101.0, 1.57), (6.3, -97.0, 2.36), (5.5, -101.2, 2.36), (4.7, -105.4, 2.36), (3.9, -109.6, 2.36), (3.1, -113.8, 2.36)]")
_q("'for n in (2, 3, 4):  '", "'for n in ():  '"); _q("'z > ZB or z < -45'", "'z > ZB or z < -61.5'"); _q("W1 = [(4.7, -45.0), (7.2, -44.7), (12.4, -42.9), (13.2, -42.3)]", "W1 = [(5.2, -61.5), (7.4, -61.0), (8.8, -55.0), (10.2, -47.4), (13.2, -41.6)]"); _q("'for i in range(7, -1, -1)'", "'for i in range(6, -1, -1)'"); _q("W1 += [(12.0, 46.0)]", "W1 += [(12.6, 45.4)]")
_q("D1C = [(12.68, ZB)]", "D1C = [(13.42, ZB)]"); _q("[(4.6, -45.05)]", "[(5.1, -61.55)]"); _q("L.half(ZB, L.main_y(ZB)), 12.68", "L.half(ZB, L.main_y(ZB)), 13.42"); _q("zz = [ZB, 51.4, 49.8, 48.0, ze-.05]", "zz = [ZB, 51.0, 49.4, 47.4, ze-.05]"); _q("(12.5, ZB-.1)", "(13.25, ZB-.1)")
_q("for z in (2.0, 13.2, 24.6): A.rungs(sg*(14.6 if z < 10 else 14.2 if z < 20 else 13.5)", "for z in (-1.8, 10.4, 22.6): A.rungs(sg*(15.4 if z < 10 else 15.1 if z < 20 else 14.2)"); _q("(-41.4, -21.8, -11.4, 10.6, 21.8, 33.2, 43.4, 49.6)", "(-56, -44, -28.6, -16.8, 7.4, 19.6, 31.6, 43.4, 49.4)"); _q("(-43, -32, -15, -3, 8, 19, 30, 41, 46.6, 51)", "(-59, -50, -38, -21, -8, 4, 16, 28, 40, 46, 51)"); _q("z = -46+3.75*i", "z = -60+4.15*i")
_q("for x, z, _ in AG1[:3]:", "for x, z, _ in AG1[:5]:"); _q("for x, z, _ in AG1[4:]:", "for x, z, _ in AG1[5:]:"); _q("'barbette(F, 3, MD(0, -56.0)); barbette(F, 4, MD(0, -70.4))'", "'barbette(F, 3, MD(0, -70.9))'"); _q("'barbette(F, 0, FC(66.3)); barbette(F, 1, FC(51.9))'", "'barbette(F, 0, FC(61.3)); barbette(F, 1, FC(48.5))'")
_q("way((35.4, 40.4), (47, 47.8), (53, 60.0), (63, 74.5), (72, 90.4), (76, 95.6), (106, 125.6))", "way((35.4, 40.4), (47, 45.0), (53, 55.6), (63, 71.4), (72, 88.6), (76, 94.0), (106, 124.6))"); _q("way((-106.5, -126.1), (-80, -98.6), (-71, -78.4), (-63, -63.4), (-55, -51), (-45, -45.2))", "way((-106.5, -125.1), (-80, -98.6), (-71, -79.6), (-63, -76.4), (-55, -66), (-45, -61.8))"); _q("v-19.6 if v < -45 else v", "v-18.6 if v < -45 else v")
for a, b in (("125.4, i/60", "124.4, i/60"), ("124.4, i/50", "123.4, i/50"), ("lerp(-125.4, ZB", "lerp(-124.4, ZB"), ("strake(F, sg, -117, -45", "strake(F, sg, -117, -61"), ("(58, 68, 78, 88, 99, -50, -62, -74, -86, -98, -109)", "(58, 68, 78, 88, 98, -64, -75, -86, -98, -109)"), ("v, zc, R = .6, -94.0, 4.2", "v, zc, R = .6, -93.0, 4.2"), ("one_anchor(F, sg, 110.6, 5.6); one_anchor(F, sg, 106.0, 5.5, 1.05)", "one_anchor(F, sg, 109.6, 5.6); one_anchor(F, sg, 105.0, 5.5, 1.05)"), ("(5.8, 6.8, 8.0, 9.5, 11.2, 12.8, 14.4, 16.0, 17.8)", "(5.9, 6.9, 8.2, 9.7, 11.4, 13.0, 14.6, 16.2, 18.0)"), ("fuso_for_amagi", "fuso_for_yumihari")): _q(a, b)
# the parts of the Mutsu and the Nagato, stood before her No.3; the tall mast without the Nagato's long boom
_q("{float(m[0])+7.5:.2f}", "{float(m[0])-13.0:.2f}"); _q("MZ = -8.25", "MZ = -28.75"); _q("('(1.75, .0), (1.75, .04), (1.6, .05)', '(2.4, .0), (2.4, .05), (2.25, .06)'), ", ""); _q("'HAG[3]; R = 4.0'", "'HAG[3]; R = 3.12'"); _q("('(-5.6, 12.5, .6)', '(-5.9, 12.5, 7.6)'), ('c.x+e, AM, c.z', 'c.x+e, FC(6), c.z')", "('    a, b = Vector((-.5, 12.6', '    return\\n    a, b = Vector((-.5, 12.6')")
_q("_shift('underwater'", "_r(\"; cowl(F, sg*7.6, U(7.6, 34.4), 34.4, 0, .34, 1.8)\", '')\n_shift('underwater'")
_n = types.ModuleType('amagi_for_yumihari'); _n.__file__ = _pa; exec(compile(_t, _pa, 'exec'), _n.__dict__)
globals().update({k: v for k, v in _n.__dict__.items() if not k.startswith('__')})
DZ = -3.3                                                                              # how far abaft the Amagi's her bridge stands
FZ_, FT_ = 9.6, 23.2; GL = 15.6
A2 = [(ab.A25[0][0], ab.A25[0][1], ab.A25[0][2]+DZ, 1.9), (ab.A25[1][0], ab.A25[1][1], ab.A25[1][2]+DZ, 1.7), (4.6, GL, 2.4, 1.9)]
SEATS[:] = [q for q in SEATS if not q[1].startswith('Twin25')]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A2): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
SEATS.append(('aa25t', 'Triple25_C', 0, MD(0, -96.4)+.03, -96.4, pi))
SHEET.clear(); SHEET.update({'main': ['t41'], 'sec': ['c14'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Eight 12.7 cm/40 Type 89 twins in their shields, four a side: abreast her tower bridge, two', 'abreast her funnel, and abreast her after tower.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Fifteen triple 25 mm Type 96: four a side in one long tub at the foot of her bridge, and', 'seven in a wide V on her quarterdeck.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Six pairs, up her tower bridge and at the after end of her funnel.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And twenty singles: five a side down her forecastle, and a narrow V of ten right aft.'])]})
FIT.update(seed=47)
VIEWS.update({'funnels': ((44, 28, 30), (0, 14, 6), 50), 'funnelf': ((-30, 26, -16), (0, 13, 8), 50), 'mid': ((90, 15, -6), (0, 12, -6), 34), 'waist': ((-34, 26, -34), (0, 9, -14), 50), 'after': ((-34, 26, -64), (0, 13, -34), 46), 'aftp': ((30, 28, -10), (0, 14, -34), 46), 'gunaft': ((24, 26, -96), (0, 8, -62), 46), 'foot': ((26, 18, 60), (6, 10, 32), 46), 'air': ((26, 24, -2), (0, 8, -18), 50), 'turrets': ((26, 24, 102), (0, 9, 54), 42)})


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -61 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear(); _L0.clear()
    for f in (underwater, on_side, casemates, forecastle, waist): f(out)
    B = []; ab.tower(B)
    def back(q):
        if isinstance(q, (tuple, list)): return (q[0], q[1], q[2]+DZ) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in B: p.V = [(x, y, z+DZ) for x, y, z in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    out += B
    for f in (funnel, after_tower, mainmast, aircraft_deck, boats, quarterdeck, rigging): f(out)
    LAMPS.extend(_L0); x, z = ab.SL; LAMPS.extend(('sl_jpn110', s*x, ab.PB+.68, z+DZ, s) for s in (1, -1))
    return out, stand(out, SEATS, KINDS, crease_by={'t41': 32, 'c14': 30, 'h127t': 34})


# ---- her open deck ------------------------------------------------------------------------------------------------------------------------------------------------------------
def long_tub(A, s):
    """The one tub her four triples a side stand in along the foot of the bridge: a raised plate in echelon with them, a plated screen all round it, open at its after end."""
    o = rnd([(8.7, 24.6), (12.4, 24.6), (13.1, 26.4), (12.5, 31.4), (11.6, 35.0), (10.2, 38.4), (8.4, 39.6), (6.2, 39.4), (5.7, 37.6), (6.6, 34.6), (7.8, 31.6), (8.3, 28.4)], 1); q = S_(o, s); v = FC(30)+.16
    A.prism(q, v-.4, v-.002, 'grey', top=False); A.prism(q, v-.002, v, 'deck', bottom=False); tread(A, q, v, .7); w = S_([p for p in o if not (p[0] < 9.2 and p[1] < 27)], s); i = max(range(len(w)-1), key=lambda i: math.dist(w[i], w[i+1])); w = w[i+1:]+w[:i+1] if math.dist(w[i], w[i+1]) > 2.4 else w; screen(A, w, v-.35, v+1.05, .8, plates=True)
    for x, _, z, _ in A3[:4]: A.lathe([(1.15, 0), (1.15, .05), (1.05, .07), (0, .07)], s*x, U(x, z)+.0, z, 'y', 36, 'grey'); A.locker(s*(x-1.7), v, z-1.5, .8, .75, .45, s*1.0, 'grey')


def waist(out):
    A = P('Waist'); A.crease = 34; out.append(A); barbette(A, 2, FC(-55.1))
    for s in (1, -1):
        long_tub(A, s)
        for x, _, z, _ in A3[4:]: tub(A, x, z, MD(x, z), 1.98, s, .4, pi+.9)
        if s > 0: v = MD(0, -96.4); A.lathe([(2.02, -.3), (2.02, .02), (1.1, .021), (1.1, .05), (1.0, .07), (0, .07)], 0, v-.02, -96.4, 'y', 40, 'grey'); screen(A, ring_of(0, -96.4, 1.98, .75, 2*pi-.75, 28), v-.05, v+1.05, .8, plates=True); lockers(A, 0, v, -96.4, 1.98, 5, 1.2, 2*pi-1.2, .6, .55)
        for x, v, z in HAG[1:3]:
            b = U(x, z); A.lathe([(2.35, b-v-.12), (2.35, -.05), (2.28, 0), (0, 0)], s*x, v, z, 'y', 52, 'grey'); A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 44, 'grey'); A.bolts(26, 2.05, s*x, v, z, r=.022)
            for q in ([(-1.9, -3.0), (1.3, -3.0), (2.3, -2.2)], [(2.3, 2.2), (1.3, 3.0), (-1.9, 3.0)]): screen(A, S_([(x+a, z+c) for a, c in q], s), b-.05, b+1.05, .8, plates=True)
            lines_on(A, S_([(x+2.3, z-2.1), (x+2.3, z+2.1)], s), U, every=1.2)
            for c in (-2.5, 2.5): [A.locker(s*(x+a), b, z+c, .85, .85, .5, 0 if c < 0 else pi, 'grey') for a in (-1.2, -.1)]
        for x, z, r, h in ((11.4, 21.0, .4, 1.1), (10.0, 2.6, .36, 1.0), (4.6, -7.6, .4, 1.1), (12.8, -10.4, .36, 1.0), (11.6, -18.2, .4, 1.1), (12.2, -29.8, .34, .95), (4.6, -38.6, .42, 1.1), (8.0, -40.4, .36, 1.0), (6.8, -45.6, .4, 1.1), (7.2, -59.2, .34, .95), (4.0, -44.0, .34, .95), (11.4, 43.0, .36, 1.0)): mushroom(A, s*x, U(x, z), z, r, h)
        cowl(A, s*9.0, U(9, 16), 16.0, 0, .36, 2.0); cowl(A, s*5.6, U(5.6, -41), -41.4, pi, .34, 1.8); cowl(A, s*8.8, U(8.8, -36), -36.4, pi, .34, 1.8)
        for x, z in ((9.6, 13.0), (12.4, -21.0), (9.4, -33.2), (5.0, -46.8), (8.4, 42.6), (10.2, -15.4)): hatch(A, s*x, U(x, z), z, .95, 1.4)
        hosereel(A, s*9.4, U(9.4, -9), -9.0, s*pi/2, .42, .66); hosereel(A, s*7.4, U(7.4, -37), -37.4, s*pi/2, .42, .66); hosereel(A, s*8.6, U(8.6, 19), 17.8, s*pi/2, .42, .66)
        for z in (16.4, 2.4, -16.6, -28.4, -46.0): bitt(A, s*(13.4 if z > 0 else 13.3 if z > -40 else 9.4), U(12, z), z, 0, .14, .44, .72)
        raft_flat(A, s*8.4, U(8.4, -45)+.24, -44.0, 1.5, 2.7, .18); raft_flat(A, s*11.4, U(11, -39)+.24, -37.6, 1.5, 2.7, .18); A.box(1.6, .95, .75, s*10.6, U(10.6, -26)+.5, -26.0, .05, 'grey', RY(pi/2)); us.paravane(A, s*10.2, U(10, 42)+.5, 43.0, pi)


# ---- her funnel ----------------------------------------------------------------------------------------------------------------------------------------------------------------
def funnel(out):
    """Two uptakes that rise out of low houses fourteen metres apart, lean in to each other over the deck and meet in one long stack: plate laps round each leg and round the stack, a stiffened web across the crotch, a cowled lip."""
    A = P('Funnel'); A.crease = 34; out.append(A); N = 72; hw = 2.75; YJ = 12.9; LEG = [(9.4, 17.0, 2.15, 2.6), (10.6, 15.9, 2.4, 2.8), (11.8, 14.6, 2.65, 3.1), (YJ, 13.3, hw, 3.35)]; LEGA = [(9.0, -.4, 2.15, 3.0), (10.4, 1.6, 2.4, 3.1), (11.7, 4.0, 2.65, 3.25), (YJ, 5.9, hw, 3.35)]; HL = 7.05
    legs = {}
    for nm, G, o, kh in (('f', LEG, [(1.5, 13.4), (2.6, 13.8), (3.0, 14.8), (3.0, 19.4), (2.4, 20.6), (1.4, 21.0)], 9.4), ('a', LEGA, [(1.5, -5.0), (2.6, -4.6), (3.0, -3.4), (3.0, 2.4), (2.6, 3.6), (1.5, 4.0)], 9.0)):
        plinth(A, o, kh); C = curve([(y, z) for y, z, _, _ in G], 5); m = len(C); wl = lambda t: (lerp(G[0][2], hw, min(1, t*1.4)), lerp(G[0][3], 3.35, t)); R_ = []
        for i, ((y, z), a) in enumerate(C): w, l = wl(i/(m-1)); a *= 1-i/(m-1); R_.append([(x, y-q*math.sin(a)*.6, z+q) for x, q in oval(w, l, N, .3)])
        A.loft([[(x*1.12, kh-.02, z+(q-z)*1.1) for (x, _, q) in R_[0]], [(x*1.12, kh+.25, z+(q-z)*1.1) for (x, _, q) in R_[0]]], 'grey', caps=False) if False else A.loft([[(x*1.1, kh-.02, G[0][1]+(q-G[0][1])*1.1) for x, _, q in R_[0]], [(x*1.1, kh+.2, G[0][1]+(q-G[0][1])*1.1) for x, _, q in R_[0]], R_[0]], 'grey', caps=False)
        A.loft(R_, 'grey', caps=False); [A.tube([(x*1.008, y, z) for x, y, z in R_[i]], .035, 5, 'grey', closed=True) for i in range(2, m, 3)]; [A.tube([(R_[i][j][0]*1.006, R_[i][j][1], R_[i][j][2]) for i in range(m)], .02, 4, 'grey') for j in range(0, N, 8)]; legs[nm] = R_
    base = oval(hw, HL, N, .2); r = lambda k, y, up=0.0: [(x*k, y+up*max(0, (q/HL-.35)/.65)**1.6, FZ_+q*(1+(k-1)*hw/HL)) for x, q in base]; T_ = FT_
    # the belt where they join, the web in the crotch with its lightening holes
    A.loft([r(1.0, YJ-.55), r(1.045, YJ-.45), r(1.045, YJ+.1), r(1.0, YJ+.2)], 'grey', caps=False); A.prism([(p[0], p[2]) for p in r(1.0, 0)], YJ-.56, YJ-.5, 'grey')
    for s in (1, -1):
        A.push(T(s*(hw-.12), 0, 0)); ho = lambda c, y, R0: [(c+R0*math.cos(t), y+R0*math.sin(t)) for t in [2*pi*j/14 for j in range(14)]]; o = [(6.3, YJ-.5), (12.9, YJ-.5), (13.1, 10.9), (11.4, 11.6), (9.7, 11.9), (7.9, 11.6), (5.6, 10.6)]; A.side(o[::1], .07, 0, mat='grey'); A.pop(); A.tube([(s*(hw-.1), y, z) for z, y in o[2:]], .05, 6, 'grey')
        for z in (7.9, 9.7, 11.4): A.beam((s*(hw-.05), YJ-.5, z), (s*(hw-.05), 11.65, z), .1, .1, 'grey')
    A.loft([r(1.0, YJ), r(1.0, T_-1.6)], 'grey', caps=False); A.loft([r(1.0, T_-1.6), r(1.012, T_-1.6), r(1.012, T_-.35, .9), r(1.07, T_-.2, .95), r(1.07, T_, 1.0), r(.97, T_, 1.0), r(.95, T_-.12, .9), r(.94, T_-4.0)], 'black', caps=False); A.prism([(p[0], p[2]) for p in r(.94, 0)], T_-4.0, T_-3.95, 'black'); [A.tube(r(k, y, u), t, 6, 'black', closed=True) for k, y, u, t in ((1.02, T_-1.6, 0, .05), (1.075, T_-.1, .97, .06))]
    for y in run_(YJ+1.5, T_-2.0, 1.45): A.loft([r(1.0, y-.09), r(1.03, y-.05), r(1.03, y+.05), r(1.0, y+.09)], 'grey', caps=False)
    for i, y in enumerate(run_(YJ+.2, T_-2.2, 1.45)): [A.tube([(base[j][0]*1.004, v, FZ_+base[j][1]*1.002) for v in (y, min(T_-1.65, y+1.35))], .014, 4, 'grey') for j in range(i % 2*3, N, 6)]
    # her mouth: plates across it, one along it, the cage of bars bowed over it from end to end
    top_ = lambda q: T_+1.0*max(0, (q/HL-.35)/.65)**1.6; W = lambda q: hw*.94*max(0, 1-(abs(q)/HL)**6)**(1/2)
    for e in run_(-HL*.86, HL*.86, 1.1): A.beam((-W(e), T_-.5, FZ_+e), (W(e), T_-.5, FZ_+e), .05, .3, 'black'); A.tube([(W(e)*math.sin(a), top_(e)+.7*math.cos(a), FZ_+e) for a in [lerp(-pi/2, pi/2, j/10) for j in range(11)]], .032, 6, 'black')
    for x in (-1.6, 0, 1.6): A.beam((x, T_-.5, FZ_-HL*.92), (x, T_-.5, FZ_+HL*.92), .05, .3, 'black'); A.tube([(x, top_(q)+.7*math.sqrt(max(0, 1-(x/2.6)**2))*min(1, (HL-abs(q))/1.2), FZ_+q) for q in [HL*.95*j/12 for j in range(-12, 13)]], .032, 6, 'black')
    # pipes: a sheaf up the after leg and the after end, more up the flanks and before it, each with its clips
    on = lambda s, z, d: (s*(hw*max(0, 1-(abs(z-FZ_)/HL)**10)**.1+d), z)
    for s in (1, -1):
        for z, rr, e in ((4.2, .16, 1.6), (5.0, .12, .8), (12.8, .15, 1.3), (14.0, .12, .5)): x, z = on(s, z, rr+.08); steam(A, [(x*.92, 9.6, z+(-3.2 if z < 9 else 2.0)), (x*.97, 11.4, z+(-1.2 if z < 9 else .9)), (x, YJ+.4, z), (x, 18.0, z), (x, T_-1.0+e, z)], rr, .5, 2.4)
        for x, rr, e in ((.55, .16, 1.8), (1.3, .13, 1.0)): q = FZ_-HL-rr-.08; steam(A, [(s*x, 9.3, -4.2), (s*x, 10.6, -2.2), (s*x, 12.2, 1.2), (s*x, YJ+1.0, q), (s*x, 18.0, q), (s*x, T_-1.0+e, q)], rr, .5, 2.4)
        # the sirens before it on their shelf
        A.lathe([(.12, 0), (.12, .35), (.2, .6), (.2, .7), (0, .7)], s*.7, 19.6, FZ_+HL+.45, 'y', 14, 'brass'); A.tube([(s*.7, 18.2, FZ_+HL+.1), (s*.7, 19.6, FZ_+HL+.45)], .05, 7, 'grey')
        A.tube([(s*2.7, 10.2, 8.6), (s*4.9, GL-.12, 9.6)], .11, 10, 'grey') if False else [A.tube([(s*hw, YJ+.1, z), (s*4.6, GL-.12, z)], .1, 10, 'grey') for z in (4.4, 9.6, 14.6)]
        x, z = 4.5, 11.8; A.lathe([(.72, 0), (.72, .1), (.55, .18), (.55, .75), (.72, .84), (.72, .92), (0, .92)], s*x, GL, z, 'y', 34, 'grey'); _L0.append(('sl_jpn110', s*x, GL+.92, z, s)); tb.lamp_sight(A, s*4.4, GL, 8.8, s*1.4); mb.hooded(A, s*4.3, GL, 6.2, s*pi/2); A.locker(s*3.4, GL, 14.6, .9, .7, .42, s*pi/2, 'grey'); big_glasses(A, s*3.6, GL, 16.6, s*.6, .12); A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*A2[2][0], GL-.02, A2[2][2], 'y', 30, 'grey')
    A.box(1.9, .06, .7, 0, 19.55, FZ_+HL+.4, .01, 'dark'); o = [(0, .4), (2.6, .4), (5.0, 1.0), (6.0, 2.4), (5.5, 4.4), (5.3, 6.4), (5.2, 9.6), (5.6, 11.8), (5.2, 14.0), (4.8, 16.0), (3.4, 17.9), (0, 18.2)]; gallery(A, o, GL, None, FZ_)
    with A.at(T(-hw-.06, 0, FZ_+1.4) @ RY(-pi/2)): fn.cage(A, T(0, 0, 0), GL+.1, T_-.2, .42, .16, True)


# ---- the deck for her aeroplanes ---------------------------------------------------------------------------------------------------------------------------------------------------
CATP = (0.0, 7.9, -19.3)
def aircraft_deck(out):
    """Between her funnel and her after tower: the catapult's column in a ring of plate, rails for the trolleys down either side with a turntable at each end, the crane at the deck's edge."""
    A = P('Aircraft_Deck'); A.crease = 34; out.append(A); x, h, z = CATP; b = FC(z)+.1; h -= b; A.lathe([(2.3, -.1), (2.3, .06), (1.7, .07), (1.7, .16), (1.45, .24), (1.4, h-.3), (1.55, h-.2), (1.55, h), (0, h)], x, b, z, 'y', 48, 'grey'); A.bolts(30, 2.05, x, b+.06, z, r=.026)
    for s in (1, -1):
        for e in (-.5, .5): A.tube([(s*7.4+e, U(7.4, z_)+.05, z_) for z_ in (-25.6, -17, -8.6)], .045, 4, 'dark')
        for z_ in (-24.6, -10.0): A.lathe([(1.35, 0), (1.35, .06), (1.2, .09), (0, .09)], s*7.4, U(7.4, z_), z_, 'y', 44, 'grey'); A.ring(1.0, .035, s*7.4, U(7.4, z_)+.09, z_, 'y', 44, 5, 'dark')
        for z_ in (-20.4, -14.4):                                                            # the trolleys on them, empty
            v = U(7.4, z_)+.1; [A.beam((s*7.4+e, v+.22, z_-1.1), (s*7.4+e, v+.22, z_+1.1), .1, .14, 'grey') for e in (-.5, .5)]; [A.beam((s*7.4-.5, v+.24, z_+e), (s*7.4+.5, v+.24, z_+e), .09, .1, 'grey') for e in (-.8, 0, .8)]; [A.lathe([(.12, -.05), (.12, .05), (0, .06)], s*7.4+e, v+.1, z_+c, 'x', 12, 'dark') for e in (-.5, .5) for c in (-.8, .8)]; [A.beam((s*7.4+e*.5, v+.3, z_+c), (s*7.4+e*.85, v+.75, z_+c), .07, .09, 'grey') for e in (-1, 1) for c in (-.7, .7)]
        A.locker(s*3.2, U(3, -27), -26.4, 1.2, .8, .5, 0, 'grey'); fn.wire_reel(A, s*4.4, U(4.4, -9.6), -9.6, pi/2)
    x = -11.8; ijn_crane(A, x, U(11.8, -24)-.02, -27.0, -.04, 8.4, 11.6, .3)


def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        x, z = 5.6, 3.6; v = U(x, z); fn.chocks(A, s*x, v, z, 11.0, 2.7, 1.45, 0, .5); (fn.motor_boat(A, s*x, v+.5, z, 0, 11.0, 2.7, 1.45) if s > 0 else seabee(A, s*x, v+.5, z, 11.0, 2.7, 1.45))
        x, z = 8.4, 3.0; v = U(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.2, .95, 0, .5); fn.open_boat(A, s*x, v+.5, z, 9.0, 2.2, .95, 0, power=s < 0, oars=s > 0, nested=(6.4, 1.6, .65) if s > 0 else None)
        x, z = 11.0, -44.6; v = L.main_y(z); fn.chocks(A, s*12.2, v, z, 9.0, 2.35, .95, 0, .5); fn.open_boat(A, s*12.2, v+.5, z, 9.0, 2.35, .95, 0); [fn.davit(A, s, s*13.7, v-.05, z+e, 1.9, 4.0, foot=None) for e in (-3.4, 3.4)]


def rigging(out):
    w = P('Rigging'); out.append(w); Y = ab.YD+.1
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for s in (1, -1):
        for x0, x1 in ((9.3, 8.6), (7.4, 6.4), (5.6, 4.2)): aerial((s*x0, Y, 28.4+.28*(9.3-x0)), (s*x1, 30.9, MZ), 1.2)
        for t in (.3, .42, .54, .66, .78, .9): x, z = lerp(3.3, 9.6, t), lerp(30.1, 28.3, t); w.rod((s*x, Y-.45, z), (s*(3.6+1.9*t), ab.PA+1.1, 24.1-1.4*t), .009, 3, 'rail')
        w.rod((s*.3, 30.2, MZ-.4), (s*11.4, U(11.4, -32), -33.4), .018, 4, 'rail'); w.rod((s*.3, 30.2, MZ+.2), (s*12.8, U(12.8, -25), -25.4), .018, 4, 'rail'); w.rod((s*.05, 41.0, MZ-1.2), (s*8.4, 31.05, MZ), .012, 4, 'rail')
        for z0, z1 in ((FZ_+5.4, 19.4), (FZ_-5.4, -7.6)): w.rod((s*2.8, FT_-1.8, z0), (s*10.4, U(10, z1), z1), .012, 4, 'rail')
    b = MD(0, 123.0)+7.0; w.tube([(0, 41.0, MZ-1.3)]+[(0, lerp(41.0, 11.4, t)-5.0*t*(1-t), lerp(MZ-1.3, -121.0, t)) for t in (.25, .5, .75)]+[(0, 10.6, -121.6)], .012, 4, 'rail'); w.tube([(0, lerp(42.0, b, t)-4.0*t*(1-t), lerp(29.1, 123.4, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(40.6, 41.4, t)-4.0*t*(1-t), lerp(MZ-1.2, 28.7, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')

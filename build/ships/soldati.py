# RN Soldati (Remodeled)
"""Steel Currents: Naval Battles. RN Soldati, the Regia Marina's fleet destroyers of 1937
to 1942, with the third twin 120 mm amidships: three gunhouses, two triple banks of tubes,
Breda 20 mm and 13.2 mm, one broad raked funnel.

Her arrangement is read off the owner's reference pictures of her, each station and height
worked out from two views at once (README); her hull, her fittings and every face are drawn
here. Her searchlight, on her control tower, is the game's own (shared/lampSeats.js)."""
from regia_dd import *
from soldati_lines import L, STATIONS, STERN
from parts import anchor, bilge_keel, rudder
from usn_cruiser import pole

FD = lambda x, z: L.deck(x, z, False)                           # her forecastle deck, carried on aft as the top of her midship house
MD = lambda x, z: L.deck(x, z, True)                            # her main deck
ED = lambda z: L.edge(z)
BR = 14.5                                                       # where her forecastle ends at her side
BD = 4.5                                                       # the deck over her midship house
B1, WG = 8.44, 6.2                                               # her bridge's deck; the wings round it
P2, P3 = 4.55, 5.0                                              # the platforms of her second and third guns
G1, G2, G3 = 35.0, -14.3, -34.85
T1, T2 = -3.55, -21.05

SEATS = [('t120i', 'Gun_1', 0, FD(0, G1)+.03, G1, 0), ('t120i', 'Gun_2', 0, P2+.03, G2, 0), ('t120i', 'Gun_3', 0, P3+.03, G3, pi),
         ('tt3i', 'Tubes_1', 0, MD(0, T1)+.06, T1, 0), ('tt3i', 'Tubes_2', 0, MD(0, T2)+.06, T2, 0)]
TUB = (2.95, 19.17, 1.33, 8.06)                                  # the machine guns' tubs in her wings: x, z, radius, floor
SP = (3.02, 3.5, 1.5, 4.14)                                   # the twenties' at her midship house
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS += [('aa20d', f'Breda_{s}1', sg*3.9, FD(3.9, 15.9)+.02, 15.9, sg*.5), ('aa20d', f'Breda_{s}2', sg*SP[0], SP[3]+.02, SP[1], sg*pi/2), ('mg13i', f'MG_{s}', sg*TUB[0], TUB[3]+.02, TUB[1], sg*.6)]

SHEET = dict(main=['t120i'], aa=[
    ('aa20d', '20 mm/65 Breda', 20, .18, 1800, 'aa20', (-.175, 1.48), ['Four twin 20 mm/65 Breda: at her deck edges abreast her bridge, and in tubs beside', 'her midship house.']),
    ('mg13i', '13.2 mm Breda', 13.2, .12, 1400, 'mg', (-.175, 1.4), ['And two twin 13.2 mm Breda in the tubs of her bridge wings.'])])
FIT = dict(seed=1937, dense=1.9, bridges=('Bridge', 'Tower'))
VIEWS = {'bow': ((34, 15, 88), (0, 5, 14), 34), 'quarter': ((-36, 17, -88), (0, 4, -14), 34), 'port': ((140, 8, 0), (0, 7, 0), 45), 'top': ((0, 150, 0), (0, 0, .01), 40),
         'bridge': ((16, 15, 44), (0, 8, 21), 34), 'bridgeaft': ((-17, 18, 0), (0, 9, 17), 38), 'waist': ((18, 13, -4), (0, 5, 2), 46), 'mid': ((16, 12, -4), (0, 4.5, -14), 46), 'aft': ((15, 12, -48), (0, 5, -32), 38), 'stern': ((11, 8, -66), (0, 3, -48), 36), 'fcsl': ((10, 11, 62), (0, 5, 44), 38), 'under': ((22, -11, -78), (0, -1.5, -42), 36), 'mast': ((14, 20, 30), (0, 17, 14), 42)}


def arc_(x, z, r, a0, a1, n=12): return [(x+r*math.sin(lerp(a0, a1, i/n)), z-r*math.cos(lerp(a0, a1, i/n))) for i in range(n+1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=28, up=8, across=12); H.crease = 40; out.append(H)
    dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    underwater(out); weather(out); house_(out); bridge(out); tower(out); funnel(out); guns_(out); after(out); aloft(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t120i': 30})


# ---- below her waterline --------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K)
    bilge_keel(K, L, -19, 15, y=lambda z: -2.5, d=.3)
    K.side([(-37.5, -3.05), (-34, -3.58), (-31, -3.62), (-31, -3.3), (-34, -3.2), (-37.5, -2.8)], .3, 0, mat='hull', c=.06)
    for sg in (1, -1):
        A, B = Vector((sg*1.55, -2.2, -35.5)), Vector((sg*1.9, -2.62, -49.2)); K.tube([A, B], .13, 14, 'hull'); u = (B-A).normalized(); at = lambda z: A+(B-A)*((z-A.z)/(B.z-A.z))
        K.tube([at(-36.5)+Vector((0, .12, 0)), at(-39.5)+Vector((0, .05, 0)), at(-42), at(-42.6)], .25, 16, 'hull')
        for z in (-47.9,):
            c = at(z); K.tube([c-u*.55, c-u*.45, c+u*.45, c+u*.55], .23, 16, 'hull')
            for X in (1.05, 2.75): e = Vector((sg*X, 0, c.z+.15)); e.y = next((v for v in [c.y+.02*k for k in range(300)] if L.half(e.z, v) > X+.05), -1.2)+.25; foil(K, c, e, .6, .09)
    rudder(K, [(-3.35, -50.3), (-2.4, -49.95), (-1.35, -49.75)], [(-3.35, -52.0), (-2.4, -52.35), (-1.35, -52.25)], .34); K.lathe([(.24, -1.6), (.24, -1.0)], 0, 0, -50.6, 'y', 18, 'hull')


def deck_gear(F, pts, y): pass


# ---- her decks -------------------------------------------------------------------------------------------------------
def weather(out):
    F = P('Hull_Fittings'); out.append(F)
    for q in (L.top, L.low):
        s = [(x+.008, y+.01, z) for x, y, z in q if not (q is L.low and z > BR+.1)]; [F.tube([(sg*x, y, z) for x, y, z in s], .04, 6, 'grey') for sg in (1, -1)]
    F.tube([(0, y, 55-f+.01) for y, f in ((-3, 4.8), (-1, 4.18), (1.58, 3.3), (3.34, 2.5), (4.85, 1.68))], .05, 8, 'hull')
    # the slope of her side down from her forecastle to her main deck
    for sg in (1, -1):
        z0, z1 = BR, BR-2.1; n = 7; V = []
        for i in range(n+1): z = lerp(z0, z1, i/n); t = i/n; y1 = lerp(FD(5, z0), MD(5, z1)+.12, t*t*(3-2*t)); V += [(sg*ED(z0-.01 if i == 0 else z), MD(5, z)-.03, z), (sg*(L.half(z, y1)), y1, z), (sg*(L.half(z, y1)-.07), y1, z), (sg*(ED(z)-.07), MD(5, z)-.03, z)]
        F.add(V, [(4*i+a, 4*i+(a+1) % 4, 4*i+4+(a+1) % 4, 4*i+4+a) for i in range(n) for a in range(4)]+[(0, 1, 2, 3), (4*n+3, 4*n+2, 4*n+1, 4*n)], 'hull'); F.tube([V[4*i+1] for i in range(n+1)], .035, 6, 'grey')
    F.prism([(5.0, BR), (3.1, BR), (3.1, BR-.06), (5.0, BR-.06)], MD(4, BR)-.05, FD(4, BR)-.01, 'grey'); F.prism([(-5.0, BR), (-3.1, BR), (-3.1, BR-.06), (-5.0, BR-.06)], MD(4, BR)-.05, FD(4, BR)-.01, 'grey')
    # her jackstaff, raked forward, its stay
    a, b = (0, 4.95, 52.55), (0, 9.12, 53.95); F.tube([a, b], .05, 8, 'grey'); F.tube([b, (0, 9.2, 53.98)], .075, 8, 'grey'); F.beam((0, 6.35, 53.02), (0, 4.95, 50.95), .05, .05, 'grey'); F.cube(.2, .06, .3, 0, 4.98, 52.5, 'grey')
    # the bow chock in her eyes; her anchors in the cut of her deck's edge, housed under a rounded hood
    for sg in (1, -1):
        F.tube([(sg*.16, 4.98, 53.0), (sg*.34, 5.2, 52.75), (sg*.5, 5.2, 52.35), (sg*.66, 4.98, 52.0)], .055, 8, 'grey')
        z = 49.75; x = L.half(z, 4.35); a = math.atan2(L.half(z-.6, 4.35)-L.half(z+.6, 4.35), 1.2); flare = math.atan2(L.half(z, 4.7)-L.half(z, 3.7), 1.0)
        n, m = 14, 8; V = []                                    # the bolster: a half cone from her deck's edge down to the pipe, faired into her side
        for j in range(m+1):
            t = j/m; y = lerp(FD(x, z)+.01, 3.3, t); w = lerp(1.15, .42, t**.8); o = .42*(1-t)**.7+.1
            for i in range(n+1): u = -1+2*i/n; zz = z+w*u; V.append((sg*(L.half(zz, min(y, FD(x, zz)-.02))-.012+o*max(0, 1-u*u)**.55), y, zz))
        F.add(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i)[::sg] for j in range(m) for i in range(n)], 'hull'); F.add(V[:n+1]+[(sg*(L.half(z+1.15*(-1+2*i/n), 4.7)-.3), FD(x, z)+.01, z+1.15*(-1+2*i/n)) for i in range(n+1)], [(i, i+1, n+2+i, n+1+i)[::-sg] for i in range(n)], 'deck'); F.tube(V[:n+1], .05, 8, 'grey'); F.tube(V[-n-1:], .06, 8, 'hull')
        anchor(F, L, z, 3.2, .6) if sg > 0 else None
    # the cables, their holders, stoppers and pipes; her capstan's hatch coamings either side
    for sg in (1, -1):
        c = (sg*.78, 45.75); y = FD(*c)
        F.lathe([(.5, -.02), (.5, .05), (.4, .07), (.28, .16), (.22, .36), (.25, .5), (.46, .58), (.48, .66), (.44, .71), (.2, .76), (0, .77)], c[0], y, c[1], 'y', 28, 'grey')
        for k in range(8): t = 2*pi*k/8; F.beam((c[0]+.24*math.cos(t), y+.18, c[1]+.24*math.sin(t)), (c[0]+.3*math.cos(t), y+.5, c[1]+.3*math.sin(t)), .045, .045, 'grey')
        h = (sg*1.62, 49.2); n = 9; F.cable([(lerp(h[0], sg*1.05, i/n), FD(lerp(h[0], sg*1.05, i/n), lerp(h[1], c[1], i/n))+.06, lerp(h[1], c[1], i/n)) for i in range(n+1)], .034)
        F.cable([(sg*.52, y+.07, c[1]), (sg*.5, y+.07, 47.1), (sg*.42, y+.05, 47.55)], .034); F.lathe([(.16, 0), (.16, .16), (.22, .2), (.22, .25), (0, .28)], sg*.4, FD(.4, 47.7), 47.7, 'y', 14, 'grey')
        F.box(.22, .2, .46, sg*1.35, FD(1.3, 47.9)+.12, 47.9, .03, 'grey'); F.beam((sg*1.35, FD(1.3, 47.9)+.2, 47.9), (sg*1.35, FD(1.3, 47.9)+.42, 47.7), .04, .04, 'dark'); F.lathe([(.22, 0), (.22, .08), (.15, .13), (.1, .13), (.1, .02), (0, .02)], sg*1.62, FD(1.6, 49.25), 49.25, 'y', 16, 'grey')
        F.box(.3, .3, .5, sg*.14, FD(0, 46.9)+.15, 46.9, .03, 'grey') if sg > 0 else None
        hatch(F, sg*1.82, FD(1.8, 43.35)-.02, 43.35, .62, .78, sg*.25, .16)
        # the breakwater, its ribs and rounded wings
        q = [(3.98, 38.0), (3.5, 38.4), (2.85, 38.9), (2.1, 39.38), (1.25, 39.83), (.45, 40.12), (0, 40.17)]; q = [(sg*a, b_) for a, b_ in q]
        hb = lambda x: .45+.7*max(0, 1-(abs(x)/4.35)**2); V = []
        for (x, z_) in q: V += [(x, FD(x, z_)-.04, z_), (x*1.005, FD(x, z_)+hb(x), z_+.16), (x*1.005, FD(x, z_)+hb(x), z_+.12), (x, FD(x, z_)-.04, z_-.05)]
        F.add(V, [(4*i+a_, 4*i+(a_+1) % 4, 4*i+4+(a_+1) % 4, 4*i+4+a_) for i in range(len(q)-1) for a_ in range(4)]+[(0, 1, 2, 3)], 'grey'); F.tube([V[4*i+1] for i in range(len(q))], .035, 6, 'grey')
        for i in range(len(q)-1):
            for t in (.15, .65): x, z_ = lerp(q[i][0], q[i+1][0], t), lerp(q[i][1], q[i+1][1], t); F.side([(z_-.02, FD(x, z_)-.02), (z_-.5, FD(x, z_)-.02), (z_+.1, FD(x, z_)+hb(x)-.06)], .035, x, mat='grey', c=.006)
        for x, z_ in ((3.02, 41.45), (4.1, 36.3), (3.95, 31.7)): vent_goose(F, sg*x, FD(x, z_)-.02, z_, .62, .15, sg*.2)
        coil(F, sg*.95, FD(.95, 41.2)-.02, 41.2, sg*.5, .78); coil(F, sg*3.3, FD(3.3, 40.2)-.02, 40.2, sg*.25, .78); coil(F, sg*2.9, FD(2.9, 29.0)-.02, 29.0, sg*.5, .7)
        # bitts, chocks along both her decks
        for z_ in (35.0, 50.9 if False else 44.2, 20.9): a = math.atan2(ED(z_-.4)-ED(z_+.4), .8); bitt(F, sg*(ED(z_)-.42), FD(ED(z_)-.42, z_)-.01, z_, -sg*a, .12, .42, .52)
        for z_ in (1.55, -14.2, -22.6, -39.4, -48.8): a = math.atan2(ED(z_-.4)-ED(z_+.4), .8); bitt(F, sg*(ED(z_)-.5), MD(ED(z_)-.5, z_)-.01, z_, -sg*a, .13, .44, .56)
        for z_ in (51.6, 42.9, 33.2): a = math.atan2(ED(z_-.4)-ED(z_+.4), .8); chock(F, sg*(ED(z_)-.16), FD(ED(z_)-.16, z_), z_, -sg*a, .78, .3)
        for z_ in (10.6, -9.2, -29.2, -51.2): a = math.atan2(ED(z_-.4)-ED(z_+.4), .8); chock(F, sg*(ED(z_)-.16), MD(ED(z_)-.16, z_), z_, -sg*a, .78, .3)
        # lifelines: forward from her stem to her break; aft, with gaps at her boats, all round her stern
        ln = lambda z0, z1, f: [(sg*(ED(z)-.1), f(ED(z)-.1, z), z) for z in [lerp(z0, z1, i/max(2, round(abs(z1-z0)/1.9))) for i in range(max(2, round(abs(z1-z0)/1.9))+1)]]
        stanchions(F, ln(53.05, 50.95, FD)+ln(48.5, BR+.1, FD), .95, 2, 2.2); stanchions(F, ln(12.3, 1.0, MD), .95, 2, 2.4); stanchions(F, ln(-28.2, -52.0, MD), .95, 2, 2.6); stanchions(F, ln(-6.0, -28.2, MD), .95, 0, 4.0); F.tube([(x, y+.06, z_) for x, y, z_ in ln(1.0, -28.2, MD)], .012, 4, 'rail')     # struck down in the way of her tubes
        # scuttles in her side, two rows forward, one aft; her boot of rubbing strake
        for z_ in (41.6, 37.7, 33.6, 29.3): side_port(F, L, sg, z_, 3.2, .15); side_port(F, L, sg, z_, 1.62, .15)
        for z_ in (19.6, 25.0): side_port(F, L, sg, z_, 3.3, .15)
        for z_ in (-28.2, -33.5, -38.75, -44.0): side_port(F, L, sg, z_, .95, .15)
        # vents, lockers and hatches on her main deck
        for z_ in (-10.3, -18.7, -27.8): vent_goose(F, sg*3.55, MD(3.55, z_)-.02, z_, .62, .17, -sg*.5)
        F.push(T(sg*2.25, MD(2.2, -44.1), -44.1) @ RY(pi)); [F.beam((a, 0, b_), (a, .24, b_), .07, .07, 'dark') for a in (-.3, .3) for b_ in (-.2, .2)]; F.locker(0, .22, 0, .82, 1.05, .6); F.pop()
        coil(F, sg*.95, MD(.95, -45.7)-.01, -45.7, 0, .74)
        with F.at(T(sg*5.13, FD(5, 19.0)+.72, 19.0)): raft(F, 0, 0, 0, RZ(pi/2-.06), 1.55, 2.25, .15); [F.beam((-sg*.3, -.55, e), (sg*.0, -.5, e), .05, .05, 'grey') for e in (-.7, .7)]
    stanchions(F, [(x, MD(x, z), z) for x, z in [(4.55*math.cos(t), -49.9-3.3*math.sin(t)) for t in [lerp(.62, pi-.62, i/10) for i in range(11)]]], .95, 2, 1.9)
    hatch(F, 0, MD(0, -7.9) if False else MD(1.9, -26.2)-.02, -26.2, .8, .9); hatch(F, 1.5, FD(1.5, 31.2)-.02, 31.2, .8, 1.0); hatch(F, -1.5, FD(1.5, 31.2)-.02, 31.2, .8, 1.0)
    dc_stand(F, -2.55, MD(2.5, -46.7)-.01, -46.7, 0); dc_thrower(F, -2.75, MD(2.8, -47.8)-.01, -47.8, -1); F.davit(-3.6, MD(3.5, -47.1), -47.1, 1, 1.7, .9, .05)
    F.lathe([(.34, 0), (.34, .05), (.24, .1), (.2, .3), (.24, .5), (.36, .56), (.36, .64), (0, .68)], 0, MD(0, -49.2), -49.2, 'y', 24, 'grey')         # her after capstan
    F.tube([(0, MD(0, -52.7), -52.7), (0, 5.9, -53.25)], .035, 8, 'grey')
    # the seam of a strake across her deck before her after house, as it is drawn on her
    F.tube([(-4.7, MD(4.7, -27.9)+.02, -27.9), (0, MD(0, -26.4)+.02, -26.4), (4.7, MD(4.7, -26.2)+.02, -26.2)][::2], .02, 4, 'grey')
    # her boats, in round davits at her break: griped in, their covers on
    for sg in (1, -1):
        x = sg*5.35; z = 9.75; y = 3.66; F.whaleboat(x, y, z, 7.0, 1.95, .86, 0, True, 'grey', (-2.0, 2.0))
        for e in (12.6, 7.55):
            a = sg*4.55; yb = MD(4.5, e); F.lathe([(.22, 0), (.22, .08), (.13, .24), (.12, .7), (0, .7)], a, yb, e, 'y', 14, 'grey'); F.tube([(a, yb+.1, e), (a, 5.55, e), (a+sg*.05, 5.9, e), (a+sg*.3, 6.25, e), (a+sg*.6, 6.4, e), (x+sg*.25, 6.42, e)], .1, 12, 'grey'); F.cube(.12, .3, .12, x, 6.2, e, 'dark')
            zb = z+(e-z)*.98; [F.rod((x+o, 6.1, e), (x+o, 4.75, lerp(e, z, .22)), .012, 4, 'rail') for o in (-.05, .05)]; F.beam((a, 3.95, e*.5+z*.5), (x+sg*.1, 3.7, e*.5+z*.5), .1, .12, 'wood'); F.beam((a, yb, e*.5+z*.5), (a, 4.0, e*.5+z*.5), .09, .09, 'grey')
        F.rod((x, 6.4, 12.6), (x, 6.4, 7.55), .012, 4, 'rail')


# ---- the house amidships her forecastle deck runs out over ------------------------------------------------------------------
HW = 2.85
def house_(out):
    M = P('Midship_House'); out.append(M)
    end = lambda w, a0=0, a1=pi/2, n=14: [(w*abs(math.sin(t))**(2/2.6)*(1 if t >= 0 else -1), 3.4-(2.55-HW+w)*abs(math.cos(t))**(2/2.6)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]
    o = mirror(end(HW)+[(HW, BR+.02)])
    M.prism(o, lambda x, z: MD(x, z)-.05, BD, 'grey', bottom=False, top=False); M.prism(o, BD, BD+.003, 'deck', bottom=False); M.tube([(x, BD, z) for x, z in o], .045, 6, 'grey', closed=True)
    pass
    half = [(HW-.07, 13.6), (HW-.07, 5.1)]
    for sg in (1, -1):
        stanchions(M, [(sg*x, BD, z) for x, z in half], .95, 2, 1.9)
        ports(M, (HW, 5.2), (HW, BR), 3.95, (.52, .68, .85), .15, (sg,)); doors(M, (HW, 5.2), (HW, BR), 3.02, (.36, .93), .68, 1.4, (sg,))
        # the twenties' tub, standing out from the round of the house, a splinter of the house's wall carried down under its inner half
        x, z, r, fl = SP; a = [(sg*x+r*math.cos(t), z+r*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]]
        M.prism(a, fl-.08, fl, 'grey', top=False); M.prism(a, fl, fl+.002, 'deck', bottom=False); a0, a1 = -pi/2-.1, pi/2+.12
        q = [(x+r*math.cos(t), z+r*math.sin(t)) for t in [lerp(a0, a1, i/26) for i in range(27)]]; shield(M, [(sg*u, v) for u, v in (q if sg > 0 else q[::-1])], fl-.08, fl+1.03, every=.9)
        for t in (-.55, .15, .85): bracket(M, (sg*HW, z+r*t*.8), (sg*(x+r*math.cos(t)*.97), z+r*math.sin(t)*.97), fl-.08, .5, .035)
        # the steep ladder up to the house's deck abaft it, its rails carried on above
        M.stairs((sg*2.7, MD(2.7, .3)+.02, .35), (sg*2.15, BD, 1.25), .62)
        M.push(T(sg*(1.6 if sg < 0 else 1.1), BD, 5.95 if sg < 0 else 5.3) @ RY(sg*pi/2)); [M.beam((u, 0, v), (u, .2, v), .06, .06, 'dark') for u in (-.25, .25) for v in (-.22, .22)]; M.locker(0, .2, 0, .75, .9, .7); M.pop()
    stanchions(M, [(x, BD, z) for x, z in end(HW-.07, -.62, .62, 10)], .95, 2, 1.5)
    M.push(T(0, MD(0, .8), .85) @ RY(pi)); M.door(0, .05, .0, 'z+', .7, 1.45); M.pop()
    # a skylight and mushroom vents abaft her funnel
    M.prism([(-.6, 1.9), (.6, 1.9), (.6, 3.9), (-.6, 3.9)], BD, lambda x, z: BD+.7-.3*abs(x)/.6, 'grey', bottom=False); [M.cube(.42, .03, .8, q*.32, BD+.56, z, 'glass', RZ(-q*.44)) for q in (-1, 1) for z in (2.4, 3.4)]
    for q in (-1, 1): mushroom(M, q*.95, BD, 1.5, .2, .6)


# ---- her bridge -----------------------------------------------------------------------------------------------------------------
FR = [(2.1, 22.35), (2.3, 23.5), (2.43, 24.7), (2.46, 25.8), (2.42, 26.6), (2.3, 27.15), (2.02, 27.6), (1.0, 29.02)]      # the block, port side, aft to forward
HB = 1.62                                                       # the house that runs aft from it under her tower, half its breadth
def bridge(out):
    B = P('Bridge'); out.append(B)
    # the block: a flat front, its cheeks canted straight back, then one long easy curve aft
    o = mirror(FR); B.prism(o, lambda x, z: FD(x, z)-.05, B1, 'grey', bottom=False, top=False); B.prism(o, B1, B1+.003, 'deck', bottom=False); B.tube([(x, B1, z) for x, z in mirror(FR[3:])], .03, 6, 'grey'); B.tube([(x, FD(x, z)+.03, z) for x, z in o], .035, 6, 'grey', closed=True)
    B.plate([(sg*a, b) for sg, a, b in ((1, 1.0, 0), (1, 1.0, .03), (-1, 1.0, .03), (-1, 1.0, 0))], .01, m=T(0, B1, 28.5), mat='grey') if False else None
    windows(B, (2.02, 27.6), (1.0, 29.02), 7.3, 7.9, 3, .12, visor=False); windows(B, (1.0, 29.02), (-1.0, 29.02), 7.3, 7.9, 3, .12, sides=(1,), visor=False)
    for sg in (1, -1): B.box(.05, .72, .3, sg*2.43, 7.86, 26.5, .015, 'grey'); B.cube(.03, .6, .19, sg*2.447, 7.86, 26.5, 'glass')        # the slit in her side by the helmsman
    ports(B, (2.02, 27.6), (1.0, 29.02), 5.45, (.5,), .15); doors(B, (2.3, 23.5), (2.43, 24.7), WG+.04, (.5,), .66, 1.6)
    for sg in (1, -1): B.push(T(sg*1.62, FD(1.6, 28.4), 28.42) @ RY(sg*.95)); B.locker(0, 0, .2, .95, 1.05, .46); B.pop()
    # its bulwark: standing in from the roof's edge in front, flush with the block's side aft of that, its rim falling a little as it goes aft
    al = mirror([*FR[:6], (1.55, 27.95)]); hb = lambda z: lerp(9.3, 9.45, min(1, max(0, (z-22.4)/4.6))); inn = outset(al, -.035); V = []
    for (x, z), (x1, z1) in zip(al, inn): V += [(x, B1-.02, z), (x, hb(z), z), (x1, hb(z), z1), (x1, B1-.02, z1)]
    B.add(V, [(4*i+a, 4*i+4+a, 4*i+4+(a+1) % 4, 4*i+(a+1) % 4) for i in range(len(al)-1) for a in range(4)]+[(3, 2, 1, 0), tuple(4*(len(al)-1)+k for k in range(4))], 'grey'); B.rec.append(('wall', [Vector((x, B1, z)) for x, z in al], [Vector((x, hb(z), z)) for x, z in al], False, [Vector((x, B1, z)) for x, z in inn], [Vector((x, hb(z), z)) for x, z in inn]))
    B.tube([((a[0]+b[0])/2, hb(a[1])+.005, (a[1]+b[1])/2) for a, b in zip(al, inn)], .03, 6, 'grey'); B.tube([(x, B1+.03, z) for x, z in outset(mirror([FR[5], (1.55, 27.95)]), .015)], .03, 6, 'grey')
    for i in range(len(al)-1):                                  # its stiffeners, inside
        (x, z), (x1, z1) = inn[i], inn[i+1]; n = max(1, round(math.hypot(x1-x, z1-z)/.8))
        for k in range(n): t = (k+.5)/n; X, Z = lerp(x, x1, t), lerp(z, z1, t); q = math.hypot(X, Z-25); B.beam((X, B1, Z), (X*.985, hb(Z)-.03, Z), .03, .05, 'grey')
    # the cabin on it: narrow in front, its shoulders cut off, a roof falling forward; its disc and sight either side
    c = [(.8, 23.75), (.82, 25.2), (.5, 25.86)]; q = mirror(c); rt = lambda x, z: 10.5-.17*max(0, (z-25.1)/.76)-.05*abs(x)/.8
    B.prism(q, B1, rt, 'grey', bottom=False, top=False); B.prism(outset(q, .035, True), lambda x, z: rt(x, z)-.02, lambda x, z: rt(x, z)+.03, 'grey')
    B.box(.2, .13, .2, 0, 10.45, 25.62, .02, 'grey'); B.cube(.13, .07, .02, 0, 10.45, 25.725, 'glass')
    B.push(T(0, B1+.03, 23.75) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.5); B.pop(); B.box(.5, .18, .04, 0, 10.0, 25.87, .01, 'grey'); B.cube(.42, .1, .02, 0, 10.0, 25.89, 'glass')
    for sg in (1, -1):
        d = 'x' if sg > 0 else '-x'; B.lathe([(.3, 0), (.3, .05), (.26, .08), (.24, .14), (0, .14)], sg*.81, 9.45, 24.7, d, 28, 'dark'); B.bolts(8, .275, sg*.86, 9.45, 24.7, d, r=.012)
        B.box(.16, .17, .2, sg*.88, 10.13, 24.5, .02, 'dark'); B.box(.2, .03, .26, sg*.9, 10.24, 24.5, .008, 'grey')
        signal12(B, sg*1.85, B1, 23.35, sg*pi/2); lookout(B, sg*1.15, B1, 27.05, sg*.5); torp_director(B, sg*1.75, B1, 26.1, sg*.6)
    # the house aft of it, as far as her funnel, and the platform her tower and its ladders stand on
    hs = mirror([(1.3, 13.3), (HB, 13.95), (HB, 22.4)]); B.prism(hs, lambda x, z: FD(x, z)-.05, WG, 'grey', bottom=False, top=False); B.prism(hs, WG, WG+.003, 'deck', bottom=False); B.tube([(x, FD(x, z)+.03, z) for x, z in hs], .035, 6, 'grey', closed=True)
    up = mirror([(1.2, 17.75), (HB, 17.95), (HB, 21.2), (1.35, 21.35), (1.35, 22.4)]); B.prism(up, WG, TUB[3]-.09, 'grey', bottom=False, top=False)
    fl_ = mirror([(1.05, 17.84), (1.7, 17.84), (1.7, 22.33)]); B.prism(fl_, TUB[3]-.09, TUB[3], 'grey', top=False); B.prism(fl_, TUB[3], TUB[3]+.003, 'deck', bottom=False); B.prism(mirror([(1.3, 22.1), (1.3, 22.4)]), TUB[3], B1, 'grey', bottom=False)
    # the wings at the wheelhouse's floor: a square look-out forward on two legs, then a narrower gallery aft to the tubs
    W = P('Wings'); out.append(W)
    for sg in (1, -1):
        M_ = lambda q: [(sg*x, z) for x, z in q]; S_ = lambda q: M_(q) if sg > 0 else M_(q)[::-1]
        deck_plate(W, M_([(HB-.05, 19.55), (2.9, 19.55), (3.1, 19.8), (3.1, 23.93), (4.12, 24.9), (4.12, 26.8), (2.25, 27.05), (2.3, 23.6), (1.9, 22.3), (HB-.05, 22.3)]), WG, .07)
        shield(W, S_([(2.9, 19.55), (3.1, 19.8), (3.1, 23.93), (4.12, 24.9), (4.12, 26.8), (2.3, 27.05)]), WG-.07, WG+1.0, every=1.1)
        for x, z in ((3.98, 26.55), (3.94, 25.2)): W.box(.2, WG-.07-FD(x, z), .24, sg*x, (WG-.07+FD(x, z))/2, z, .015, 'grey'); W.box(.34, .03, .38, sg*x, FD(x, z)+.01, z, .006, 'grey'); bracket(W, (sg*(x-.1), z), (sg*2.5, z), WG-.07, .32, .04)
        for z in (22.9, 21.2, 19.9): bracket(W, (sg*HB, z), (sg*3.08, z), WG-.07, .5, .035)
        pillar(W, sg*2.95, FD(3, 22.2), WG-.07, 22.2, .045)
        ports(W, (HB, 14.2), (HB, 22.4), 5.62, (.09, .88), .15, (sg,)); doors(W, (HB, 14.2), (HB, 22.4), FD(1.6, 18)+.04, (.33, .72), .66, 1.45, (sg,))
        # the screen along the house's top, abaft the ladder's head
        deck_plate(W, M_([(HB-.1, 14.1), (1.5, 14.1), (1.72, 15.0), (1.72, 18.4), (HB-.1, 18.4)]), WG, .06); shield(W, S_([(1.47, 14.1), (1.72, 15.0), (1.72, 18.4)]), WG-.06, WG+1.04, every=1.1)
        # the ladders: from her deck to the gallery, and athwartships from the gallery up to her bridge
        W.stairs((sg*2.35, FD(2.3, 17.3)+.02, 17.35), (sg*2.35, WG, 19.5), .66); W.stairs((sg*2.85, WG, 21.77), (sg*1.72, TUB[3], 21.77), .72)
        # the machine guns' tubs: a round end outboard, its screens run straight in to the tower; two legs
        x, z, r, fl = TUB; e = [(x+r*math.cos(t), z-r*math.sin(t)) for t in [pi/2-pi*i/24 for i in range(25)]]; k = [(1.05, z-r), *e, (HB, z+r)]
        W.prism(M_(k), fl-.09, fl, 'grey', top=False); W.prism(M_(k), fl, fl+.002, 'deck', bottom=False)
        shield(W, S_(k), fl-.09, 9.26, every=.85); shield(W, S_([(HB, z+r), (HB, 21.3)]), fl-.02, 9.26, every=.8)
        for X, Z_ in ((3.72, 19.58), (3.74, 18.47)):
            W.box(.2, fl-.09-FD(X, Z_), .22, sg*X, (fl-.09+FD(X, Z_))/2, Z_, .015, 'grey'); W.box(.34, .03, .36, sg*X, FD(X, Z_)+.01, Z_, .006, 'grey'); bracket(W, (sg*(X-.1), Z_), (sg*2.3, Z_), fl-.09, .34, .035)
        ready_box(W, sg*2.1, fl, z-.95, .6, .5, .32, 0); ready_box(W, sg*3.05, FD(3, 14.7), 14.6, .9, .7, .5, sg*pi/2)


# ---- the control tower behind it ------------------------------------------------------------------------------------------------
def tower(out):
    C = P('Tower'); out.append(C)
    def plan(a, za, zc, w, sag, n=16):                          # a bowed front between two edges at zc, its sides drawn in to a flat back, w half across, at za
        R = (a*a+sag*sag)/(2*sag); t0 = math.asin(min(1, a/R)) if sag <= a else pi-math.asin(a/R); return [(w, za), *[(R*math.sin(t), zc+sag-R+R*math.cos(t)) for t in [t0-2*t0*i/n for i in range(n+1)]], (-w, za)]
    top, band, mid, shaft = plan(1.31, 17.64, 19.11, .84, .46), plan(1.47, 17.46, 19.24, .97, .5), plan(1.31, 17.72, 19.11, .84, .62), plan(1.17, 17.85, 19.08, .78, 1.1)
    C.prism(shaft, WG-.02, 10.5, 'grey', bottom=False, top=False); C.prism(mid, 10.46, 11.96, 'grey', top=False); C.tube([(x, 10.5, z) for x, z in mid], .025, 5, 'grey', closed=True)
    # the lookouts' gallery standing forward of it, its side a little drawn in to the foot
    f = 10.5; zc, r = 19.82, 1.25; G = [(r*math.sin(t), zc-r*math.cos(t)) for t in [lerp(pi*.5-.1, pi*1.5+.1, i/26) for i in range(27)]]; G = [(1.2, 19.3)]+G+[(-1.2, 19.3)]
    lo = [(x*.95, zc+(z-zc)*.94) for x, z in G]; lo[0], lo[-1] = (1.16, 19.3), (-1.16, 19.3); inn = [(x*.965, zc+(z-zc)*.965) for x, z in G]; n = len(G); V = []
    for (a, b), (c, d), (e, g) in zip(G, inn, lo): V += [(e, f-.04, g), (a, 11.62, b), (c, 11.62, d), (e*.965, f-.04, zc+(g-zc)*.965)]
    C.add(V, [(4*i+k, 4*i+4+k, 4*i+4+(k+1) % 4, 4*i+(k+1) % 4) for i in range(n-1) for k in range(4)]+[(3, 2, 1, 0), tuple(4*(n-1)+k for k in range(4))], 'grey'); C.tube([((a+c)/2, 11.625, (b+d)/2) for (a, b), (c, d) in zip(G, inn)], .034, 6, 'grey'); C.tube([(x, f-.03, z) for x, z in lo], .03, 6, 'grey')
    C.prism(lo, f-.05, f, 'grey', top=False); C.prism(lo, f, f+.003, 'deck', bottom=False)
    for i in range(3, n-3, 3): a, b = lo[i]; C.beam((a*.95, f, zc+(b-zc)*.95), (G[i][0]*.95, 11.58, zc+(G[i][1]-zc)*.95), .03, .05, 'grey')
    # the band over that, and the open tub it carries
    C.prism(band, 11.95, 12.53, 'grey', top=False); C.prism(band, 12.53, 12.535, 'deck', bottom=False); [C.tube([(x, v, z) for x, z in band], .03, 6, 'grey', closed=True) for v in (11.97, 12.52)]
    shield(C, top, 12.5, 13.43, closed=True, every=.7); C.prism(top, 12.72, 12.76, 'deck')
    # her searchlight's stand: a squared house on a drum
    C.lathe([(.5, 12.75), (.5, 12.8), (.4, 12.84), (.4, 13.2), (0, 13.2)], 0, 0, 18.7, 'y', 28, 'grey'); C.box(.66, .44, .6, 0, 13.42, 18.7, .03, 'grey'); C.lathe([(.36, 13.63), (.36, 13.68), (.3, 13.7), (0, 13.7)], 0, 0, 18.7, 'y', 24, 'grey')
    for X in (-.78, .78): C.lathe([(.11, 12.75), (.11, 13.3), (.16, 13.32), (.16, 13.5), (0, 13.53)], X, 0, 19.05, 'y', 14, 'grey')
    for t in (-.62, 0, .62):                                    # the sights' slits in the band, hooded
        with C.at(T(1.05*t/.62 if t else 0, 12.24, 19.74-(.16 if t else 0)) @ RY(t*.55)): C.cube(.34, .1, .02, 0, 0, .0, 'glass'); C.cube(.42, .025, .06, 0, .068, .0, 'grey'); C.cube(.42, .025, .06, 0, -.068, .0, 'grey')
    for sg in (1, -1):
        C.lathe([(.12, 0), (.12, .16), (.15, .18), (.15, .28), (0, .3)], sg*1.14, 11.62, 18.6, 'x' if sg > 0 else '-x', 16, 'grey'); lookout(C, sg*.55, f, 20.35, sg*.5)
    C.push(T(0, WG+.05, 17.85) @ RY(pi)); C.door(0, 0, 0, 'z+', .66, 1.5); C.pop()
    for k in range(22): v = 6.6+.29*k; w = 17.85 if v < 10.45 else 17.72 if v < 11.95 else 17.46; C.tube([(-.62, v, w), (-.62, v, w-.13), (-.26, v, w-.13), (-.26, v, w)], .012, 4, 'rail')
    pelorus(C, 0, f, 20.7)


# ---- her funnel ---------------------------------------------------------------------------------------------------------------------
def funnel(out):
    S = P('Funnel'); out.append(S); n = 56; zf, za = 13.95, 7.95; yt0, yt1 = 12.12, 11.46      # her mouth's fore and after ends, and how high
    zc, hl, hw = (zf+za)/2, (zf-za)/2, 1.84; co = lambda c: math.copysign(abs(c)**(2/2.6), c); O = [(hw*co(math.cos(2*pi*i/n)), hl*co(math.sin(2*pi*i/n))) for i in range(n)]
    yt = lambda q: lerp(yt1, yt0, (q/hl+1)/2)
    FO, AF, WD = table([(4.5, 16.5), (5.2, 16.15), (5.9, 15.75), (6.5, 15.3), (7.1, 15.0), (8.4, 14.5), (10, 14.2), (12, 13.95)]), table([(4.5, 6.6), (5.1, 6.95), (5.8, 7.25), (6.6, 7.5), (7.6, 7.75), (12, 7.95)]), table([(4.5, 2.0), (5.3, 1.95), (6.3, 1.9), (7.4, 1.87), (8.8, 1.85), (12, 1.84)])
    def ring(y, t=0.0, k=0.0):                                  # t: 0 level, 1 along her mouth's slope; k: how far the collar stands out, nothing at her fore end
        R = []
        for x, q in O: v = lerp(y, yt(q)-(11.65-y), t); u = q/hl; e = k*min(1, max(0, (1-u)/.9)); R.append((x/hw*(WD(v)+e*.55), v, zc+(u*(FO(v)-zc) if u > 0 else -u*(AF(v)-zc))-e*max(0, -u)))
        return R
    S.loft([ring(4.54), ring(4.85), ring(5.2), ring(5.6), ring(6.0), ring(6.5), ring(7.1), ring(7.9, .08), ring(8.8, .3), ring(9.8, .6), ring(11.08, 1)], 'grey', caps=False)
    S.loft([ring(11.05, 1), ring(11.09, 1, .15), ring(11.58, 1, .15), ring(11.61, 1, .12), ring(11.61, 1, -.1), ring(11.56, 1, -.13), ring(10.5, 1, -.14)], 'grey', caps=False)
    S.add(ring(10.5, 1, -.14), [tuple(range(n))[::-1]], 'black')
    for y, k in ((11.57, .15), (11.11, .15)): S.tube(ring(y, 1, k), .025, 6, 'grey', closed=True)
    for y, t in ((8.3, .18), (9.4, .5)): S.tube(ring(y, t), .014, 5, 'grey', closed=True)
    # bars across her mouth, the plate that parts her uptakes, the cage over all
    for k in range(7): q = lerp(-hl*.72, hl*.72, k/6); w = hw*.93*min(1, (1-max(0, abs(q)/hl-.42)**2/.34)**.5); S.beam((-w, yt(q)-.2, zc+q), (w, yt(q)-.2, zc+q), .05, .09, 'dark')
    S.beam((0, yt(-hl*.9)-.28, zc-hl*.9), (0, yt(hl*.9)-.28, zc+hl*.9), .06, .12, 'dark'); S.cube(hw*1.8, 1.0, .05, 0, 11.0, zc, 'black')
    # steam pipes up her fore end, each with its siren; waste pipes aft
    for sg in (1, -1):
        x, z = sg*1.26, zf-.42; S.tube([(x*1.1, WG, z+.75), (x*1.06, 8.2, z+.42), (x*1.04, 11.1, z+.12), (x*1.06, 11.35, z+.2)], .1, 12, 'grey'); S.lathe([(.1, -.06), (.2, .05), (.24, .2), (.24, .24), (.16, .24), (0, .1)], x*1.08, 11.42, z+.22, 'z', 18, 'grey'); S.cyl(.17, .3, x*1.08, 11.42, z+.08, 'z', 16, .03, 'grey')
        for v in (7.4, 8.9, 10.3): S.beam((x*.98, v, z-.05), (x*1.1, v, z+.14), .05, .05, 'grey')
        S.tube([(sg*.55, BD, za-.95), (sg*.5, 6.2, za-.35), (sg*.48, 8.0, za-.13), (sg*.48, 10.9, za-.16), (sg*.48, 11.15, za-.3)], .06, 9, 'grey')
        with S.at(T(sg*1.86, 6.62, 11.35) @ RZ(-sg*.08)): raft(S, sg*.1, 0, 0, RZ(pi/2), 1.55, 2.25, .15); [S.beam((-sg*.35, -.68, e), (sg*.22, -.68, e), .06, .05, 'grey') for e in (-.6, .6)]
        louvre(S, sg*1.98, 5.25, 8.9, 'x+' if sg > 0 else 'x-', .9, .7, 7, .1) if False else None
    # hand rail, rungs up her port side, the catwalk under her cap
    S.tube(ring(10.5, 1, .1), .012, 5, 'rail', closed=True)
    for k in range(16): v = 6.6+.28*k; S.tube([(1.5, v, 9.4), (1.64, v, 9.4), (1.64, v, 9.78), (1.5, v, 9.78)], .012, 4, 'rail')


# ---- her second gun's platform -------------------------------------------------------------------------------------------------------
OC = [(1.8, -16.65), (2.85, -15.0), (2.94, -12.8), (1.52, -11.25), (1.48, -9.25)]                  # its edge, port side
def guns_(out):
    G = P('Gun_2_Platform'); out.append(G); ht = 1.14
    h = [(1.2, -16.2), (1.98, -12.75), (1.42, -10.6), (1.42, -9.55)]; o = mirror(h); G.prism(o, lambda x, z: MD(x, z)-.05, P2-.09, 'grey', bottom=False, top=False); G.tube([(x, MD(x, z)+.03, z) for x, z in o], .035, 5, 'grey', closed=True)
    deck_plate(G, mirror(OC), P2, .09)
    for sg in (1, -1):
        s_ = lambda q: [(sg*x, z) for x, z in (q if sg > 0 else q[::-1])]
        shield(G, s_([(0, -16.65), *OC[:3]]), P2-.09, P2+ht, every=.9); shield(G, s_([OC[3], OC[4], (0, -9.25)]), P2-.09, P2+ht, every=.9)
        # the steep ladder in the gap, athwart her, its rails carried up past the floor
        G.stairs((sg*3.0, MD(3, -12)+.02, -11.95), (sg*2.2, P2, -11.95), .62)
        for (x, z), (X, Z_) in (((1.72, -14.0), (2.86, -14.0)), ((1.35, -15.6), (2.4, -15.65)), ((1.95, -12.9), (2.8, -12.9))): bracket(G, (sg*x, z), (sg*X, Z_), P2-.09, .5, .04)
        # the lower house before it, for her torpedo officer's stores, and the tall locker by the ladder
        G.push(T(sg*1.72, MD(1.7, -9.75), -9.75)); [G.beam((a, 0, b), (a, .22, b), .07, .07, 'dark') for a in (-.2, .2) for b in (-.25, .25)]; G.locker(0, .22, 0, .5, 1.1, .7); G.pop()
        ports(G, (1.2, -16.2), (1.98, -12.75), 3.93, (.42,), .15, (sg,)); doors(G, (1.2, -16.2), (1.98, -12.75), MD(2, -14)+.04, (.78,), .64, 1.3, (sg,)); ready_box(G, sg*1.95, P2, -15.55, .8, .6, .4, sg*.95)
    q = mirror([(1.45, -9.5), (1.45, -8.5), (1.1, -8.1)]); G.prism(q, lambda x, z: MD(x, z)-.05, 4.12, 'grey', bottom=False); G.tube([(x, 4.12, z) for x, z in q], .03, 5, 'grey', closed=True); G.push(T(0, MD(0, -8.1)+.02, -8.1)); G.door(0, 0, 0, 'z+', .62, 1.05); G.pop()
    G.lathe([(1.5, P2-.02), (1.5, P2+.035), (1.44, P2+.05), (0, P2+.05)], 0, 0, G2, 'y', 44, 'grey'); G.lathe([(1.5, 0), (1.5, .03), (0, .04)], 0, FD(0, G1)-.0, G1, 'y', 44, 'grey')


# ---- her after house, its gun and wings ----------------------------------------------------------------------------------------------------
def after(out):
    A = P('After_House'); out.append(A); f = P3
    h = [(2.02, -39.85), (2.13, -29.1), (.72, -28.05)]; o = mirror(h)
    A.prism(o, lambda x, z: MD(x, z)-.05, f-.08, 'grey', bottom=False, top=False); A.tube([(x, MD(x, z)+.03, z) for x, z in o], .035, 5, 'grey', closed=True)
    # the round of her gun platform, standing out over her deck to either side
    R, cz = 4.15, -33.9; wing = [(x, z) for x, z in [(R*math.sin(t), cz-R*math.cos(t)) for t in [lerp(pi*.235, pi*.72, i/22) for i in range(23)]]]; wing = [(2.02, -39.85), (2.02, -37.15)]+wing+[(2.1, -31.25), (2.13, -29.1), (.72, -28.05)]
    deck_plate(A, mirror(wing), f, .08)
    w = [(x, z) for x, z in wing if x > 2.11 and z < -31.3]
    for sg in (1, -1):
        s = lambda q: q if sg > 0 else [(-x, z) for x, z in reversed(q)]
        shield(A, s([(2.02, -39.85), (2.02, -37.2)]+[p for p in w if p[1] < -31.9]), f-.08, f+.95, every=1.0); shield(A, s([(2.13, -31.2), (2.13, -29.1), (.72, -28.05)]), f-.08, f+.95, every=.9)
        for z in (-32.55, -34.75): X = 3.94; A.tube([(sg*X, MD(X, z), z), (sg*X, f-.08, z)], .075, 10, 'grey'); A.lathe([(.16, 0), (.16, .04), (.08, .1)], sg*X, MD(X, z), z, 'y', 12, 'grey'); bracket(A, (sg*2.1, z), (sg*3.9, z), f-.08, .55, .04)
        bracket(A, (sg*2.1, -36.4), (sg*3.0, -36.4), f-.08, .5, .04); A.stairs((sg*3.15, MD(3, -29.3)+.02, -29.45), (sg*2.75, f, -31.0), .6) ; deck_plate(A, [(sg*2.1, -31.4), (sg*3.1, -31.4), (sg*3.1, -30.9), (sg*2.1, -30.9)], f, .06)
        with A.at(T(sg*4.28, f-.02, -33.6) @ RZ(-sg*.03)): raft(A, 0, 0, 0, RZ(pi/2), 1.55, 2.25, .15); [A.beam((-sg*.2, -.66, e), (sg*.2, -.66, e), .05, .05, 'grey') for e in (-.6, .6)]
        ports(A, (2.03, -39), (2.12, -29.5), 4.2, (.3, .86), .15, (sg,)); doors(A, (2.03, -39), (2.12, -29.5), MD(2, -35)+.04, (.13, .6), .68, 1.45, (sg,)); A.push(T(sg*2.1, MD(2.1, -38.4), -38.55) @ RY(sg*pi/2)); A.locker(0, .35, .24, .85, .85, .44); A.pop()
        for k, zz in enumerate((-35.9, -36.6)): A.cube(.03, .5, .6, sg*2.09, 4.3, zz, 'grey')
    shield(A, [(-2.02, -39.85), (2.02, -39.85)], f-.08, f+.95, every=.9)
    # the long ramp down aft of it, over the companion to her quarterdeck
    zs = [-39.85, -40.5, -41.3, -42.0, -42.4]; hw = [2.0, 1.95, 1.72, 1.42, 1.2]; yt = [4.72, 4.5, 4.17, 3.86, 3.68]; V = []
    for z, x, y in zip(zs, hw, yt): V += [(x, MD(x, z)-.05, z), (x, y, z), (-x, y, z), (-x, MD(x, z)-.05, z)]
    n = len(zs); A.add(V, [(4*i+a, 4*i+4+a, 4*i+5+a, 4*i+1+a) for i in range(n-1) for a in range(3)]+[tuple(4*(n-1)+k for k in range(4))], 'grey'); [A.tube([V[4*i+k] for i in range(n)], .028, 5, 'grey') for k in (1, 2)]; A.beam(V[4*n-3], V[4*n-2], .05, .05, 'grey')
    hatch(A, 0, 4.17, -41.1, .9, 1.0); A.rec = A.rec
    # the after rangefinder's cabin, hard before the gun
    rf_house(A, 0, f, -29.5, 1.9, 2.05, 1.5); A.lathe([(1.5, f-.02), (1.5, f+.035), (1.44, f+.05), (0, f+.05)], 0, 0, G3, 'y', 44, 'grey')
    signal12(A, 1.2, f, -28.75, 0) if False else None
    for sg in (1, -1): ready_box(A, sg*3.05, f, -35.9, .9, .62, .42, sg*.6); ready_box(A, sg*3.3, f, -32.9, .9, .62, .42, sg*pi/2)


# ---- her masts -----------------------------------------------------------------------------------------------------------------------------
def aloft(out):
    M = P('Foremast'); out.append(M); z = 16.65
    def spread(p, v, z, w, r=.045):                             # a little spreader, turned up at its ends
        p.beam((-w, v, z), (w, v, z), r*1.5, r*1.7, 'grey'); [p.beam((q*w, v-.06, z), (q*w, v+.42, z), r*1.2, r*1.2, 'grey') for q in (-1, 1)]
    def knee(p, v, z, L):                                       # and one standing forward of the mast, for its lamp
        p.beam((0, v, z), (0, v, z+L), .07, .08, 'grey'); p.beam((0, v-.05, z+L), (0, v+.4, z+L), .055, .055, 'grey'); p.lathe([(.07, 0), (.07, .15), (.09, .17), (0, .22)], 0, v+.05, z+L-.16, 'y', 12, 'glass')
    pole(M, (0, FD(0, z)-.05, z), (0, 12.72, z), table([(4, .34), (12.8, .31)]), 22); M.lathe([(.33, 12.5), (.35, 12.52), (.35, 12.7), (.25, 12.76)], 0, 0, z, 'y', 22, 'grey')
    pole(M, (0, 12.6, z), (0, 22.36, z), table([(12, .25), (22.4, .19)]), 18); M.lathe([(.2, 22.2), (.23, 22.22), (.23, 22.38), (.1, 22.42), (.08, 25.3), (.095, 25.33), (.095, 25.42), (0, 25.46)], 0, 0, z, 'y', 14, 'grey')
    yard_e(M, 21.12, z+.2, 2.24, .055); spread(M, 16.95, z+.24, 1.36); spread(M, 14.45, z+.26, .76); knee(M, 19.1, z+.2, .5); knee(M, 16.0, z+.2, .9)
    for v in (14.45, 16.95, 21.12): M.lathe([(.27, -.09), (.27, .09)], 0, v, z, 'y', 18, 'grey')
    for k in range(40): v = 6.6+.38*k; q = .31 if v < 12.7 else .22; M.tube([(-.15, v, z-q+.06), (-.15, v, z-q-.14), (.15, v, z-q-.14), (.15, v, z-q+.06)], .012, 4, 'rail')
    N = P('Mainmast'); out.append(N); y0 = MD(0, -27.35); f = lambda v: lerp(-27.3, -28.12, (v-y0)/(18.67-y0))
    pole(N, (0, y0-.05, f(y0)), (0, 9.55, f(9.55)), table([(2, .34), (10, .32)]), 22); N.lathe([(.34, -.2), (.36, -.18), (.36, 0), (.26, .06)], 0, 9.55, f(9.55), 'y', 22, 'grey')
    pole(N, (0, 9.4, f(9.4)), (0, 18.67, f(18.67)), table([(9, .25), (19, .18)]), 18); N.lathe([(.19, -.16), (.22, -.14), (.22, 0), (.1, .04)], 0, 18.67, f(18.67), 'y', 16, 'grey'); pole(N, (0, 18.6, f(18.67)), (0, 21.12, -28.38), table([(18, .075), (22, .065)]), 10)
    yard_e(N, 17.42, f(17.42)-.16, 1.86, .055); spread(N, 13.24, f(13.24)-.05, .9); knee(N, 12.3, f(12.3)+.2, .55)
    for v in (13.24, 17.42): N.lathe([(.25, -.08), (.25, .08)], 0, v, f(v), 'y', 16, 'grey')
    # the boom aft of it, and its topping lift
    N.tube([(0, 14.25, f(14.25)-.05), (0, 16.34, -30.2)], .085, 12, 'grey'); N.lathe([(.1, -.05), (.11, -.04), (.11, .1), (0, .12)], 0, 16.3, -30.15, 'y', 12, 'grey')
    for k in range(37): v = 3.6+.38*k; r = .3 if v < 9.5 else .22; N.tube([(-.15, v, f(v)+r-.05), (-.15, v, f(v)+r+.15), (.15, v, f(v)+r+.15), (.15, v, f(v)+r-.05)], .012, 4, 'rail')
    R = P('Rigging'); out.append(R); line = lambda a, b, s=0.0, r=.011: R.tube([Vector(a).lerp(Vector(b), i/10)-Vector((0, 4*s*(i/10)*(1-i/10), 0)) for i in range(11)] if s else [Vector(a), Vector(b)], r, 4, 'rail')
    for q in (-1, 1):
        line((0, 25.1, z), (q*2.2, 21.16, z+.2), 0, .016)                                       # the yard's lifts
        for x in (1.8, 1.13): line((q*x, 21.1, z+.2), (q*x, WG+.95 if x < HB+.1 else TUB[3], z+.1 if x < HB+.1 else z+1.3), 0, .013)         # signal halyards, straight down abaft her tower
        line((q*.1, 20.27, z+.2), (q*1.1, 13.4, 18.75), 0, .013)                                # stays forward to the tower's rim
        line((q*.72, 16.9, z+.24), (q*1.9, 7.35, 14.1), 0, .016); line((q*.72, 16.9, z+.24), (q*2.8, 9.24, 18.05), 0, .013)
        line((q*1.2, 17.38, f(17.4)-.16), (q*1.2, P3+.9, f(6)-.5), 0, .013); line((q*.16, 17.0, f(17)), (q*3.55, MD(3.5, -26.3)+.03, -26.3), 0, .016); line((q*.8, 13.2, f(13.24)-.05), (q*3.7, MD(3.6, -25.3)+.03, -25.3), 0, .013)
    line((0, 18.5, f(18.5)), (0, 16.38, -30.15), 0, .016); line((0, 16.3, -30.15), (0, P3+2.2, -30.05), 0, .014)
    line((0, 16.6, f(16.6)+.2), (0, MD(0, -25.35)+.05, -25.35), 0, .016)

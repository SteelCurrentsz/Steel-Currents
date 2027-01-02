# Musashi (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The battleship Musashi as she joined the fleet in 1942, drawn again (31 Dec 2026, owner's asking).
Her hull, forecastle, boats, mast and aircraft deck are musashi42.py's (her drawing of 25 Dec, which the Aki and the B-65 still read);
everything from her deck up between her turrets is musashi_bridge.py. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'musashi42.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r("import ijn as jn", "import ijn as jn; import musashi_aft as ma; import musashi_top as mu; import musashi_guns as mg"); _r("KINDS = jn.KINDS", "KINDS = {**jn.KINDS, 'h127s': (mu.dome127, 2), 't46': (ma.turret46, 3), 't155': (mg.turret155, 3), 't155m': (mg.turret155s, 3), 'aa25ts': (mg.shield25, 3)}")
_r("HAG = [(7.4, 13.1, -8.6), (6.7, 15.95, -19.5), (7.4, 13.1, -30.4)]", "HAG = mu.HAG")
_r("A3 = [('aa25ts', 8.0, D1, 6.6, 1.2), ('aa25t', 6.9, D2, 1.6, 1.4), ('aa25ts', 14.4, None, -5.4, 1.57), ('aa25ts', 14.2, None, -33.4, 1.57), ('aa25t', 4.6, D2+.2, -36.2, 1.9), ('aa25t', 3.0, 18.9, -42.2, 2.6)]",
   "DK25 = [(15.0, 3.6), (13.7, -88.9)]; A3 = [('aa25ts', x, y, z, a) for (x, y, z), a in zip(mu.P25[:2], (1.2, 1.57))]+[('aa25t', x, None, z, 1.57) for x, z in DK25]+[('aa25ts', x, y, z, a) for (x, y, z), a in zip(mu.P25[2:], (1.57, 1.9))]")
_r("S15 = [(0, 15.9, 14.6, 0), (0, 12.7, -47.0, pi)", "S15 = [(0, 14.7, 14.0, 0), (0, 13.05, -49.2, pi)"); _r("(12.0, 9.4, -19.5, 0), (-12.0, 9.4, -19.5, 0)]", "(12.75, 9.5, -18.5, 0), (-12.75, 9.5, -18.5, 0)]")
_r("[('t155', f'Second_{i+1}', x, v, z, a)", "[('t155m' if i < 2 else 't155', f'Second_{i+1}', x, v, z, a)"); _r("'sec': ['t155']", "'sec': ['t155m', 't155']"); _r("'t155': 34,", "'t155': 34, 't155m': 34,")
_r("FIT = dict(seed=63, dense=1.3, bridges=('Tower_Foot', 'Tower', 'Compass_Bridge', 'Tower_Head', 'After_Tower'))", "")                 # clean plate: nothing hung about her walls
_r("forecastle, houses_, waist, tower_foot, tower, compass_bridge, tower_head, funnel, lamps, after_tower, mainmast, boats, aircraft_deck, fantail, rigging)", "forecastle, houses, stands, waist, mu.tower_foot, mu.tower, mu.compass, mu.fighting, mu.head, mu.funnel, mu.after_tower, mu.mainmast, boats, aircraft_deck, fantail, rigging)")
_r("LAMPS.clear()\n", "LAMPS.clear()\n")
# what her decks keep of the old waist: only what stands on the weather deck
_r("A = P('Gun_Stands'); out.append(A)", "A = P('Deck_Gear'); out.append(A)"); _r("in enumerate(HAG):     ", "in enumerate(()):     "); _r("for k, x, v, z, _ in A3:", "for k, x, v, z, _ in ():"); _r("for x, z, a in ((8.3, -.4, 1.5), (8.4, 3.2, 1.6), (6.2, 4.9, .6))]", "for x, z, a in ()]")
_r("(13.4, 3.4, .95, 1.4)", "(12.2, .2, .95, 1.4)"); _r("(12.2, -36.0, .95, 1.4)", "(12.2, -37.6, .95, 1.4)")
# her decks are kept as bare as the picture's: no boats at davits, no cowls or reels, and a few of the small vents and hatches only
import re as _re
def _x(pat, b, n=1):
    global _s; _s, k = _re.subn(pat, lambda m: b, _s, flags=_re.S); assert k == n, (k, pat)
_x(r"        K_\.davit_boat\(F, sg, fr\(70\.6\)[^\n]*\n", "        if sg < 0: griped(F, sg, 17.6)\n"); _x(r"        K_\.davit_boat\(A, s, fr\(-55\.0\)[^\n]*\n", "")
_x(r"        cowl\(F, sg\*9\.0[^\n]*\n", ""); _x(r"        cowl\(A, sg\*12\.8[^\n]*\n", "")
_x(r"        for x, z, a in \(\(7\.4, 96\.6[^\n]*\n", ""); _x(r"        for x, z in \(\(14\.6, 6\.0\)[^\n]*\n", ""); _x(r"        for x, z in \(\(15\.4, 12\.4\)[^\n]*\n", "")
_x(r"        us\.paravane\(F[^\n]*\n", ""); _x(r"        for x, z, a in \(\(9\.6, 88\.4[^\n]*\n", "")
_x(r"for z, w, r, hh in \(\(112\.2.*?\(122\.4, 2\.0, \.28, \.85\)\)", "for z, w, r, hh in ((108.6, 5.9, .26, .55), (99.0, 5.2, .26, .5), (74.8, 11.2, .3, .7), (72.6, 11.6, .24, .5))")
_x(r"for x, z, r, h in \(\(14\.8, 9\.0.*?\(4\.0, -77\.2, \.36, 1\.0\)\)", "for x, z, r, h in ((15.0, -4.6, .22, .45), (14.8, -29.6, .22, .45), (12.6, -52.6, .24, .5))")
_s = _s.replace("def forecastle(out):", '''def griped(F, sg, z):
    """The boat in the picture, swung in: griped down on chocks inside the davits that hoist her."""
    e_ = K_.ME(z); xb = sg*(e_-1.75); y = K_.MD(9, z); v = y+1.0; F.whaleboat(xb, v, z, yaw=0, cover=False, gripes=(-2.4, 2.4))
    for e in (-3.05, 3.05):
        a = sg*(e_-.42); F.lathe([(.26, 0), (.26, .1), (.16, .3), (.15, .9), (0, .9)], a, y, z+e, 'y', 14, 'grey'); F.tube([(a, y+.2, z+e), (a, v+1.55, z+e), (a-sg*.14, v+2.15, z+e), (a-sg*.5, v+2.55, z+e), (xb, v+2.68, z+e)], .1, 10, 'grey'); F.cube(.14, .26, .14, xb, v+2.52, z+e, 'dark'); [F.rod((xb+o_, v+2.45, z+e), (xb+o_, v+.95, z+e), .014, 4, 'rail') for o_ in (-.05, .05)]
        F.box(1.5, v-y-.35, .16, xb, (y+v-.35)/2, z+e*.62, .03, 'wood')


def forecastle(out):''', 1)
# her hull and deck from her third turret aft are musashi_aft.py's
_r("from musashi_lines import L, STATIONS, STERN, F0, T0", "import musashi_aft as ma; from musashi_aft import L, STATIONS, STERN, F0, T0"); _r("K_ = Deck(L, None); MD, ME = K_.MD, K_.ME", "K_ = ma.Deck_(); MD, ME = ma.MD, ma.ME")
_r("TT = [(53.2, 8.0), (30.5, 11.95), (-63.5, 9.4)]", "TT = ma.TT"); _r("underwater, on_side, forecastle, houses,", "underwater, ma.bow, houses,"); _r("FC(-63.5)", "FC(TT[2][0])")
_r("from parts import bilge_keel, rudder", "from parts import rudder\nfrom keels import keels"); _r("bilge_keel(K, L, -48, 34, y=lambda z: -8.6+.5*((z+7)/42)**2, d=1.0)", "keels(K, L, -66, 46, -10.4, -3, 1.2)"); _r("recess_cut(H); ", ""); _r("dk(top, lambda z: 'grey' if z > 92 or z < -78 else 'wood', 16); dk(low, lambda z: 'grey')", "dk(top, lambda z: 'grey' if z > 89.5 or z < -66 else 'wood', 16)")
_r("for f in (recesses, underwater", "for f in (ma.quarters, ma.teak, underwater"); _r("rudder(K, [(-10.2, -109.3)", "0 and rudder(K, [(-10.2, -109.3)"); _r("K_.screws(K, [q(9.6, -66.0", "ma.underwater(K, K_, fr, hf, rudder); 0 and K_.screws(K, [q(9.6, -66.0")
_r("1.15); K.lathe([(.62, -4.8)", "1.15); 0 and K.lathe([(.62, -4.8)"); _r("    rudder(K, [(-10.1, -92.6)", "    0 and rudder(K, [(-10.1, -92.6)"); _r(".8); K.lathe([(.45, -7.4)", ".8); 0 and K.lathe([(.45, -7.4)")
_r("range(48):  ", "range(0):  "); _r("for z in (-90, -72, -52, -36, -8, 12, 30, 48, 66, 84, 101):", "for z in (-52, 84):"); _r("range(10): z = -94.6+2.3*i", "range(0): z = 0"); _r("range(17): z = -121+2.5*i", "range(0): z = 0"); _r("-14, -34, -56, -74, -88):", "-14, -34, -56):"); _r("18, -28, -44, -58, -82):", "18, -28, -44, -58):")
_r("sh(z)-.4, .05, 90); strake(F, sg, -96.4, 124", "sh(z)-.4, .05, 90); strake(F, sg, -75.9, 124"); _r("strake(F, sg, -80, 60, lambda z: 2.3, .035, 60);", "")
_M = types.ModuleType('musashi_hull'); _M.__file__ = _p; exec(compile(_s, _p, 'exec'), _M.__dict__)
globals().update({k: v for k, v in _M.__dict__.items() if not k.startswith('__')})
def houses(out): mu.houses(out, U, S15)
def stands(out): mu.stands(out, U, DK25); LAMPS.extend(mu.LAMPS)
def rigging(out):
    """Her aerials and halyards, line for line off the third picture: thin, dark, hung slack."""
    w = P('Rigging'); out.append(w); (r0, r1), G, T_ = mu.YARD, mu.MAST['leg'], mu.MAST['tip']
    def aerial(A, B, sag=1.0, n=14, ends=True):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .014, 4, 'dark')
        for t in (.05, .95) if ends else (): c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        return pt
    line = lambda a, b, r=.012: w.tube([tuple(Vector(a).lerp(Vector(b), k/4)) for k in range(5)], r, 4, 'dark'); DK = lambda x, z: (x, U(x, z), z)
    for s in (1, -1):
        tip, leg = (s*r1[0], r1[1], r1[2]), (s*G[0], G[1], G[2]); hi = (s*2.0, 38.6, -1.9)
        # from the tower's head and her yard to the mast, a pair either side, droppers down to the wireless rooms about the funnel's foot
        a_ = aerial((s*3.4, 37.3, -5.0), (s*.35, T_[1]-1.4, T_[2]), 1.5, 18); b_ = aerial(tip, (s*.8, T_[1]-3.4, T_[2]+.6), 1.2, 18); [w.tube([a_(t), b_(max(0, t-.04))], .009, 3, 'dark') for t in (.3, .5, .7)]
        for t in (.22, .36, .5, .62, .74, .86): p = b_(t); line(p, (s*(3.4+.8*t), 18.9 if t < .8 else 17.0, -13.5-14*t), .009)
        aerial(tip, leg, 1.1, 16)
        # halyards: a fan from the yard down to the flag platform on either beam
        for k in range(11): t = .2+.075*k; p = Vector(r0).lerp(Vector(r1), t); p.x *= s; line((p.x, p.y-.35*(1-t)-.12, p.z), (s*(2.6+.33*k), 23.55 if k < 7 else 23.5, -8.0+.27*k), .009)
        # stays of the mast: down to her deck abreast the after turret, and forward to the funnel's housing
        line((s*G[0]*.96, G[1]-.5, G[2]+.3), DK(s*11.2, -56.0)); line((s*G[0]*.9, G[1]-1.3, G[2]+.7), DK(s*11.6, -52.5)); line((s*G[0]*.8, G[1]-2.6, G[2]+1.4), DK(s*8.2, -57.5)); line((s*.2, T_[1]-1.5, T_[2]+.2), (s*4.3, mu.D2, -27.0)); line((s*.2, T_[1]-6, T_[2]+1.4), (s*4.6, mu.D2, -24.6))
        # aft over her aircraft deck, and forward from the top to the bow in two parts
        aerial(leg, (s*2.4, U(0, -78)+1.0, -84.0), 1.8); f_ = aerial((s*4.1, mu.LIP+.1, .8), (s*.5, U(0, 124)+1.4, 124), 2.6, 22); g_ = aerial((s*3.3, 30.4, .8), (s*.5, U(0, 122)+1.2, 120), 2.2, 22); [w.tube([f_(t), g_(t)], .009, 3, 'dark') for t in (.16, .3)]
import musashi_aft as ma
_M.aircraft_deck, _M.fantail, _M.boats = ma.aircraft_deck, ma.fantail, lambda out: None
_M.rigging, _M.houses, _M.stands = rigging, houses, stands
build = _M.build
SOOT = ((0, 23.53), 29.42, .16)                                                       # her funnel's mouth, for a look in mood.py
FACE_OUT = (8.9, 46, -58, 24, 20)

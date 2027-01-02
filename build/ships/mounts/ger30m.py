"""3 cm Flakvierling 103/38: the 2 cm Vierling's carriage (flak20.py) made up to take four MK 103, off the maker's broadside picture of one and the drawing of the type made for the Type XXI boats; the scale from the gun's published 2.318 m. Its guns have their round muzzle brakes and the big round boxes their belts lie in. The outside only, every casing a plain solid."""
from smallguns import *
import flak20
K = 1.14; L = 1.72*K
SPEC = dict(flak20.SPEC, name='3 cm Flakvierling 103/38', caliber_mm=30, bore_length_m=1.34, spacing=.345*K, trunnion=(0, -.06*K, 1.04*K), muzzle=L, recoil=.10, view=.55, centre=(0, .2, 1.0), ortho=4.6, mz=.6)
def mk103(g, G, o, q, s, j):
    hi = not U.LOD; sg = U.sg; l = L/K; kk = 6 if hi else 3
    case(g, G(-.050, -.56, -.055), G(.050, .10, .058), 'paint', .010); case(g, G(-.036, -.70, -.040), G(.036, -.56, .040), 'dark', .008); g.lathe([(0, .10), (.045, .10), (.045, .16), (.052, .165), (.052, .20), (.040, .215), (.040, .30), (0, .30)], o, Y, sg(22)); hi and [case(g, G(-.056, y-.016, -.060), G(.056, y+.016, .063), c=.004) for y in (-.48, -.30, -.12, .04)]
    hi and [g.bar([G(.050, -.02, z), G(.050, -.28, z)], X*q, .012, .008) for z in (-.030, -.008, .014, .036)]; g.lathe([(0, -.55), (.018, -.55), (.018, .08), (0, .08)], G(0, 0, -s*.0-.072), Y, sg(12)); g.bar([G(.055, -.40, .02), G(.075, -.52, -.03)], X*q, .025, .010, 'dark')
    c = G(.155, -.16, s*.060); g.lathe([(0, -.10), (.118, -.10), (.125, -.09), (.125, .09), (.118, .10), (0, .10)], c, Y, sg(28)); hi and [g.lathe([(.122, v-.008), (.130, v-.005), (.130, v+.005), (.122, v+.008)], c, Y, 28) for v in (-.05, .05)]; g.plate([G(.045, -.20, .03*s+.02), G(.10, -.20, .05*s+.02), G(.10, -.20, .05*s-.03), G(.045, -.20, .03*s-.03)], Y, .08); hi and g.tube([c+V((-.04, -.10, 0)), c+V((-.04, -.13, 0)), c+V((.04, -.13, 0)), c+V((.04, -.10, 0))], .007, 5, 'rail')
    b = Part(f'Barrel_Recoil_0{j}', o); b.lathe([(0, .28), (.030, .28), (.030, .52), (.034, .525), (.034, .56), (.026, .58), (.022, .98), (.020, l-.30), (.027, l-.295), (.027, l-.25), (.030, l-.245), (.034, l-.24), (.034, l-.005), (.031, l), (.0155, l), (.015, l-.10)], o, Y, sg(20), 'gun'); b.lathe([(.015, l-.10), (.015, l-.2), (0, l-.2)], o, Y, sg(12), 'bore')
    hi and [b.lathe([(0, 0), (.0105, 0), (.0105, .0025), (0, .0025)], o+V((.0335*math.cos(a+.39*(i % 2)), l-.035-.032*i, .0335*math.sin(a+.39*(i % 2)))), V((math.cos(a+.39*(i % 2)), 0, math.sin(a+.39*(i % 2)))), 6, 'bore') for i in range(6) for a in [2*pi*k/8 for k in range(8)]]
    return b
def build():
    d = flak20.build(mk103)
    for p in d['parts']: p.o = p.o*K; p.v = [v*K for v in p.v]; p.riv = [(a*K, n, r) for a, n, r in p.riv]
    d.update(spec=SPEC, trunnion=V(SPEC['trunnion']), muzzles=[V(b.o)+V((0, L, 0)) for b in d['parts'][3:]], soot=(L-.3, L)); return d

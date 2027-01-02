"""What the Royal Navy's big turrets share: the many-sided house of flat plates, its roof plates butted under straps with great domed bolts either side, the armoured caps over ports cut higher than the face, the sighting ports in the shoulders, the rangefinder's squared ends
at the rear corners, the gun seen in an open port with the dark slide behind it. The outside only: what is behind a plate is a plain solid."""
from jturret import *
from plates41 import rsm
def heads(h, P, n, step=.30, r=.040):
    """A row of big domed bolts."""
    if U.LOD: return
    for p in resample([V(p) for p in P], step): h.rivet(p, n(p) if callable(n) else n, r)
def strap(h, W, y, hi, w=.20, big=.042):
    """A butt strap athwart the roof, its bolts."""
    E = W.edge(1, .16); x = max(abs(a.x+(b.x-a.x)*(y-a.y)/(b.y-a.y)) for a, b in zip(E, E[1:]) if min(a.y, b.y) <= y <= max(a.y, b.y)); n = W.roofn(y-.01); h.bar([W.top(-x, y)+n*.001, W.top(x, y)+n*.001], n, w, .028); [heads(h, [W.top(-x+.10, y+e)+n*(.028 if abs(e) < w/2 else 0), W.top(x-.10, y+e)+n*(.028 if abs(e) < w/2 else 0)], n, .30, big) for e in ((-w*.32, w*.32) if w > .3 else (-w/2-.09, w/2+.09))]
def longstrap(h, W, x, y0, y1, hi):
    for a, b in ([(y0, y1)] if (y0-W.YB)*(y1-W.YB) >= 0 else [(y0, W.YB), (W.YB, y1)]):
        n = W.roofn((a+b)/2); h.bar([W.top(x, a)+n*.001, W.top(x, b)+n*.001], n, .20, .028); [heads(h, [W.top(x+e, a), W.top(x+e, b)], n, .30) for e in (-.19, .19)]
def cap(h, W, x, r, ahead=.16, flat=.55, back=1.45, ht=.50):
    """The armoured cap over a port: an arch that stands on the roof's front edge and runs out to nothing behind, flanged and bolted round its foot, dark inside."""
    hi = not U.LOD; k = 14 if hi else 6; n = W.roofn(W.YT-.1); T = W.top(x, W.YT); u = (W.top(0, W.YT-1)-W.top(0, W.YT)).normalized(); rows = []
    for d, s, w in ((-ahead, 1, 1), (flat, 1, 1), (flat+(back-flat)*.35, .84, .96), (flat+(back-flat)*.70, .46, .82), (back, .07, .55)): rows.append([T+u*d+X*r*w*math.cos(a)+n*(ht*s*math.sin(a)**.85 if 0 < a < pi else 0) for a in [pi*i/k for i in range(k+1)]]+[T+u*d-X*r*w-n*.05, T+u*d+X*r*w-n*.05])
    loft(h, rows); F = [p+u*-.004 for p in rows[0][:k+1]]; m = T+u*(-ahead-.004)+n*.0; h.add([m+(p-m)*.90 for p in F]+[m-X*r*.9-n*.045, m+X*r*.9-n*.045], [tuple(range(k+3))], 'bore'); h.tube([p for p in rows[0][:k+1]], .024, 6 if hi else 3)
    foot = [rows[j][0]+X*.0 for j in range(5)]+[rows[j][k] for j in range(4, -1, -1)]; h.tube([p+n*.004 for p in foot[:]], .020, 5 if hi else 3); hi and [heads(h, [p+(p-T-u*.5).normalized()*.085 for p in s_], n, .20, .022) for s_ in (foot[:5], foot[5:])]
def port_(h, F, r=.30, ht=.26):
    """A sighting port in the shoulder: a round-headed casting with a slit ahead under a little brow."""
    hi = not U.LOD; n = F.to_3x3() @ Z; h.lathe([(r*1.18, -.03), (r*1.18, .03), (r, .05), (r*.97, ht*.45), (r*.70, ht*.92), (0, ht)], F.translation, n, U.sg(28)); G = F @ Matrix.Translation(V((0, 0, ht*.66))); h.box((r*1.05, r*.62, ht*.42), G, c=.02 if hi else 0); h.box((r*.72, r*.26, .010), G @ Matrix.Translation(V((0, 0, ht*.42))), 'glass'); h.box((r*1.20, .030, ht*.60), G @ Matrix.Translation(V((0, r*.34, .02))), c=.006 if hi else 0); hi and bolts(h, F.translation+n*.03, n, r*1.09, 12, .012, .011)
def rfend(h, W, q, y, z, xo, a, b):
    """The long rangefinder's end: a square-shouldered armoured box out of the side, the window ahead under its flap, the bolted cover on its end, a knee beneath."""
    hi = not U.LOD; xi = W.side(W.which(y), 1, y, z)[0].x-.45; k = 3 if hi else 1; loft(h, [rsec(q*x, y, z, a-i, b-i, .07, k) for x, i in ((xi, 0), (xo-.07, 0), (xo, .07))]); hi and [h.tube(rsec(q*x, y, z, a+.008, b+.008, .07, 3), .016, 5, closed=True) for x in (xi+.62, xo-.14)]
    G = F_((q*(xo-.44), y+a-.01, z+.02), Y, Z); w, t = .56, min(.56, b*1.35); h.box((w, t, .07), G, c=.02 if hi else 0); h.box((w*.68, t*.66, .010), G @ Matrix.Translation(V((0, 0, .068))), 'glass'); h.box((w+.12, .04, .18), G @ Matrix.Translation(V((0, t/2+.03, 0))), c=.008 if hi else 0); hi and [hexb(h, G @ V((i*w*.43, j*t*.40, .07)), Y, .014, .012, False) for i in (-1, 1) for j in (-1, 0, 1)]
    C = F_((q*(xo-.002), y, z), X*q, Z); h.box((a*1.45, b*1.45, .045), C, c=.015 if hi else 0); hi and [hexb(h, C @ V((i*a*.62, j*b*.62, .045)), X*q, .018, .016, False) for i in (-1, -.33, .33, 1) for j in (-1, 0, 1) if i in (-1, 1) or j]; h.plate([V((q*(xi+.35), y+.04, z-b-.55)), V((q*(xo-.35), y+.04, z-b+.02)), V((q*(xi+.35), y+.04, z-b+.02))], Y, .05)
    hi and [h.tube([V((q*(xo+.04), y-.14, z+e)), V((q*(xo+.13), y-.14, z+e)), V((q*(xo+.13), y+.14, z+e)), V((q*(xo+.04), y+.14, z+e))], .011, 5, 'rail') for e in (-b*.35, b*.30)]
def british(S, W, GX, O):
    """O: port (half width, low centre, high centre), ring, canvas or None, slide (from, to, radius), caps radius or None, ears [(plate, y, z, r)], rf (y, z, x out, a, b) or None, straps (ys), long [(x, y0, y1)], hatches, vents, domes, eyes, rungs y, side seams ys, prof, bore, hoops, band, top rail, seed."""
    hi, T0, base, h, c, g = start(S); rr = O['ring']; ring(base, rr); PW, P0, P1 = O['port']; yr = W.YR; n = len(W.L); W.solid(h, [(x, stad(PW, P0, P1, 32 if hi else 14)) for x in GX], depth=.24); h.lathe([(rr-.9, .07), (rr+.16, .07), (rr+.16, .14), (rr-.9, .14)], (0, 0, 0), Z, U.sg(96))
    for q in (-1, 1):
        joints(h, W, q, hi, O.get('rows', (.10, .20))); [port_(h, W.frame(i, q, y, z), r) for i, y, z, r in O['ears']]
        for y in O['rungs']: i = W.which(y); p, nn = W.side(i, q, y, .30); steps(h, p, W.side(i, q, y, W.top(0, y).z-.10)[0], nn, w=.42)
        for y in O['butts']: i = W.which(y); a, nn = W.side(i, q, y, .20); b = W.side(i, q, y, W.top(0, y).z-.08)[0]; h.bar([a, b], nn, .22, .016); hi and [heads(h, [a+Y*e, b+Y*e], nn, .30, .026) for e in (-.17, .17)]
        if O.get('rail', True): E = W.edge(q, .26); E[0] = E[0].lerp(E[1], .08); E[-1] = E[-2].lerp(E[-1], .94); rope(h, E, .60, 1.25)
        for y in O['lugs']: lug(h, *W.side(W.which(y), q, y, .5))
        for y0, y1, z in O['grabs']: P = [W.side(W.which((y0+y1)/2), q, y, z) for y in (y0, y1)]; h.tube([P[0][0]]+[p+m*.09 for p, m in P]+[P[1][0]], .017, 7 if hi else 3, 'rail'); hi and [h.tube([P[0][0].lerp(P[1][0], t), P[0][0].lerp(P[1][0], t)+P[0][1]*.09], .013, 5, 'rail') for t in (.33, .67)]
        for x, y in O['hatches']: hatch(h, W.top(q*x, y), .88, .88, W.roofn(y))
        for x, y, r in O['vents']: cowl(h, W.top(q*x, y), r, r*1.25)
        for x, y in O['eyes']: eye(h, W.top(q*x, y), W.roofn(y), Y, .09)
        for x, y, r in O['domes']: (x or q > 0) and dome(h, W.top(q*x, y), r, r*1.35)
        E = W.edge(q, .11); [heads(h, [a+(b-a).normalized()*.12, b-(b-a).normalized()*.12], W.roofn((a.y+b.y)/2), .34, .040) for a, b in zip(E, E[1:]) if (b-a).length > .5]
        if O.get('rf'): rfend(h, W, q, *O['rf'])
    for y in O['straps']: strap(h, W, y, hi)
    for x, y0, y1 in O.get('long', ()): longstrap(h, W, x, y0, y1, hi)
    for x in O['ladders']: ladder(h, W.face(x, .22), W.face(x, W.slant-.03), W.nf, w=.34, top=V((0, -1, 0)), mat='paint')
    xf = W.T[0].x-.12; heads(h, [W.top(-xf, W.YT-.13), W.top(xf, W.YT-.13)], W.roofn(W.YT-.1), .30, .040) if not O.get('caps') else None; w0 = W.G[0].x-.15; h.box((2*w0, .15, .05), F_(W.face(0, .03), -Z, Y), c=.01 if hi else 0)
    hi and [[hexb(h, W.M(x) @ V((u, v, 0)), W.nf, .022, .020, False) for u, v in rsm(stad(PW+.12, P0, P1, 36), .32) if all(abs(x+u-e) > PW+.05 or e == x for e in GX) and v < W.slant-.05 and abs(x+u) < W.G[0].x-.2] for x in GX]
    nb = W.back[0]; z = O.get('door', 1.28); backdoor(h, (W.back[1]-nb.z*z)/nb.y-.004, 0, z, nb) if O.get('back', True) else None
    for q in (-1, 1): x = W.G[-1].x*.60; z = O.get('louvre', 1.75); louvres(h, V((q*x, (W.back[1]-nb.z*z-nb.x*q*x)/nb.y-.006, z)), nb, .9, .7)
    booth(h, W.top(0, O['booth']), ht=.42) if O.get('booth') else None
    for i, x in enumerate(GX):
        o = T0+X*x
        if O.get('caps'): cap(h, W, x, O['caps'])
        if O.get('canvas'): bag(c, W.M(x), *O['canvas'][:5], seed=i+O['seed']); s0, r0, s1, r1 = O['canvas'][5:]; sock(g, o, s0, r0, s1, r1, seed=i+O['seed']); collar(g, o, s1+.03, r1-.035)
        else: throat(c, W, x, O['port'], O.get('deep', .75)); a, b, r = O['slide']; sleeve(g, o, a, b, r)
    return finish(S, base, h, c, g, GX, O['prof'], O['bore'], O['hoops'], O.get('band'))

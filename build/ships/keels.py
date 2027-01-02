"""Steel Currents: bilge keels run out square off the turn of the bilge: down and out at forty-five degrees, never past her side."""
import math


def turn(L, z, lo, hi):
    """Where her side leans 45 degrees at the station `z`: [half breadth, height]."""
    f = lambda v: (L.half(z, v+.12)-L.half(z, v-.12))/.24
    n = 60; v = max(hi-(hi-lo)*i/n for i in range(n+1) if f(hi-(hi-lo)*i/n) < 1.0) if f(hi) < 1 else hi
    for i in range(n+1):
        u = lo+(hi-lo)*i/n
        if f(u) <= 1.0: v = u; break
    return L.half(z, v), v


def keels(p, L, z0, z1, lo, hi, d=1.0, mat='hull', N=40, lean=1.0, y=None):
    """`lo`, `hi`: heights between which her bilge turns; `d` how far it stands out; `lean` its fall for each metre out; `y(z)` gives its height by hand."""
    at = []
    for i in range(N+1):
        z = z0+(z1-z0)*i/N
        if y: v = y(z); x = L.half(z, v)
        else: x, v = turn(L, z, lo, hi)
        at.append([x, v, z])
    for _ in range(6): at = [at[0]]+[[a[0], (a[1]+2*b[1]+c[1])/4, b[2]] for a, b, c in zip(at, at[1:], at[2:])]+[at[-1]]
    l = math.hypot(1, lean); nx, ny = 1/l, -lean/l; V = []; n = N+1; F = []
    for e in (.03, -.03):
        for k in (-.1, 1):
            for i, (_, v, z) in enumerate(at):
                x = L.half(z, v); w = d*min(1, i/4, (N-i)/4); w = min(w, max(.02, (max(L.half(z, v+h) for h in (1, 2, 3, 5))-.03-x)/nx)) if k > 0 else 1
                V.append((x+nx*w*(k if k > 0 else -.1)+e*.7, v+ny*w*(k if k > 0 else -.1)+e*.7, z))
    for i in range(N): F += [(i, i+1, n+i+1, n+i), (2*n+i, 3*n+i, 3*n+i+1, 2*n+i+1), (n+i, n+i+1, 3*n+i+1, 3*n+i)]
    for s in (1, -1): p.add([(s*a, b, c) for a, b, c in V], F, mat)

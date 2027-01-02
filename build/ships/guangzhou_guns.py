"""Steel Currents: Naval Battles. The Guangzhou's guns off her owner's pictures: the twin 130 mm in its round house (the Sovremenny's drawing at this one's size), the
twin 57 mm in its round-shouldered house, the 30 mm on its slatted skirt, her launchers. Foot at the origin, laid along +Z, `b` trains, `g` elevates."""
import sovremenny_guns as vg
from sovremenny_guns import *


def ak130l(b, g):
    k = 1.13; b.push(Matrix.Scale(k, 4)); g.push(Matrix.Scale(k, 4) @ Matrix.Diagonal((1, 1, 1, 1))); n = len(g.V); ty, tz = vg.ak130(b, g); b.pop(); g.pop()
    g.V[n:] = [(x, y+.45, z if z < 3.0 else 3.0+(z-3.0)*1.32) for x, y, z in g.V[n:]]; return ty*k+.45, tz*k


def mirrored(f):
    "the same house with its layer's cab on the other shoulder"
    def q(b, g):
        n, m = len(b.V), len(b.F); r = f(b, g); b.V[n:] = [(-x, y, z) for x, y, z in b.V[n:]]; b.F[m:] = [tuple(reversed(a)) for a in b.F[m:]]; return r
    return q


def ciws(b, g):
    "a low domed house on a turned rim, the one stubby barrel out of its side"
    ty, tz = .36, .1; b.lathe([(0, -.03), (.98, -.03), (1.0, .04), (.96, .08), (.9, .1), (.88, .3), (.74, .56), (.45, .7), (0, .74)], ax='y', seg=48, mat='grey'); b.box(.42, .62, .8, 0, .42, .42, .12, 'grey'); b.box(.3, .22, .5, .3, .68, -.25, .08, 'grey'); b.lathe([(.17, 0), (.17, .1), (0, .13)], -.35, .6, -.2, 'y', 16, 'grey')
    g.lathe([(0, .5), (.17, .5), (.17, 1.0), (.13, 1.05), (.13, 1.75), (.155, 1.78), (.155, 1.9), (.06, 1.9), (0, 1.8)], 0, ty, tz, 'z', 18, 'gun'); return ty, tz


def twin57(b, g):
    "slab sides, rounded shoulders, a face that falls away in two flats, a slot down the middle of it"
    ty, tz = 1.62, .35; b.lathe([(1.78, -.02), (1.78, .12), (1.7, .16), (0, .16)], ax='y', seg=56, mat='dark')
    prof = [(-1.95, .16), (-2.05, .9), (-2.0, 2.1), (-1.72, 2.82), (-1.1, 3.24), (-.2, 3.35), (.62, 3.08), (1.3, 2.45), (2.0, 1.25), (1.9, .62), (1.55, .16)]; m = (-.1, 1.2)
    def sec(x, kz, ky): return [(x, .16+(y-.16)*ky, m[0]+(z-m[0])*kz) for z, y in prof]
    for s in S2:
        R = [sec(s*.3, 1, 1), sec(s*.95, 1, 1), sec(s*1.28, .985, .965), sec(s*1.5, .95, .88), sec(s*1.58, .92, .78)]; b.loft(R, 'grey', caps=True)
        b.push(T(s*1.57, .55, -.05) @ RY(s*pi/2)); b.door(0, 0, .0, 'z+', .7, 1.35); b.pop(); b.push(T(s*1.57, .5, -1.25) @ RY(s*pi/2)); b.box(.55, 1.3, .06, 0, .65, 0, .03, 'grey'); b.pop()
        b.push(T(s*.98, 1.9, 1.69) @ RX(-.96)); b.box(.5, .42, .1, 0, 0, 0, .03, 'grey'); b.box(.34, .28, .1, 0, 0, .05, .02, 'black'); b.pop(); b.beam((s*.75, 2.25, 1.55), (s*.85, 2.62, 1.75), .04, .14, 'grey')
        b.lathe([(.22, 0), (.22, .05), (.13, .07), (.1, 0), (0, 0)], s*1.05, .82, 1.9, 'z', 18, 'grey')
        g.lathe([(0, .5), (.15, .5), (.15, 1.75), (.11, 1.8), (.1, 2.9), (.06, 3.0), (.055, 4.3), (.075, 4.32), (.075, 4.55), (.035, 4.55), (.03, 4.3), (0, 4.3)], s*.14, ty, tz, 'z', 18, 'gun')
    b.add([(x, y-.06, z*.97) for x in (-.32, .32) for z, y in prof], [(i, i+1, 12+i, 11+i) for i in range(10)], 'dark')
    b.box(.5, .3, .7, 0, 3.34, -.9, .08, 'grey'); b.box(.9, .55, .6, .75, 3.0, -.55, .08, 'grey'); b.cube(.6, .3, .03, .75, 3.05, -.24, 'glass'); g.box(.46, .42, .9, 0, ty, tz+.9, .06, 'grey')
    return ty, tz


def rbu6s(b, g):
    "six short barrels, two over two over two, on a red foot"
    ty, tz = 1.22, 0; b.lathe([(.42, -.02), (.4, .08), (.24, .14), (.2, .8), (0, .8)], ax='y', seg=24, mat='red'); b.box(.5, .16, .5, 0, .82, 0, .03, 'grey')
    for s in S2: b.side([(-.2, .8), (.2, .8), (.12, 1.34), (-.12, 1.34)], .07, s*.3, mat='grey')
    for s in S2:
        for k in range(3): g.lathe([(0, -.85), (.13, -.85), (.15, -.82), (.15, -.35), (.165, -.33), (.165, -.27), (.15, -.25), (.15, .55), (.165, .57), (.165, .65), (.15, .67), (.15, .95), (.12, .95), (.12, .5), (0, .5)], s*.19, ty+(k-.6)*.34, tz, 'z', 18, 'grey')
    g.box(.5, .1, .6, 0, ty-.35, tz, .02, 'grey'); return ty, tz


KINDS = {**vg.KINDS, 'ak130l': (ak130l, 2), 'twin57': (twin57, 2), 'ak130r': (mirrored(ak130l), 2), 'ak630g': (ciws, 6), 'rbu6s': (rbu6s, 6)}

"""Skin, eyes, brows and hair: painted on the points of a body cut fine enough to hold it (about a millimetre on the face)."""
import bpy, math
import numpy as np
from mathutils import Vector, noise
from cloth import *
from tailor import make
def lin(h): c = np.array([(h >> 16 & 255), (h >> 8 & 255), h & 255])/255; return np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4)
def fbm(P, f, o=4, seed=0): return np.array([noise.fractal(Vector(p)*f+Vector((seed*7.1, seed*3.3, 0)), 1., 2., o) for p in P])*.5
def mix(a, b, k): return a+(b-a)*np.asarray(k)[:, None]
def masks(b):
    """The base mesh's own maps of lips, lids and nails, read at its points."""
    from body import MH; out = {}; uv = np.zeros((len(b.V), 2))
    for f, t in zip(b.B['F'], b.B['FT']):
        for i, k in zip(f, t): uv[i] = b.B['UV'][k]
    for n in ('lips', 'eyelids', 'fingernails', 'ears'):
        im = bpy.data.images.load(f'{MH}/textures/mpfb_{n}.jpg', check_existing=True); w, h = im.size; p = np.array(im.pixels[:]).reshape(h, w, -1)[:, :, 0]
        out[n] = p[np.clip((uv[:, 1]*h).astype(int), 0, h-1), np.clip((uv[:, 0]*w).astype(int), 0, w-1)]
    return out
def paintpts(o, C, R=None):
    for n, a, t in (('col', np.c_[C, np.ones(len(C))], 'FLOAT_COLOR'), ('rgh', R, 'FLOAT')):
        if a is None: continue
        q = o.data.attributes.get(n) or o.data.attributes.new(n, t, 'POINT'); q.data.foreach_set('color' if t == 'FLOAT_COLOR' else 'value', np.asarray(a, np.float32).ravel())
def flesh(b, name, keep, level=2, tone=0xc0906f, lips=0x9a5a4c, brow=0x33251a, beard=.5, grime=.4, hair=None, female=False, seed=1):
    """The part of him `keep` picks, cut fine and painted."""
    o = b.mesh(name, ('body',), keep=keep); ids = np.empty(len(o.data.vertices), np.int32); o.data.attributes['mh'].data.foreach_get('value', ids); M = masks(b)
    for n, a in M.items(): q = o.data.attributes.new(n, 'FLOAT', 'POINT'); q.data.foreach_set('value', a[ids].astype(np.float32))
    fine(o, level); P = pts(o); N = norms(o)
    def at(n): a = np.empty(len(P), np.float32); o.data.attributes[n].data.foreach_get('value', a); return a
    L = {n: at(n) for n in M}; e = np.array(b.eye); f = P[:, 1] < 0
    x, z = np.abs(P[:, 0])-e[0], P[:, 2]-e[2]; H = b.V[b.body, 2].max(); k = e[0]/.032
    big, small, pore = fbm(P, 22, 3, seed), fbm(P, 90, 3, seed+1), fbm(P, 600, 2, seed+2)
    base = lin(tone); C = np.tile(base, (len(P), 1))*(1+big*.10+small*.10+pore*.10)[:, None]
    head = P[:, 2] > b.bones['head'][0].z-.05
    # blood under the skin: cheeks, nose, ears, chin, knuckles
    red = np.exp(-((x-.012*k)**2/(.017*k)**2+(z+.036*k)**2/(.015*k)**2))*f+1.0*np.exp(-(P[:, 0]**2/(.011*k)**2+(z+.034*k)**2/(.010*k)**2))*f+.9*np.clip(L['ears'], 0, 1)*head
    if not head.all(): red = np.where(head, red, .35+.5*np.clip(small*3, 0, 1))
    C = C*(1-np.clip(red, 0, 1)[:, None]*np.array([.02, .20, .22]))
    # hollows of the eyes, lids
    lid = np.clip(L['eyelids'], 0, 1)*head; hollow = np.exp(-(x**2/(.019*k)**2+(z+.001)**2/(.012*k)**2))*f; C = C*(1-(.22*hollow+.10*lid)[:, None]*np.array([.7, 1, .95]))
    lash = np.exp(-(np.maximum(0, np.abs(x)-.012*k)/(.003*k))**2)*f*lid; 
    C = mix(C, lin(lips)*(1+small[:, None]*.25), step(L['lips'], .25, .7)*(.85 if female else .7)*head)
    # beard: a blue shadow with the hairs in it
    if beard and not female:
        jaw = step(-z, .040*k, .052*k)*step(H-P[:, 2], .10, .14)*step(P[:, 2], b.bones['head'][0].z-.035, b.bones['head'][0].z+.005)*(1-step(P[:, 1], b.eye[1]+.075, b.eye[1]+.10))*(1-step(L['lips'], .1, .4))
        nose = np.exp(-(P[:, 0]**2/(.013*k)**2+(z+.038*k)**2/(.009*k)**2)); jaw *= 1-nose; hairs = np.clip(.75+fbm(P, 1400, 2, seed+5)*1.6, 0, 1.2); C = C*(1-(jaw*beard*hairs)[:, None]*np.array([.50, .44, .38]))
    # brows: strokes that lean outward
    bx = x/k; arch = .0205+(.0035-((bx-.004)/.020)**2*.0052); w = .0036*np.clip(1-np.abs(bx-.001)/.0215, 0, 1)**.5*(.8 if female else 2.0)
    st = .5+.5*np.sin((bx*2600+(z/k)*1900+fbm(P, 260, 2, seed+7)*9)); inb = np.clip(1.25-np.abs(z/k-arch)/np.maximum(w, 1e-5), 0, 1)*(np.abs(bx-.001) < .0215)*f; C = mix(C, lin(brow), np.clip(inb*(.62+.5*st), 0, .95))
    if hair is not None:                                     # cropped hair on the scalp: a painted edge, thickened by `hairs`
        C = mix(C, lin(hair)*(1+small[:, None]*.6), scalp(b, P)*.92)
    if grime: g = np.clip(fbm(P, 14, 4, seed+9)*1.7+.12, 0, 1)*grime; C = mix(C, lin(0x4a3a2a), np.clip(g, 0, .6))
    if not head.all():
        nail = step(L['fingernails'], .3, .7)*(~head); C = mix(C, lin(0xd0a48e), nail*.7)
    R = np.clip(.52-.10*np.exp(-(P[:, 0]**2/(.02)**2))*f*head+.12*small-.15*step(L['lips'], .3, .7)*head, .25, .8); paintpts(o, C, R); o['mat'] = 'flesh'; o['bone'] = ''; return o
def scalp(b, P, low=0):
    """Where hair grows, 0 to 1: over a line from the brow by the temple and round behind the ears to the nape."""
    e = b.eye; k = e[0]/.032; y = (P[:, 1]-e[1])/k; z = (P[:, 2]-e[2])/k; x = np.abs(P[:, 0])/k; wob = fbm(P, 60, 3, 4)*.010+fbm(P, 500, 2, 5)*.006
    # height the line stands at, by how far back: forehead .062, temple .045 at y .045, before the ear -.012 at .072, behind it -.03 at .10, nape -.062
    line = np.interp(y, [-.03, .012, .030, .050, .064, .078, .092, .108, .125, .150, .2], [.064, .062, .052, .030, .010, .006, .016, -.012, -.045, -.066, -.070]); return step(z+wob*0+wob, line-.006, line+.008)
def eyes(b, name='eyes', iris=0x4c4a40, squint=0):
    """Balls with the iris painted, looking ahead."""
    o = b.mesh(name, ('helper-l-eye', 'helper-r-eye')); fine(o, 3); P = pts(o); C = np.tile(lin(0xcfc6b8), (len(P), 1))
    for s in (1, -1):
        i = P[:, 0]*s > 0; c = (P[i].min(0)+P[i].max(0))/2; r = (P[i].max(0)-P[i].min(0)).max()/2; d = (P[i]-c)/r; a = np.degrees(np.arccos(np.clip(-d[:, 1], -1, 1))); t = np.arctan2(d[:, 2], d[:, 0])
        q = C[i]; streak = .75+.35*np.abs(np.sin(t*17+np.sin(t*5)*2)); I = lin(iris)*streak[:, None]*(.7+.6*step(a, 8, 20))[:, None]; q = mix(q, lin(0xb08070), step(a, 38, 70)*.5); q = mix(q, I, 1-step(a, 25, 27.5)); q = mix(q, lin(0x1a1714), step(a, 21, 25)*(1-step(a, 26, 29))*.7); q = mix(q, np.array([.004]*3), 1-step(a, 9.5, 11)); C[i] = q
    paintpts(o, C, np.full(len(P), .12)); o['mat'] = 'eye'; o['bone'] = 'head'; return o
def hairs(b, name, thick=.012, colour=0x3a2a1c, seed=3, part=.35, crop=None):
    """A head of short hair combed back from a parting: the scalp carried out in locks. `crop(P)` thins it."""
    o = b.mesh(name, ('body',), keep=lambda m, f: m[2] > b.eye[2]-.08 and scalp(b, m[None])[0] > .02); fine(o, 3); P = pts(o); N = norms(o); s = scalp(b, P); e = b.eye
    # combed: across from the parting on top, back at the sides
    u = np.where(P[:, 0] > part*.05, 1, -1)*0+P[:, 0]*0; y = P[:, 1]-e[1]; z = P[:, 2]-e[2]; lock = np.sin((P[:, 0]*260+y*70+fbm(P, 24, 3, seed)*2.5))*.5+.5; fine_ = np.sin((P[:, 0]*1700+y*420+z*240+fbm(P, 50, 3, seed+1)*4))*.5+.5
    top = step(z, .03, .085); t = thick*(.28+.72*top)*step(s, .1, .95)*(.78+.22*lock)*(.92+.08*fine_); groove = np.exp(-((P[:, 0]-.032)/.0022)**2)*step(z, .055, .075)*(1-step(y, .10, .13)); t = t*(1-.8*groove)
    if crop: t = t*crop(P)
    setpts(o, P+N*(t+.0004)[:, None]); C = np.tile(lin(colour), (len(P), 1))*(.45+.75*fine_*(.6+.4*lock)+.25*fbm(P, 300, 2, 8))[:, None]; paintpts(o, np.clip(C, .003, 1), np.full(len(P), .62)); o['mat'] = 'hair'; o['bone'] = 'head'; return o

"""HMS Repulse's lines. Her body is her sister's (renown_lines.py); what is her own was traced off the owner's five pictures of her (1 Jan 2027): a stem that runs in under her forecastle
and out again to a deep square forefoot, and a forecastle deck that lies a metre lower at her bow. Heights in metres over her keel; frames are metres aft of her forefoot."""
import renown_lines as N
from renown_lines import table, M, DR, ZB, FIN, lerp
from hullform import Broken, fair

BOW = 121.7; F = lambda z: BOW-z
mv = lambda rows: [(f+BOW-N.BOW, v) for f, v in rows]                       # her sister's tables, counted from this ship's forefoot
KEEL, MAIN, R = mv(N.KEEL), mv(N.MAIN), N.R
DECK = sorted((F(z), v) for z, v in [(121.0, 17.15), (115, 16.95), (108, 16.7), (100, 16.4), (90, 16.1), (78, 15.9), (62, 15.65), (45, 15.48), (20, 15.4), (-60, 15.4), (-121.2, 15.4)])
k, d = table(KEEL), table(DECK)
S = {F(z): [q for q in p[:-1] if q[0] < d(F(z))-.4]+[(d(F(z)), p[-1][1])] for z, p in R.items() if z > -90}
for z in (-90, -95, -99.5, -104, -108, -112, -116):
    q = k(F(z)); S[F(z)] = [(q, .36)]+[(h, max(.36, N.lev[h](z))) for h in N.HS if h > q+.12]+[(d(F(z)), N.lev[15.4](z))]
S = fair({f: [(h*M, b*M) for h, b in q] for f, q in S.items()}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.3, up=.12, n=44)
L = Broken(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK], main=[(a, b*M) for a, b in MAIN], brk=F(ZB), camber=.018,
           stem=[(h*M, F(z)) for h, z in [(0, 121.3), (.18, 121.55), (.5, 121.66), (3.3, 121.68), (4.75, 121.55), (6.4, 121.07), (7.85, 120.35), (9.5, 119.75), (11.15, 119.43), (12.8, 119.38), (14.45, 119.61), (15.9, 120.19), (17.15, 121.1)]],
           stern=[(h*M, F(z)) for h, z in [(7.9, -118.8), (8.3, -119.8), (9.0, -120.6), (10.2, -121.05), (12.2, -121.15), (14.4, -121.0), (15.4, -120.9)]],
           plan=[(0, 0), (.04, .24), (.14, .42), (.4, .58), (.9, .7), (1.7, .8), (2.9, .89), (4.2, .95), (5.6, 1.0)],
           space=1.0, f0=BOW, base=-DR, k0=(.05, 7.9*M), bar=.45)
STATIONS = [s if s <= 0 else s+BOW-N.BOW if abs(s-N.F(ZB)) < 1e-6 else s for s in N.STATIONS]; STERN = N.STERN

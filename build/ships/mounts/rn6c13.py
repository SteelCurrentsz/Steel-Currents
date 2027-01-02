"""6-inch/50 Mark XIII in the Agincourt's casemates, Elswick's gun for her first owners: the shield lower and broader, of the same make; no photograph of hers close to has been found, so it follows the Warspite's. The outside only."""
from rncas import *
L = 6.10; SPEC = spec('6-inch/50 Mark XIII, casemate (Agincourt)', 152, L, 7.62, (-7, 13), ortho=16)
def build(): return casemate(SPEC, dict(R=1.62, H=2.10, port=(.34, .76, 1.84), round=.22, slot=(.48, .22, 1.30, 1.60), hood=1, strips=(.72, 1.25, 1.90), rail=1.05, cradle=.31, guard=(-44, 27), breech=-1.55, prof=[(.250, .84), (.250, 2.05), (.236, 2.07), (.224, 2.9), (.206, 2.92), (.170, 4.8), (.150, L-.36), (.150, L-.28), (.164, L-.22), (.164, L-.04), (.154, L)]))

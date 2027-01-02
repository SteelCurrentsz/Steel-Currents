"""3-inch/45 quick-firer on its pedestal behind a flat shield, as in the Agincourt's superstructures, Elswick's gun for her first owners: no photograph of hers close to has been found, so the mounting and the shield are those of the 12-pounder that stands at Woolwich, under a longer barrel. The outside only."""
import rn12p as M
S = dict(M.S, name='3-inch/45, pedestal mounting (Agincourt)', bore_length_m=3.43, muzzle=2.66, category='Dual purpose', elev=(-10, 30))
def build(): return M.build(S, True)

"""HMS Implacable's lines. She was the Illustrious's own form drawn out for four shafts and a second hangar (no body plan of
hers is to be had), so these are the Illustrious's frames, off the Admiralty's drawings of that ship (illustrious_lines.py),
each one and a third per cent further apart to her 233.5 metres and floated four tenths of a metre deeper, at her
29 ft 4 in. Frames are still counted as the Illustrious's are; heights are feet over the underside of her keel."""
from illustrious_lines import smooth, KEEL, DECK, PLAN, END, STATIONS, STERN, HD, LG, UG, f
from hullform import Form
FT = .3048; SC = 1.0136; DR = 29.33; FD = 71.7
L = Form(smooth, keel=KEEL, deck=DECK, plan=PLAN, space=FT*SC, f0=f(351.4), base=-DR*FT, k0=(0, 24), bar=.5, **END)
if __name__ == '__main__':
    v = wp = 0; dr = DR*FT
    for i in range(500):
        z = -116+230*(i+.5)/500; a = 0
        for j in range(80): y = -dr+dr*(j+.5)/80; a += (L.half(z, y) if y > L.y(L.foot(L.f(z))) else 0)*dr/80*2
        v += a*230/500; wp += 2*L.half(z, 0)*230/500
    print('volume', round(v), 'tonnes', round(v*1.025), 'waterplane', round(wp))

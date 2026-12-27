"""Where a baking ray met nothing the picture is left black: a scratch on his skin. Each such point takes the nearest
that did meet something. figure.py does this itself; `python mend.py <dir> <who...>` does it to pictures already baked."""
import sys
import numpy as np
from scipy import ndimage as nd


def mend(col, *others, reach=10):
    miss = nd.binary_dilation(col[..., :3].max(2) < 1e-3, iterations=2)      # and the half-dark points along its edge
    far, (y, x) = nd.distance_transform_edt(miss, return_indices=True)
    k = miss & (far <= reach)
    for a in (col, *others): a[k] = a[y[k], x[k]]
    return int(k.sum())


if __name__ == '__main__':
    from PIL import Image
    for who in sys.argv[2:]:
        f = [f'{sys.argv[1]}/{who}_{c}.png' for c in ('col', 'nrm')]
        im = [Image.open(p) for p in f]
        a = [np.array(i, np.float32)/255 for i in im]
        print(who, mend(*a))
        for q, p in zip(a, f): Image.fromarray(np.uint8(q*255+.5)).save(p)

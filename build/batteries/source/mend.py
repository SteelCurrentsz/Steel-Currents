import numpy as np
def mend(obs, col, orm, save=None):
    """Faces too small for the bake to have reached take their neighbour's paint; blank texels take the nearest painted ones (for mipmaps)."""
    from scipy.ndimage import distance_transform_edt
    W, H = col.size; A = np.empty(W*H*4, np.float32); col.pixels.foreach_get(A); A = A.reshape(H, W, 4); B = np.empty(W*H*4, np.float32); orm.pixels.foreach_get(B); B = B.reshape(H, W, 4)
    blank = ((A[..., :3] > .996).all(-1) & (B[..., :3] > .996).all(-1)) | ((A[..., :3] < .002).all(-1) & (B[..., :3] < .002).all(-1)); print('MEND blank texels', round(float(blank.mean()), 3))
    tot = 0; smp = np.concatenate([A[..., :3], B[..., :3]], -1)
    for ob in obs:
        me = ob.data; uv = me.uv_layers.active.data; U = np.empty(len(uv)*2, np.float32); uv.foreach_get('uv', U); U = U.reshape(-1, 2); bad = set(); cen = {}
        me.calc_loop_triangles(); TC = {}
        for t in me.loop_triangles: TC.setdefault(t.polygon_index, []).append((t.area, U[list(t.loops)].mean(0)))
        val = {}; tiny = set()
        def tex(P):          # as the game's sampler reads it, between texels
            x, y = P[:, 0]*W-.5, P[:, 1]*H-.5; i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = (x-i)[:, None], (y-j)[:, None]; g = lambda a, b: smp[np.clip(b, 0, H-1), np.clip(a, 0, W-1)]
            return (g(i, j)*(1-u)+g(i+1, j)*u)*(1-v)+(g(i, j+1)*(1-u)+g(i+1, j+1)*u)*v
        for p in me.polygons:
            L = sorted(TC.get(p.index, [(0, U[p.loop_start])]), key=lambda t: -t[0]); cen[p.index] = L[0][1]; S = np.array([t[1] for t in L]); x = np.clip((S[:, 0]*W).astype(int), 0, W-1); y = np.clip((S[:, 1]*H).astype(int), 0, H-1)
            if blank[y, x].all() and p.area < .02: bad.add(p.index)
            q = U[p.loop_start:p.loop_start+p.loop_total]*(W, H); r = np.roll(q, -1, 0)
            if abs((q[:, 0]*r[:, 1]-r[:, 0]*q[:, 1]).sum())/2 < 3 and p.area < .02: tiny.add(p.index)
            val[p.index] = tex(np.concatenate([S[:1], U[p.loop_start:p.loop_start+p.loop_total]]))
        N = {}
        for p in me.polygons:
            for e in p.edge_keys: N.setdefault(e, []).append(p.index)
        for i in tiny:       # clashing with every neighbour, in paint or shine
            n = [k for e in me.polygons[i].edge_keys for k in N[e] if k != i]
            if n and min(np.abs(val[i]-val[k][0]).max() for k in n) > .30: bad.add(i)
        if bad:
            E = {}
            for p in me.polygons:
                for e in p.edge_keys: E.setdefault(e, []).append(p.index)
            left = set(bad)
            for _ in range(6):
                done = set()
                for i in left:
                    for n in sorted({n for e in me.polygons[i].edge_keys for n in E[e] if n != i and n not in left}, key=lambda n: -me.polygons[n].area):
                        p = me.polygons[i]; U[p.loop_start:p.loop_start+p.loop_total] = cen[n]; cen[i] = cen[n]; done.add(i); break
                left -= done
                if not done: break
            uv.foreach_set('uv', U.ravel()); ar = sorted((me.polygons[i].area for i in bad), reverse=True); print('MEND', ob.name, len(bad), 'left', len(left), 'largest cm2', [round(a*1e4, 3) for a in ar[:3]]); tot += len(bad)
    if blank.any() and not blank.all():
        i = distance_transform_edt(blank, return_distances=False, return_indices=True)
        for X, im in ((A, col), (B, orm)): X = X[i[0], i[1]]; im.pixels.foreach_set(X.ravel()); im.update(); im.save()
    return tot
if __name__ == '__main__':
    import bpy, sys, importlib, finish
    n = sys.argv[1]; bpy.ops.wm.open_mainfile(filepath=f'{finish.OUT}/{n}.blend'); names = [p.name for p in importlib.import_module(n).build()[0]]; obs = {k: bpy.data.objects[k] for k in names}
    T = [x.image for m in {o.data.materials[0] for o in obs.values()} for x in m.node_tree.nodes if x.type == 'TEX_IMAGE']; print([t.name for t in T])
    col = [t for t in T if t.name.startswith('col')][0]; orm = [t for t in T if t.name.startswith('orm')][0]; print('TOTAL', mend(list(obs.values()), col, orm))
    bpy.ops.wm.save_mainfile(); finish.export(obs, n)

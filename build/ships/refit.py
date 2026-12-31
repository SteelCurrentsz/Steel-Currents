"""Steel Currents: Naval Battles. Give a ship's finished .glb new mountings of one kind and touch nothing else of her: every
other piece keeps the very numbers it had, whichever scripts drew it.

  python build/ships/refit.py hyuga rk28 assets/models/IJN-Hyuga-blender.glb

Her file's SEATS say where they stand and KINDS how they are drawn. The nodes of the same names (`Rocket_P1`,
`Rocket_P1_Guns`) are taken out and the new ones put in their places in the list. Then build/brand.mjs marks the file, and
build/refit-data.mjs puts the same kind into her data module."""
import json, os, struct, sys, tempfile, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run, bpy
from common import stand

SIZE = {5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4}; WIDE = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}


def read(f):
    b = open(f, 'rb').read(); n = struct.unpack_from('<I', b, 12)[0]; return json.loads(b[20:20+n]), memoryview(b)[20+n+8:]


def main():
    ship, kind, glb = sys.argv[1:4]; bpy.ops.wm.read_factory_settings(use_empty=True); S = importlib.import_module(ship); parts = []; seats = [q for q in S.SEATS if q[0] == kind]
    tr = stand(parts, seats, S.KINDS); mats = run.materials(); seat = {q[1]: list(map(float, q[2:])) for q in seats}
    for p in parts: run.place(p, mats, (seat[p.name], kind, list(tr[kind])) if p.name in seat else None)
    t = os.path.join(tempfile.mkdtemp(), 'new.glb'); bpy.ops.export_scene.gltf(filepath=t, export_format='GLB', export_yup=True, export_texcoords=False, export_apply=True, export_extras=True)
    (A, ab), (B, bb) = read(glb), read(t); names = [m['name'] for m in A['materials']]; new = {n['name']: n for n in B['nodes']}
    assert set(new) <= {n['name'] for n in A['nodes']}, set(new)-{n['name'] for n in A['nodes']}
    buf, views, acc, had = bytearray(), [], [], {}

    def take(which, i):
        """An accessor's numbers, carried over as they are."""
        if (which, i) in had: return had[which, i]
        j, b = (A, ab) if which == 'a' else (B, bb); a = dict(j['accessors'][i]); v = j['bufferViews'][a['bufferView']]; assert 'byteStride' not in v; o = v.get('byteOffset', 0)+a.pop('byteOffset', 0); n = a['count']*SIZE[a['componentType']]*WIDE[a['type']]
        buf.extend(b'\0'*(-len(buf) % 4)); w = {'buffer': 0, 'byteOffset': len(buf), 'byteLength': n}
        if 'target' in v: w['target'] = v['target']
        a['bufferView'] = len(views); views.append(w); buf.extend(b[o:o+n]); acc.append(a); had[which, i] = len(acc)-1; return had[which, i]
    meshes = []
    for n in A['nodes']:
        q = new.get(n['name']); w = 'b' if q else 'a'; m = json.loads(json.dumps((B if q else A)['meshes'][(q or n)['mesh']]))
        for p in m['primitives']:
            if q: m_ = B['materials'][p['material']]; p['material'] = names.index(m_['name']) if m_['name'] in names else (names.append(m_['name']), A['materials'].append(m_), len(names)-1)[2]
            p['attributes'] = {k: take(w, i) for k, i in p['attributes'].items()}; p['indices'] = take(w, p['indices'])
        if q: n['extras'] = q.get('extras', {}); [n.pop(k, None) for k in ('translation', 'rotation', 'scale', 'matrix')]; n.update({k: q[k] for k in ('translation', 'rotation', 'scale', 'matrix') if k in q})
        n['mesh'] = len(meshes); meshes.append(m)
    A['meshes'], A['accessors'], A['bufferViews'] = meshes, acc, views; buf.extend(b'\0'*(-len(buf) % 4)); A['buffers'] = [{'byteLength': len(buf)}]
    s = json.dumps(A, separators=(',', ':'), ensure_ascii=False).encode(); s += b' '*(-len(s) % 4)
    open(glb, 'wb').write(struct.pack('<4sII', b'glTF', 2, 12+8+len(s)+8+len(buf))+struct.pack('<I4s', len(s), b'JSON')+s+struct.pack('<I4s', len(buf), b'BIN\0')+buf); print(len(new), 'pieces of', kind, 'put in', glb, len(buf), 'bytes')


main()

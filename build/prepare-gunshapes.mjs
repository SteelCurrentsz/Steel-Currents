// The shape of every gun ashore as the battle knows it: her model, as it is
// drawn, cut into small cells, each saying which part of her fills it.
//
//   node build/prepare-gunshapes.mjs        writes shared/gunshape.data.js
//
// Run it again after a gun's model or its place in the pit changes. What each
// cell is called is `partAt` below; what a part is worth and what losing it
// costs is shared/gunparts.js.
import { writeFileSync } from 'node:fs';
import * as THREE from '../vendor/three.module.js';
globalThis.self ??= globalThis;
const { buildBattery } = await import('../client/js/render/battery.js');
const { loadBatteries } = await import('../client/js/render/batteryModel.js');
const { GUN_PARTS } = await import('../shared/gunparts.js');

const IDS = ['flak88', 'merville', 'longues', 'katyusha', 'oscarsborg', 'drum', 'todt', 'townsley', 'karl', 'gustav'];
await loadBatteries(IDS.filter((id) => id !== 'flak88' && id !== 'gustav'));

/** What a face of this mesh belongs to. `n` its piece's name, `l` its middle in the piece that carries it, `w` in the gun's frame. */
function partAt(id, n, l, w, gun) {
  const two = GUN_PARTS[id].includes('barrel1');
  const k = two ? gun : 0;
  if (id === 'katyusha') {
    if (n.includes('rocket') || n === 'round') return 'rockets';
    if (n === 'kat_rack' || n === 'kat_rod' || n === 'kat_screw') return 'rack';
    if (n === 'kat_turn') return 'mount';
    return w.z > 0.35 ? 'cab' : 'chassis';
  }
  if (n === 'tube') return l.z > 0.6 ? `barrel${k}` : 'breech';
  if (n === 'cradle') return 'breech';
  if (id === 'karl') return w.z > -2.2 && n === 'karl_carriage' ? 'mount' : 'chassis';
  if (id === 'gustav') return w.y > 9.6 && Math.abs(w.x) < 1.7 && w.z > -6 ? 'breech' : w.y > 7 ? 'mount' : 'chassis';
  if (id === 'drum') return n === 'drum_ring' ? 'mount' : 'shield';
  if (id === 'todt') return 'shield';
  if (id === 'oscarsborg' || id === 'longues') return l.z > (id === 'longues' ? 0.6 : 0.4) && l.y > 0.4 ? 'shield' : 'mount';
  if (id === 'merville') return l.y > 0.55 && l.z > 0.1 ? 'shield' : 'mount';
  return 'mount';
}

const out = {};
for (const id of IDS) {
  const built = buildBattery(id);
  const spin = built.turn;
  for (const s of spin) s.rotation.y = 0;
  if (built.launcher) built.launcher.pose(built.launcher.travel);
  built.group.updateMatrixWorld(true);
  // Which mesh is which: what runs back is the tube, what lifts with it the
  // cradle, the rest goes by its own name.
  const what = (m) => {
    let name = m.name || '', gun = 0, sp = -1;
    for (let q = m; q; q = q.parent) {
      if (!name && q.name) name = q.name;
      const g = built.guns.findIndex((u) => u.node === q);
      if (g >= 0) { name = 'tube'; gun = g; }
      const s = spin.indexOf(q); if (s >= 0) sp = s;
    }
    if (name !== 'tube') {
      const c = built.guns.findIndex((u) => { for (let q = m.parent; q; q = q.parent) if (q === u.node.parent && q !== spin[0] && q !== spin[1] && q !== built.group) return true; return false; });
      if (c >= 0) { name = 'cradle'; gun = c; }
    }
    if (built.launcher?.rockets.some((r) => { for (let q = m; q; q = q.parent) if (q === r.node) return true; return false; })) name = 'round';
    if (sp > 0 && built.guns.length > 1) gun = sp;
    return { name, gun, sp };
  };
  const tris = [];
  const box = new THREE.Box3();
  const pivots = spin.length ? spin.map((s) => { const v = new THREE.Vector3().setFromMatrixPosition(s.matrixWorld); return [v.x, v.z]; }) : [[0, 0]];
  built.group.traverse((m) => {
    if (!m.isMesh) return;
    // The pit's own furniture is not the gun: bags, boards, ready rounds.
    if (m.material.name !== 'battery' && m.material.type !== 'MeshPhongMaterial') return;
    const { name, gun, sp } = what(m);
    // The base stays put when she trains.
    if (spin.length && sp < 0 && id !== 'drum') return;
    const g = m.geometry, p = g.attributes.position, ix = g.index;
    const [from, count] = g.userData.cuts?.[0] || [0, ix ? ix.count : p.count];
    const inv = new THREE.Matrix4();
    const frame = name === 'tube' ? built.guns[Math.min(gun, built.guns.length - 1)].mouth || m.parent : spin[Math.max(0, sp)] || built.group;
    inv.copy(frame.matrixWorld).invert();
    const v = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()];
    for (let i = from; i < from + count; i += 3) {
      for (let k = 0; k < 3; k++) { const j = ix ? ix.getX(i + k) : i + k; v[k].fromBufferAttribute(p, j).applyMatrix4(m.matrixWorld); }
      const pv = pivots[Math.max(0, sp)] || pivots[0];
      tris.push({ s: Math.max(0, sp), name, gun, inv, pv, v: v.map((q) => [q.x - pv[0], q.y, q.z - pv[1]]) });
    }
  });
  // One grid a mounting, in its own frame about what it trains on.
  const grids = pivots.map((pv, s) => {
    const mine = tris.filter((t) => t.s === s);
    box.makeEmpty();
    const q = new THREE.Vector3();
    for (const t of mine) for (const c of t.v) box.expandByPoint(q.set(...c));
    const size = box.getSize(new THREE.Vector3());
    const cell = Math.min(0.5, Math.max(0.12, Math.max(size.x, size.y, size.z) / 90));
    const lo = [box.min.x - cell / 2, box.min.y - cell / 2, box.min.z - cell / 2];
    const n = [size.x, size.y, size.z].map((d) => Math.ceil(d / cell) + 1);
    const a = new Uint8Array(n[0] * n[1] * n[2]);
    // Asked point by point, not face by face: a tube's faces run its whole length.
    const w = new THREE.Vector3(), l = new THREE.Vector3();
    const put = (x, y, z, t) => {
      const i = Math.floor((x - lo[0]) / cell), j = Math.floor((y - lo[1]) / cell), k = Math.floor((z - lo[2]) / cell);
      const at = i + n[0] * (j + n[1] * k);
      w.set(x + t.pv[0], y, z + t.pv[1]);
      const name = partAt(id, t.name, l.copy(w).applyMatrix4(t.inv), w, t.gun);
      const part = GUN_PARTS[id].indexOf(name);
      if (part < 0) throw new Error(`${id}: no such part ${name}`);
      // A barrel or a breech is never hidden by the plate it shares a cell with.
      if (!a[at] || part < a[at] - 1) a[at] = part + 1;
    };
    for (const t of mine) {
      const [A, B, C] = t.v;
      const e = Math.max(...[[A, B], [B, C], [C, A]].map(([p, r]) => Math.hypot(p[0] - r[0], p[1] - r[1], p[2] - r[2])));
      const st = Math.max(1, Math.ceil(e / (cell * 0.5)));
      for (let i = 0; i <= st; i++) for (let j = 0; i + j <= st; j++) {
        const u = i / st, q = j / st, o = 1 - u - q;
        put(A[0] * o + B[0] * u + C[0] * q, A[1] * o + B[1] * u + C[1] * q, A[2] * o + B[2] * u + C[2] * q, t);
      }
    }
    // Run lengths: a letter for the part, how many in base 36.
    let str = '', run = 1;
    for (let i = 1; i <= a.length; i++) {
      if (i < a.length && a[i] === a[i - 1]) { run++; continue; }
      str += String.fromCharCode(65 + a[i - 1]) + (run > 1 ? run.toString(36) : '');
      run = 1;
    }
    const mids = GUN_PARTS[id].map((_, k) => {
      let c = 0, x = 0, y = 0, z = 0;
      for (let i = 0; i < a.length; i++) if (a[i] === k + 1) { c++; x += i % n[0]; y += Math.floor(i / n[0]) % n[1]; z += Math.floor(i / n[0] / n[1]); }
      return c ? [x, y, z].map((d, i) => +(lo[i] + (d / c + 0.5) * cell).toFixed(2)) : null;
    });
    return { at: pv.map((d) => +d.toFixed(3)), lo: lo.map((d) => +d.toFixed(3)), n, cell: +cell.toFixed(4), mids, d: str };
  });
  // The bore: where each barrel's breech end and mouth are, in its mounting's frame.
  const bores = built.guns.map((u, i) => {
    const s = pivots.length > 1 ? i : 0;
    const m = u.mouth || u.node;
    const r = new THREE.Vector3().setFromMatrixPosition(m.matrixWorld), e = new THREE.Vector3(0, 0, u.muzzleZ).applyMatrix4(m.matrixWorld);
    return { s, root: [r.x - pivots[s][0], r.y, r.z - pivots[s][1]].map((d) => +d.toFixed(2)), end: [e.x - pivots[s][0], e.y, e.z - pivots[s][1]].map((d) => +d.toFixed(2)) };
  });
  out[id] = { grids, bores };
  console.log(id, grids.map((g) => `${g.n.join('x')} at ${g.cell} (${(g.d.length / 1024).toFixed(1)} KB) ${GUN_PARTS[id].map((q, k) => `${q}:${g.mids[k] || '-'}`).join('  ')}`).join('\n   '));
}
writeFileSync(new URL('../shared/gunshape.data.js', import.meta.url),
  `// Written by build/prepare-gunshapes.mjs off the guns' own models. Do not edit.\nexport const GUN_SHAPES = ${JSON.stringify(out)};\n`);

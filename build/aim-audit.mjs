// Does every gun aboard point where the game lays it?
//
//   node build/aim-audit.mjs                # every ship in the yard
//   node build/aim-audit.mjs takao iowa     # just these
//   VERBOSE=1 node build/aim-audit.mjs kirov
//   TOL=4 node build/aim-audit.mjs          # degrees allowed off (default 6)
//
// The game lays a mounting by turning it about its own Y: the main battery
// (game.js) and every light gun with a sector (scene.js layMounts) set
// rotation.y to the bearing in her own frame, and layMount sets it to the
// bearing less `userData.rest`. Either way, a mounting turned to bearing b
// must have its barrels looking along b. And it raises its guns by turning
// `userData.gunNode` about X, barrels along +Z, so a negative turn must lift
// the muzzles, and its muzzles (where shell, flash and tracer leave) must be
// at the ends of its barrels.
//
// So each mounting is turned to 0 (rest, in layMount's terms), its cradle
// laid level, and its barrels found off its own faces: the cradle's faces
// that lie furthest out from the trunnion, the muzzle ends. Their bearing
// must be the mounting's rest bearing; their elevation level; raised 20 deg,
// the muzzles must go up; and the published muzzles must be near those ends.

import * as THREE from '../vendor/three.module.js';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { SHIP_ORDER, SHIP_CLASSES } from '../shared/ships.js';

const VERBOSE = !!process.env.VERBOSE;
const TOL = Number(process.env.TOL || 6) * Math.PI / 180;
const RAD = 180 / Math.PI;
const V = new THREE.Vector3();

const wrap = (a) => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };

/** Every vertex under `root` (not under `skip`), in `frame`'s own coordinates. */
function points(root, frame, skip = null) {
  frame.updateWorldMatrix(true, true);
  const inv = new THREE.Matrix4().copy(frame.matrixWorld).invert();
  const out = [];
  root.traverse((o) => {
    if (skip && o !== root) for (let p = o; p && p !== root; p = p.parent) if (p === skip) return;
    if (!o.isMesh || !o.geometry || !o.geometry.attributes.position) return;
    if (o.visible === false) return;
    const pos = o.geometry.attributes.position;
    const m = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld);
    const step = Math.max(1, Math.floor(pos.count / 20000));
    for (let i = 0; i < pos.count; i += step) {
      V.fromBufferAttribute(pos, i).applyMatrix4(m);
      out.push([V.x, V.y, V.z]);
    }
  });
  return out;
}

/** Points along every edge of every face under `root`, 0.1 m apart, in `frame`'s coordinates. */
function edgeSamples(root, frame) {
  frame.updateWorldMatrix(true, true);
  const inv = new THREE.Matrix4().copy(frame.matrixWorld).invert();
  const out = [];
  const A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3();
  root.traverse((o) => {
    if (!o.isMesh || !o.geometry || !o.geometry.attributes.position || o.visible === false) return;
    const pos = o.geometry.attributes.position, idx = o.geometry.index;
    const m = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld);
    const n = idx ? idx.count : pos.count;
    const at = (k, v) => v.fromBufferAttribute(pos, idx ? idx.getX(k) : k).applyMatrix4(m);
    for (let t = 0; t + 2 < n; t += 3) {
      at(t, A); at(t + 1, B); at(t + 2, C);
      for (const [p, q] of [[A, B], [B, C], [C, A]]) {
        const steps = Math.min(200, Math.ceil(p.distanceTo(q) / 0.1));
        for (let i = 0; i <= steps; i++) {
          const f = i / steps;
          out.push([p.x + (q.x - p.x) * f, p.y + (q.y - p.y) * f, p.z + (q.z - p.z) * f]);
        }
      }
    }
  });
  return out;
}

/**
 * The barrels' bore line off a cradle's faces, in the cradle's frame: the
 * direction from the trunnion to the muzzle ends (the faces reaching
 * furthest out, within 4% of the furthest), and how far out they are.
 */
function boreOf(pts) {
  if (pts.length < 8) return null;
  let far = 0;
  for (const p of pts) far = Math.max(far, Math.hypot(p[0], p[1], p[2]));
  const tips = pts.filter((p) => Math.hypot(p[0], p[1], p[2]) > far * 0.96);
  let x = 0, y = 0, z = 0;
  for (const p of tips) { x += p[0]; y += p[1]; z += p[2]; }
  x /= tips.length; y /= tips.length; z /= tips.length;
  const h = Math.hypot(x, z);
  return { bearing: Math.atan2(x, z), elev: Math.atan2(y, h), far, tip: [x, y, z] };
}

/**
 * The barrels' line by the shape of what elevates: the long axis of the
 * cradle's points seen from above (barrels are its longest part), pointing
 * to the end that reaches further from the trunnion (the muzzles; a breech
 * stops short behind it).
 */
function axisOf(pts, house = []) {
  if (pts.length < 8) return null;
  let mx = 0, mz = 0;
  for (const p of pts) { mx += p[0]; mz += p[2]; }
  mx /= pts.length; mz /= pts.length;
  let sxx = 0, szz = 0, sxz = 0;
  for (const p of pts) { const x = p[0] - mx, z = p[2] - mz; sxx += x * x; szz += z * z; sxz += x * z; }
  const th = 0.5 * Math.atan2(2 * sxz, szz - sxx);   // angle off +Z toward +X
  const ax = Math.sin(th), az = Math.cos(th);
  let lo = Infinity, hi = -Infinity;
  for (const p of pts) { const t = p[0] * ax + p[2] * az; lo = Math.min(lo, t); hi = Math.max(hi, t); }
  const l1 = (szz + sxx) / 2 + Math.sqrt(((szz - sxx) / 2) ** 2 + sxz * sxz), l2 = (szz + sxx) - l1;
  const elong = Math.sqrt(l1 / Math.max(1e-9, l2));
  // Which end is the muzzles: the slimmer one, seen from the side (a barrel
  // is a hand through; a breech, a cradle, a loading tray are not).
  const span = hi - lo, band = span * 0.12;
  const yr = (f) => { let a = Infinity, b = -Infinity; for (const p of pts) { const t = p[0] * ax + p[2] * az; if (f(t)) { a = Math.min(a, p[1]); b = Math.max(b, p[1]); } } return b - a; };
  const yHi = yr((t) => t > hi - band), yLo = yr((t) => t < lo + band);
  // Better still: which end stands out of the house. Barrels run out past the
  // gunhouse's face, or the shield; the breech is inside it.
  let fore, why = 'slim';
  let hLo = Infinity, hHi = -Infinity;
  for (const p of house) { const t = p[0] * ax + p[2] * az; if (Math.abs(p[0] * az - p[2] * ax) > 6) continue; hLo = Math.min(hLo, t); hHi = Math.max(hHi, t); }
  const pf = hi - hHi, pa = hLo - lo;
  if (house.length && Math.abs(pf - pa) > 0.4) { fore = pf > pa; why = 'proud'; }
  else if (yHi < yLo / 1.3) fore = true;
  else if (yLo < yHi / 1.3) fore = false;
  else fore = hi >= -lo;
  return { why, pf, pa, bearing: fore ? th : wrap(th + Math.PI), out: fore ? hi : -lo, back: fore ? -lo : hi, elong, yHi, yLo, sure: Math.max(yHi, yLo) / Math.max(1e-6, Math.min(yHi, yLo)) };
}

function auditMount(m, kind, i) {
  const ud = m.userData;
  const node = ud.gunNode || m;
  const name = `${kind} ${i}${ud.name ? ` (${ud.name})` : ''}`;
  const keep = { ry: m.rotation.y, rx: node.rotation.x };
  const faults = [];
  // Which bearing the game takes "rotation.y = 0" to be.
  const usesLay = kind !== 'main' && !ud.sector;
  const zeroAt = usesLay ? (ud.rest || 0) : 0;
  m.rotation.y = 0;
  if (node !== m) node.rotation.x = 0;
  m.updateWorldMatrix(true, true);
  let info = '';
  const tr = node !== m ? [node.position.x, node.position.y, node.position.z] : [0, 0, 0];
  const rel = (pts) => pts.map((p) => [p[0] - tr[0], p[1] - tr[1], p[2] - tr[2]]);
  let own = node !== m ? points(node, m) : [];
  const empty = node !== m && own.length < 8;
  if (empty) faults.push('its cradle is empty: the barrels never elevate');
  const elevates = node !== m && !empty;
  if (!elevates) own = points(m, m);
  // A cradle that is no cradle: its trunnion outside the mounting, laid
  // near upright, or muzzles out past anything drawn.
  if (node !== m) {
    const all = points(m, m);
    let lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
    for (const p of all) for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], p[c]); hi[c] = Math.max(hi[c], p[c]); }
    const size = Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]);
    const out = tr.some((v, c) => v < lo[c] - 0.5 || v > hi[c] + 0.5);
    if (out) faults.push(`its trunnion (${tr.map((v) => v.toFixed(1)).join(', ')}) is outside the mounting`);
    if (Math.abs(keep.rx) > 1.2 && kind !== 'rocket') faults.push(`its barrels are drawn ${(-keep.rx * RAD).toFixed(0)} deg up at rest`);
    const mz = ud.muzzles || [];
    if (mz.some((p) => p.length() > size + 1)) faults.push(`its muzzles are ${Math.max(...mz.map((p) => p.length())).toFixed(0)} m from its trunnion`);
  }
  const house = elevates ? rel(points(m, m, node)) : [];
  const ax = axisOf(rel(own), house);
  if (!ax) faults.push('no faces to find its barrels by');
  else {
    const off = wrap(ax.bearing - zeroAt);
    info = `axis ${(ax.bearing * RAD).toFixed(1)} (wants ${(zeroAt * RAD).toFixed(1)}) elong ${ax.elong.toFixed(1)} out ${ax.out.toFixed(2)} back ${ax.back.toFixed(2)} ends ${ax.yHi.toFixed(2)}/${ax.yLo.toFixed(2)} ${ax.why} ${ax.pf.toFixed(2)}/${ax.pa.toFixed(2)}`;
    // Where the game takes its barrels to point: the cradle's +Z, in the
    // mounting's frame. That must be where it lays the mounting...
    if (elevates) {
      const q = new THREE.Quaternion();
      node.getWorldQuaternion(q);
      const qm = new THREE.Quaternion();
      m.getWorldQuaternion(qm);
      const d = new THREE.Vector3(0, 0, 1).applyQuaternion(qm.invert().multiply(q));
      const offZ = wrap(Math.atan2(d.x, d.z) - zeroAt);
      if (Math.abs(offZ) > TOL) faults.push(`its cradle looks ${(offZ * RAD).toFixed(0)} deg off where she lays it`);
    }
  }
  // Published muzzles at their barrels' ends: down each bore line (the
  // muzzle's own x and y in the cradle, along its Z) the furthest the
  // cradle's faces reach must be where the muzzle is.
  const mz = ud.muzzles;
  if (elevates && mz && mz.length) {
    const cp = edgeSamples(node, node);
    let worst = 0, wi = -1;
    mz.forEach((p, k) => {
      let tip = -Infinity;
      for (const q of cp) if (Math.hypot(q[0] - p.x, q[1] - p.y) < 0.3) tip = Math.max(tip, q[2]);
      const d = tip === -Infinity ? Infinity : tip - p.z;
      if (Math.abs(d) > Math.abs(worst)) { worst = d; wi = k; }
    });
    // ...and its barrels must lie down that line: faces behind every muzzle
    // for most of the last metre and a half (else the barrels are drawn
    // pointing some other way than the muzzles say).
    let thin = 1;
    for (const p of mz) {
      const L = Math.min(1.5, Math.max(0.4, p.z * 0.5)), bins = new Set();
      for (const q of cp) if (Math.hypot(q[0] - p.x, q[1] - p.y) < 0.3 && q[2] <= p.z + 0.1 && q[2] >= p.z - L) bins.add(Math.floor((p.z - q[2]) / (L / 10)));
      thin = Math.min(thin, bins.size / 10);
    }
    info += ` along ${thin.toFixed(1)}`;
    if (thin < 0.3) faults.push('no barrel lies down the line its muzzles fire along');
    info += ` muzzle ${Number.isFinite(worst) ? worst.toFixed(2) : 'none'}`;
    if (!Number.isFinite(worst)) faults.push('no barrel down the line of one of its muzzles');
    else if (worst > 0.5) faults.push(`its muzzles are ${worst.toFixed(1)} m short of its barrels' ends`);
    else if (worst < -0.5) faults.push(`its muzzles are ${(-worst).toFixed(1)} m out past its barrels' ends`);
  }
  m.rotation.y = keep.ry;
  node.rotation.x = keep.rx;
  m.updateWorldMatrix(true, true);
  return { name, faults, info };
}

async function auditShip(id) {
  const cls = SHIP_CLASSES[id];
  await loadShips([id], null, { quiet: true }).catch(() => {});
  const built = buildShip(id);
  const out = [];
  const lists = [['main', built.turrets], ['sec', built.secMounts], ['aa', built.aaMounts],
    ['torp', built.torpMounts], ['rbu', built.rbuMounts], ['rocket', built.rocketMounts]];
  for (const [kind, list] of lists) {
    (list || []).forEach((m, i) => {
      // Tubes are trained banks, not barrels from a trunnion; their muzzles
      // are checked by the tube tests.
      if (kind === 'torp') return;
      out.push(auditMount(m, kind, i));
    });
  }
  return out;
}

async function main() {
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : SHIP_ORDER;
  let bad = 0;
  for (const id of ids) {
    if (!SHIP_CLASSES[id]) { console.log(`no such ship: ${id}`); continue; }
    let rows;
    try { rows = await auditShip(id); } catch (e) { console.log(`${id}: build failed: ${e.message}`); bad++; continue; }
    const wrong = rows.filter((r) => r.faults.length);
    console.log(`${SHIP_CLASSES[id].name} [${id}]: ${rows.length} mountings, ${wrong.length} wrong`);
    for (const r of VERBOSE ? rows : wrong) console.log(`   ${r.name}: ${r.faults.join('; ') || 'ok'}  [${r.info}]`);
    if (wrong.length) bad++;
  }
  return bad ? 1 : 0;
}

if (process.argv[1] && process.argv[1].endsWith('aim-audit.mjs')) main().then((code) => process.exit(code));

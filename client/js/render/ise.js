// IJN Ise, drawn from the owner's model of her sister Hyuga.
//
// The second pair of Japan's Great War dreadnoughts as rebuilt in 1937: two
// hundred and sixteen metres, twelve 35.6 cm/45 in six twin turrets -- two
// forward, two back to back amidships and two aft -- a pagoda of a bridge, a
// single funnel and twenty-five knots.
//
// Her hull, her pagoda, her funnel and her mainmast, her turrets and her
// guns are the model -- "Japanese Battleship Hyuga" by kriss50
// (https://skfb.ly/ptuAM), under Creative Commons Attribution 4.0; the two
// sisters were alike to the rivet in 1941 -- cut by
// build/prepare-ise-hull.mjs (see build/kriss-hull.mjs), and put together by
// krissShip.js with her armour and her insides.
//
// The model draws her sixteen 14 cm in the battery under her upper deck, from
// abaft her funnel to No.2's barbette, and cut free of her they train (see
// build/prepare-ise-hull.mjs). But it draws the battery as an open trench
// down her side: her forecastle deck stops short of her side, her side stops
// at her upper deck under it, and there is no inner wall behind the guns, so
// that from abeam the sea showed straight through her. So her casemates are
// built here (see CASEMATES in iseLines.js): her forecastle deck carried out
// to her side, her side carried up to it with a port for each gun, the
// battery's inner wall, and a rail and a lip along the deck's new edge. And
// under her bridge, between the after end of her forward 12.7 cm sponson and
// where the wall of the deck over the battery takes up again, the model
// draws no wall either: it is plated here too.
//
// She wears the Satsuma's colours and her look (satsumaLook.js), as her
// sister the Hyuga does. Her mainmast yard is the model's flat sheet taken
// off her (see build/prepare-ise-hull.mjs), drawn here as the round spar it
// was. And where the model's bow section meets the citadel's, 63.2 m
// forward, the two do not follow the same line and the sea showed through
// the slit between them: a bulkhead closes it (seams.js).
import * as D from './iseHull.data.js';
import { krissShip } from './krissShip.js';
import { satsumaGuns } from './yamatoGuns.js';
import * as THREE from '../../../vendor/three.module.js';
import { box } from './shipkit.js';
import { seamPlates, rod } from './seams.js';
import { BATTERY_WALL, CASEMATES, along } from './iseLines.js';

const SHIP = krissShip({
  id: 'ise', data: D,
  paints: { steel: 0x6b6d73, steelDark: 0x4e5055, gun: 0x6b6d73, gunDark: 0x4e5055, deckDark: 0x736c66 },
  // In the Satsuma's look at its full strength, her paint the shade it is
  // (not lightened as a dark ship's is).
  look: 'satsuma', weathered: true, lift: false,
  // Her 25 mm triples: the Satsuma's own, textured as her model draws them
  // (yamatoGuns.js); her 12.7 cm her own model's.
  own: { light: satsumaGuns },
  // Her belt from forward of No.1 to abaft No.6, her armour deck over it, and
  // the barbettes of her six turrets.
  armour: { citadel: [-70, 65], deck: 4.4, foot: -3.0, inset: 0.6, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const iseSurfaceY = SHIP.surfaceY;
/**
 * The wall of the deck over her battery where the model has none, under her
 * bridge: from her upper deck to the deck over it, at the 8.8 m the wall
 * stands out either side, along her the gap's length.
 */
export const BRIDGE_GAP = { x: 8.8, y0: 7.05, y1: 9.56, z0: 25.4, z1: 28.35, t: 0.12 };
export { BATTERY_WALL, CASEMATES } from './iseLines.js';
/**
 * The open quarter of No.3's barbette: its circle [x, z] and radius, from and
 * to (degrees round from ahead, to starboard), and from her deck to under
 * the plate her turret stands on.
 */
export const BARBETTE3 = { c: [0, -10.12], r: 4.74, a: [-57, 3], y: [7.0, 9.6] };
const sideAt = (z) => along(CASEMATES.side, z);
const roofAt = (z) => along(CASEMATES.roof, z);
const WALL_END = BATTERY_WALL.line[BATTERY_WALL.line.length - 1][0];
const wallAt = (z) => (z <= WALL_END ? along(BATTERY_WALL.line, z) : CASEMATES.fore.wall);
const innerAt = (z) => Math.min(z <= WALL_END ? Math.max(wallAt(z), CASEMATES.inner) : CASEMATES.fore.deck, sideAt(z) - 0.06);
const WELL = CASEMATES.well;
/** The model's slanting forecastle edge abaft the battery, x at z. */
const wellAt = (z) => WELL.a[1] + ((WELL.b[1] - WELL.a[1]) * (z - WELL.a[0])) / (WELL.b[0] - WELL.a[0]);
/** Where that edge meets the inner wall: forward of it, the battery's deck. */
const WELL_END = (() => {
  let lo = CASEMATES.z0, hi = WELL.b[0];
  for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (wellAt(m) < innerAt(m)) lo = m; else hi = m; }
  return lo;
})();
/** The planking over the corner inboard of the inner wall, at x, z. */
const wellDeckAt = (x, z) => {
  if (z < CASEMATES.z0 || x <= wellAt(z)) return WELL.y;
  const i = innerAt(z);
  return x >= i ? roofAt(z) : WELL.y + ((roofAt(z) - WELL.y) * (x - wellAt(z))) / (i - wellAt(z));
};
/**
 * Where her side must stand open for her 14 cm, [z0, z1] along her: wherever
 * a gun's barrel crosses her side trained anywhere over its arc, and abreast
 * its shield, with a hand's breadth to spare; two ports with less than
 * fifteen centimetres of side between them are one.
 */
const SHIELD = 1.45, PIER = 0.15;
export function ports(mounts, reach) {
  const out = [];
  for (const m of mounts) {
    if (m.x <= 0) continue;
    // Its shield, where it comes within a hand of her side.
    const gap = sideAt(m.z) - CASEMATES.t - m.x;
    const half = gap < SHIELD ? Math.sqrt(SHIELD * SHIELD - gap * gap) : 0;
    let lo = half ? m.z - half : Infinity, hi = half ? m.z + half : -Infinity;
    for (let a = m.angle - m.arc; a <= m.angle + m.arc + 1e-9; a += 0.005) {
      for (let s = 0; s <= reach + 0.2; s += 0.05) {
        const x = m.x + s * Math.sin(a), z = m.z + s * Math.cos(a);
        // Wherever it is in her side's thickness, with a barrel's girth to
        // spare: at a fine angle to her side it is in it for metres.
        const o = sideAt(z);
        if (x >= o - CASEMATES.t - 0.18 && x <= o + 0.1) { lo = Math.min(lo, z - 0.2); hi = Math.max(hi, z + 0.2); }
      }
    }
    out.push([lo, hi]);
  }
  out.sort((p, q) => p[0] - q[0]);
  const merged = [];
  for (const p of out) {
    const last = merged[merged.length - 1];
    if (last && p[0] - last[1] < PIER) last[1] = Math.max(last[1], p[1]);
    else merged.push([...p]);
  }
  return merged;
}
/** Her mainmast yard: across her, at the height and station of the model's. */
export const YARD = { y: 39.4, z: -41.12, span: 9.9, r: 0.09 };
/** Where her bow section's plating meets her citadel's. */
export const SEAMS = [63.17];
/** The Satsuma's colours for her shell, as build/kriss-paints.mjs paints it. */
export const SHELL = { bottom: 0x5c3427, boot: 0x17181b, side: 0x6b6d73 };
function batteryWalls(g, ctx) {
  const { M } = ctx;
  seamPlates(g, ctx, SEAMS, SHELL);
  {
    const y = new THREE.Mesh(new THREE.CylinderGeometry(YARD.r * 0.6, YARD.r, YARD.span / 2, 8), M.steelDark);
    // Two arms tapering to their ends, out from the mast either side.
    for (const sgn of [-1, 1]) {
      const arm = y.clone();
      arm.rotation.z = -sgn * Math.PI / 2;
      arm.position.set(sgn * YARD.span / 4, YARD.y, YARD.z);
      g.add(arm);
      // And its lift, from near its end up to the mast.
      rod(g, M.steelDark, [sgn * 3.2, YARD.y + 0.05, -41.27], [sgn * 0.08, 41.9, -41.27]);
    }
  }
  const w = BRIDGE_GAP;
  for (const sgn of [-1, 1]) {
    box(g, M.steel, w.t, w.y1 - w.y0, w.z1 - w.z0, sgn * (w.x - w.t / 2), (w.y0 + w.y1) / 2, (w.z0 + w.z1) / 2);
  }
  casemates(g, ctx);
}
/** Her casemate deck, her side up to it with its ports, and her battery's inner wall (see CASEMATES). */
function casemates(g, ctx) {
  const C = CASEMATES;
  const sec = ctx.CLS.secondary;
  const P = ports(sec.mounts, sec.reach);
  const open = (z) => P.some(([a, b]) => z > a + 1e-6 && z < b - 1e-6);
  // Stations along her: every half metre, and the ends of every port.
  const zs = new Set();
  for (let z = C.z0; z < C.z1; z += 0.5) zs.add(+z.toFixed(3));
  zs.add(C.z1);
  for (const [a, b] of P) { zs.add(a); zs.add(b); }
  const Z = [...zs].filter((z) => z >= C.z0 && z <= C.z1).sort((a, b) => a - b);
  const lin = (hex) => { const c = new THREE.Color(hex); return [c.r, c.g, c.b]; };
  const STEEL = lin(SHELL.side), WOOD = lin(0x736c66);
  const parts = { deck: { p: [], c: [] }, steel: { p: [], c: [] } };
  // A quad, a b c d round it, as two triangles.
  const quad = (k, col, a, b, c, d) => {
    const q = parts[k];
    for (const v of [a, b, c, a, c, d]) { q.p.push(...v); q.c.push(...col); }
  };
  for (const sgn of [-1, 1]) {
    const X = (x) => sgn * x;
    for (let i = 1; i < Z.length; i++) {
      const za = Z[i - 1], zb = Z[i], zm = (za + zb) / 2;
      const ya = roofAt(za), yb = roofAt(zb);
      const ia = innerAt(za), ib = innerAt(zb), oa = sideAt(za), ob = sideAt(zb);
      // Her deck, out to her side, planked over and plated under.
      quad('deck', WOOD, [X(ia), ya, za], [X(oa), ya, za], [X(ob), yb, zb], [X(ib), yb, zb]);
      quad('steel', STEEL, [X(ia), ya - C.under, za], [X(oa), ya - C.under, za], [X(ob), yb - C.under, zb], [X(ib), yb - C.under, zb]);
      // Her side: whole, or up to the sill of a port.
      const top = open(zm) ? [C.sill, C.sill] : [ya - C.under, yb - C.under];
      for (const off of [0, C.t]) {
        quad('steel', STEEL, [X(oa - off), C.foot, za], [X(ob - off), C.foot, zb], [X(ob - off), top[1], zb], [X(oa - off), top[0], za]);
      }
      if (open(zm)) quad('steel', STEEL, [X(oa), C.sill, za], [X(ob), C.sill, zb], [X(ob - C.t), C.sill, zb], [X(oa - C.t), C.sill, za]);
      // The battery's inner wall, up to the deck over it.
      if ((za < WALL_END) === (zb <= WALL_END)) {
        const wa = wallAt(za), wb = wallAt(zb);
        quad('steel', STEEL, [X(wa), BATTERY_WALL.y0, za], [X(wb), BATTERY_WALL.y0, zb], [X(wb), yb - C.under, zb], [X(wa), ya - C.under, za]);
      }
      // The lip along the deck's edge: its outer face, its inner and its top.
      for (const off of [0, C.t]) quad('steel', STEEL, [X(oa - off), ya, za], [X(ob - off), yb, zb], [X(ob - off), yb + C.lip, zb], [X(oa - off), ya + C.lip, za]);
      quad('steel', STEEL, [X(oa), ya + C.lip, za], [X(ob), yb + C.lip, zb], [X(ob - C.t), yb + C.lip, zb], [X(oa - C.t), ya + C.lip, za]);
    }
    // The jambs of her ports.
    for (const [a, b] of P) {
      for (const z of [a, b]) {
        if (z <= C.z0 || z >= C.z1) continue;
        const o = sideAt(z), y = roofAt(z) - C.under;
        quad('steel', STEEL, [X(o), C.sill, z], [X(o - C.t), C.sill, z], [X(o - C.t), y, z], [X(o), y, z]);
      }
    }
    // Where the inner wall turns in to No.2's barbette, across to the
    // battery's inboard side forward of it.
    {
      const z = WALL_END, y = roofAt(z) - C.under;
      quad('steel', STEEL, [X(along(BATTERY_WALL.line, z)), BATTERY_WALL.y0, z], [X(C.fore.wall), BATTERY_WALL.y0, z], [X(C.fore.wall), y, z], [X(along(BATTERY_WALL.line, z)), y, z]);
    }
    // Her side forward of the battery as the model draws it, and its lip.
    {
      const { a, b, c, d } = C.fore.plate;
      const at = (p, q, z) => { const k = (z - p[0]) / (q[0] - p[0]); return [p[1] + (q[1] - p[1]) * k, p[2] + (q[2] - p[2]) * k]; };
      const foot = (z) => at(...(z <= b[0] ? [a, b] : [b, c]), z)[1];
      const steps = [C.z1, b[0], c[0]];
      for (let i = 1; i < steps.length; i++) {
        const za = steps[i - 1], zb = steps[i];
        const [xa, ya] = at(d, c, za), [xb, yb] = at(d, c, zb);
        quad('steel', STEEL, [X(xa), foot(za), za], [X(xb), foot(zb), zb], [X(xb), yb, zb], [X(xa), ya, za]);
        quad('steel', STEEL, [X(xa - 0.02), ya - C.lip, za], [X(xb - 0.02), yb - C.lip, zb], [X(xb - 0.02), yb, zb], [X(xa - 0.02), ya, za]);
        quad('steel', STEEL, [X(xa), ya, za], [X(xb), yb, zb], [X(xb - 0.02), yb, zb], [X(xa - 0.02), ya, za]);
      }
    }
    // The scrap of corner forward of the after bulkhead between the model's
    // slanting edge and the inner wall (see CASEMATES.well): planked over and
    // plated under, out to where the battery's deck takes over.
    {
      const W = [];
      for (let z = C.z0; z < WELL_END; z += 0.5) W.push(z);
      W.push(WELL_END);
      for (let i = 1; i < W.length; i++) {
        const za = W[i - 1], zb = W[i];
        const ia = wellAt(za) - WELL.tuck, ib = wellAt(zb) - WELL.tuck, oa = innerAt(za), ob = innerAt(zb);
        const ya = roofAt(za), yb = roofAt(zb);
        quad('deck', WOOD, [X(ia), WELL.y, za], [X(oa), ya, za], [X(ob), yb, zb], [X(ib), WELL.y, zb]);
        quad('steel', STEEL, [X(ia), WELL.y - C.under, za], [X(oa), ya - C.under, za], [X(ob), yb - C.under, zb], [X(ib), WELL.y - C.under, zb]);
      }
      // And under the model's edge abaft the bulkhead, down to her upper deck.
      const n = Math.ceil((C.z0 - WELL.a[0]) / 0.5);
      for (let k = 0; k < n; k++) {
        const za = WELL.a[0] + ((C.z0 - WELL.a[0]) * k) / n, zb = WELL.a[0] + ((C.z0 - WELL.a[0]) * (k + 1)) / n;
        quad('steel', STEEL, [X(wellAt(za)), WELL.floor, za], [X(wellAt(zb)), WELL.floor, zb], [X(wellAt(zb)), WELL.y, zb], [X(wellAt(za)), WELL.y, za]);
      }
    }
    // And the bulkhead across her after end, with the lip along its top: from
    // her side in to the model's edge.
    const z = C.z0, y = roofAt(z), w0 = wellAt(z), i0 = innerAt(z);
    quad('steel', STEEL, [X(i0), C.foot, z], [X(sideAt(z)), C.foot, z], [X(sideAt(z)), y + C.lip, z], [X(i0), y + C.lip, z]);
    quad('steel', STEEL, [X(w0), C.foot, z], [X(i0), C.foot, z], [X(i0), y + C.lip, z], [X(w0), WELL.y + C.lip, z]);
    // Her rail: along the model's slanting edge from her after deckhouse,
    // across the after end where her deck drops to her upper deck, and along
    // her side.
    const R = C.rail;
    const edge = [];
    {
      const za = WELL.a[0] + 0.6, zb = z + R.in, n = Math.ceil((zb - za) / (R.every * 0.87));
      for (let k = 0; k < n; k++) { const zz = za + ((zb - za) * k) / n; edge.push([wellAt(zz) - R.in, zz]); }
    }
    for (let x = wellAt(z + R.in) - R.in; x < sideAt(z) - R.in; x += R.every) edge.push([x, z + R.in]);
    const n = Math.ceil((C.z1 - 0.3 - z) / R.every);
    for (let k = 0; k <= n; k++) { const zz = z + R.in + ((C.z1 - 0.3 - z - R.in) * k) / n; edge.push([sideAt(zz) - R.in, zz]); }
    edge.push([R.to[1], R.to[0]]);
    const railY = (x, zz) => (zz < WELL_END && x < innerAt(zz) ? wellDeckAt(x, zz) : roofAt(zz));
    edge.forEach(([x, zz], k) => {
      const y = k === edge.length - 1 ? roofAt(C.z1) + 0.11 : railY(x, zz);
      if (k < edge.length - 1) rod(g, ctx.M.steel, [X(x), y, zz], [X(x), y + R.h[1], zz], R.post);
      if (k) {
        const [px, pz] = edge[k - 1], py = railY(px, pz);
        for (const h of R.h) rod(g, ctx.M.steel, [X(px), py + h, pz], [X(x), y + h, zz], R.bar);
      }
    });
  }
  // No.3's barbette: the model leaves the quarter of it forward and to port
  // open from her deck up to the plate it carries her turret on, a hole into
  // the hollow of it under that plate's overhang. Plated round, on its own
  // circle, to where the plating the model draws to starboard of it begins.
  {
    const B = BARBETTE3, n = Math.ceil((B.a[1] - B.a[0]) / 3);
    const at = (k) => { const a = ((B.a[0] + ((B.a[1] - B.a[0]) * k) / n) * Math.PI) / 180; return [B.c[0] + B.r * Math.sin(a), B.c[1] + B.r * Math.cos(a)]; };
    for (let k = 0; k < n; k++) {
      const [xa, za] = at(k), [xb, zb] = at(k + 1);
      quad('steel', STEEL, [xa, B.y[0], za], [xb, B.y[0], zb], [xb, B.y[1], zb], [xa, B.y[1], za]);
    }
  }
  const mats = ctx.materials();
  for (const [k, mat] of [['deck', mats.deck], ['steel', mats.plating]]) {
    const q = parts[k];
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(q.p, 3));
    geo.setAttribute('color', new THREE.Float32BufferAttribute(q.c, 3));
    geo.computeVertexNormals();
    const n = geo.getAttribute('normal'), pos = geo.getAttribute('position');
    const uv = new Float32Array(pos.count * 2);
    for (let i = 0; i < pos.count; i++) {
      const ax = Math.abs(n.getX(i)), ay = Math.abs(n.getY(i)), az = Math.abs(n.getZ(i));
      const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
      if (ay >= ax && ay >= az) { uv[i * 2] = x; uv[i * 2 + 1] = z; } else if (ax >= az) { uv[i * 2] = z; uv[i * 2 + 1] = y; } else { uv[i * 2] = x; uv[i * 2 + 1] = y; }
    }
    geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    const mesh = new THREE.Mesh(geo, mat);
    mesh.name = `casemates-${k}`;
    g.add(mesh);
  }
}
export const buildIse = () => SHIP.build(batteryWalls);
export const iseParts = SHIP.parts;

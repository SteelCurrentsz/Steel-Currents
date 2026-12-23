// Her bridge, from the inside.
//
// The hull models are built to be looked at from outside: the bridge on every
// one of them is a block with its windows painted on. The human view puts a
// man on his feet aboard her, and a man who goes up to the bridge expects to
// be stood in *her* bridge: the room that is behind those windows, on the deck
// it is really on, the shape her plating makes it.
//
// So every ship has her own. `bridgeSpots.js` holds where each one is -- its
// deck, its deckhead, the outline of its plating, the ground outside its
// doors -- measured off her own model (build/bridges/). This builds the room
// inside that outline and fits it out as her navy fitted a ship of her kind:
// a British cruiser's open compass platform with its binnacle and voice pipes
// and no wheel, an American pilot house with the wheel in it (inside a
// foot and a half of armour, on the fast battleships), a German bridge where
// she is steered by two press buttons, a Japanese one lined with great
// binoculars, a missile ship's consoles, a boat's conning tower round its
// periscopes. What stands in it comes from the bridge kit (bridgeKit.js).
//
// Everything is to scale, in metres, because the man standing in it is: his
// eye is a metre and sixty off the deck.

import * as THREE from '../../../vendor/three.module.js';
import { MODERN_SHIPS } from '../../../shared/ships.js';
import { BRIDGES, SAME_BRIDGE } from './bridgeSpots.js';
import { SCOPES } from './scopemasts.js';
import { Assembly, Faces, faceFrame, faceMaterial, footprint, kitMaterial, palette, partMesh, partOf, piece, PATTERN } from './bridgeKit.js';

const WALL = 0.09;    // from her plating in to the lining
const PROUD = 0.03;   // and how far this stands outside her own plating
const SILL = 1.06;    // the bottom of the windows
const HEAD = 2.02;    // and the top
const BODY = 0.26;    // how close a man's eye comes to anything

/** How every navy painted and fitted her bridges. */
const NAVY = {
  usa: { out: 0x6b757c, paint: 0xaeb8ae, lead: 0xc9cec6, deck: [0x5b3a2e, PATTERN.lino], trim: 0x343a40, frame: 'trim', win: 0.62, bar: 0.13 },
  gbr: { out: 0x858f94, paint: 0xcfcab4, lead: 0xe0dcc9, deck: [0x7d6242, PATTERN.planks], trim: 0x4a4d4a, frame: 'brass', win: 0.7, bar: 0.11 },
  ger: { out: 0x868d92, paint: 0xc8c7b6, lead: 0xdcdaca, deck: [0x77603f, PATTERN.planks], trim: 0x3b3f43, frame: 'trim', win: 0.5, bar: 0.14 },
  jpn: { out: 0x6e7478, paint: 0xa1a797, lead: 0xc3c5b4, deck: [0x7a3f2e, PATTERN.lino], trim: 0x35342f, frame: 'brass', win: 0.78, bar: 0.08 },
  fra: { out: 0x828a90, paint: 0xbfc3b8, lead: 0xdadbce, deck: [0x7a6244, PATTERN.planks], trim: 0x3a3f45, frame: 'brass', win: 0.66, bar: 0.12 },
  ita: { out: 0x8b9296, paint: 0xd3cdba, lead: 0xe4dfcf, deck: [0x80603f, PATTERN.planks], trim: 0x44443f, frame: 'brass', win: 0.6, bar: 0.12 },
  sov: { out: 0x7d878d, paint: 0xb4c0b6, lead: 0xdadcd0, deck: [0x5a4438, PATTERN.lino], trim: 0x3a4249, frame: 'trim', win: 0.64, bar: 0.13 },
  ned: { out: 0x7e868b, paint: 0xc6c6b4, lead: 0xdcdacb, deck: [0x7d6242, PATTERN.planks], trim: 0x3e4246, frame: 'brass', win: 0.64, bar: 0.11 },
  chn: { out: 0x8b979d, paint: 0xc3ccc8, lead: 0xe2e5e0, deck: [0x3d4a45, PATTERN.lino], trim: 0x3a4046, frame: 'trim', win: 0.95, bar: 0.14 },
  arg: { out: 0x7f888d, paint: 0xcbc9b6, lead: 0xdedccd, deck: [0x7d6242, PATTERN.planks], trim: 0x45494a, frame: 'brass', win: 0.62, bar: 0.12 },
};
/** What a missile ship's is, whoever built her. */
const MODERN = { paint: 0xbfc6c4, lead: 0xe0e4e1, trim: 0x3b4147, frame: 'trim', win: 0.95, bar: 0.15 };

/** Fast battleships whose wheel stands inside the armoured tower in the middle of the pilot house. */
const ARMOURED = new Set(['iowa', 'missouri', 'montana', 'northcarolina', 'massachusetts']);
/** Japanese ships too big to be steered from the compass bridge: the wheel is decks below. */
export const MODERN_FIT = new Set(['guangzhou', 'sovremenny', 'slava', 'nakhimov', 'burke', 'ticonderoga', 'nimitz', 'ford', 'cdg', 'kuznetsov', 'missouri']);

/** What the bridge of each kind of ship is called on the line over the screen. */
const TITLE = { sub: 'Conning tower', island: 'Island bridge', compass: 'Compass platform', house: 'Bridge — wheelhouse', cockpit: 'Cockpit' };

/** Her bridge as it was measured, or her donor's on a design made in the yard. */
export function bridgeOf(cls, at = null) {
  const own = BRIDGES[cls.id] || BRIDGES[SAME_BRIDGE[cls.id]];
  if (own) return own;
  const id = at?.id || cls.custom?.blueprint?.superstructure;
  const b = id && (BRIDGES[id] || BRIDGES[SAME_BRIDGE[id]]);
  if (!b) return null;
  // Another ship's bridge, set down where her superstructure was.
  const s = at?.s ?? 1;
  const z = Math.max(...b.p.filter((_, i) => i & 1));
  const lift = at ? at.y(b.f, z) - b.f : 0;
  const out = { f: b.f + lift, p: b.p.map((v) => v * s), o: b.o };
  if (b.r) out.r = b.f + lift + (b.r - b.f) * Math.max(1, s);
  if (b.d) out.d = b.d.map(([e, u]) => [e, u * s]);
  if (b.w) out.w = [b.w[0] * s, b.w[1] * s, b.w[2], b.w[3], b.w[4], 0.15 * s];
  return out;
}

/** A block of a room for a ship nobody has measured, so she is never without one. */
function guessed(cls) {
  const B = cls.hull.beam, L = cls.hull.length;
  const w = Math.min(3.2, B * 0.24), z = L * 0.08, f = (cls.hull.freeboard || B * 0.25) + 7;
  return { f, r: f + 2.4, p: [w, z - 4.6, w, z - 1, w * 0.6, z, -w * 0.6, z, -w, z - 1, -w, z - 4.6] };
}

function kindOf(cls, b) {
  if (cls.type === 'SS') return 'sub';
  if (['pt', 'sboat', 'higgins', 'lcm'].includes(cls.id)) return 'cockpit';
  if (cls.type === 'CV') return 'island';
  return b.o ? 'compass' : 'house';
}

// ---------------------------------------------------------- plane geometry --

const len = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);
/** The outline moved `d` metres outward (inward if less than nothing), corner for corner. */
function offset(P, d) {
  const n = P.length, out = [];
  for (let i = 0; i < n; i++) {
    const a = P[(i + n - 1) % n], b = P[i], c = P[(i + 1) % n];
    const l1 = len(a, b), l2 = len(b, c);
    const n1 = [(b[1] - a[1]) / l1, -(b[0] - a[0]) / l1], n2 = [(c[1] - b[1]) / l2, -(c[0] - b[0]) / l2];
    const k = Math.max(0.35, 1 + n1[0] * n2[0] + n1[1] * n2[1]);
    out.push([b[0] + (n1[0] + n2[0]) / k * d, b[1] + (n1[1] + n2[1]) / k * d]);
  }
  return out;
}
function inPoly(P, x, z) {
  let on = false;
  for (let i = 0, j = P.length - 1; i < P.length; j = i++) {
    const [ax, az] = P[i], [bx, bz] = P[j];
    if ((az > z) !== (bz > z) && x < (bx - ax) * (z - az) / (bz - az) + ax) on = !on;
  }
  return on;
}
/** How far a point is inside the walls: less than nothing outside them. */
function depthIn(P, x, z) {
  let d = Infinity;
  for (let i = 0, n = P.length; i < n; i++) {
    const a = P[i], b = P[(i + 1) % n], l = len(a, b) || 1;
    const t = Math.max(0, Math.min(1, ((x - a[0]) * (b[0] - a[0]) + (z - a[1]) * (b[1] - a[1])) / (l * l)));
    d = Math.min(d, Math.hypot(a[0] + (b[0] - a[0]) * t - x, a[1] + (b[1] - a[1]) * t - z));
  }
  return inPoly(P, x, z) ? d : -d;
}
/** The outline with its hollows filled: what a set of planes can cut out of her. */
export function convexHull(P) {
  const q = P.map((p) => [p[0], p[1]]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const half = (pts) => {
    const h = [];
    for (const p of pts) {
      while (h.length > 1 && (h[h.length - 1][0] - h[h.length - 2][0]) * (p[1] - h[h.length - 2][1]) - (h[h.length - 1][1] - h[h.length - 2][1]) * (p[0] - h[h.length - 2][0]) <= 1e-9) h.pop();
      h.push(p);
    }
    h.pop();
    return h;
  };
  return [...half(q), ...half(q.reverse())];
}
/** Where a line across the room at z meets its walls. */
function across(P, z) {
  const xs = [];
  for (let i = 0, n = P.length; i < n; i++) {
    const a = P[i], b = P[(i + 1) % n];
    if ((a[1] > z) !== (b[1] > z)) xs.push(a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]));
  }
  return xs.length < 2 ? null : [Math.min(...xs), Math.max(...xs)];
}

// ---------------------------------------------------------- the room --

/**
 * Build her bridge. The kit has to be in (`loadBridgeKit`). Returns
 *   group    the model, in her frame, hidden until it is wanted
 *   walk     the map a man walks it on, her own wings and all
 *   stand    where he is put down
 *   planes   what of her own model has to be cut away for it to be seen:
 *            [nx, ny, nz, d] facing out; inside all of them is cut
 *   where(x, z)  'house' in the room, else the side he is on
 *   scopes   a boat's periscopes
 */
export function buildBridge(cls, superAt = null, opts = {}) {
  const b = bridgeOf(cls, superAt) || guessed(cls);
  const kind = kindOf(cls, b);
  const modern = MODERN_FIT.has(cls.id);
  const navy = { ...(NAVY[cls.nation] || NAVY.usa), ...(modern ? MODERN : null) };
  const open = !!b.o;
  const P0 = [];
  for (let i = 0; i < b.p.length; i += 2) P0.push([b.p[i], b.p[i + 1]]);
  const xs = P0.map((p) => p[0]), zs = P0.map((p) => p[1]);
  const xm = (Math.min(...xs) + Math.max(...xs)) / 2, front = Math.max(...zs), back = Math.min(...zs);
  // In the room's own frame: x across from its middle, z from its front, y off its deck.
  const P = P0.map((p) => [p[0] - xm, p[1] - front]);
  const H = open ? 3.2 : Math.max(1.92, Math.min(kind === 'sub' ? 2.2 : 2.5, (b.r ? b.r - b.f : 2.4) - 0.03));
  const R = {
    cls, b, kind, modern, navy, open, H, P,
    out: offset(P, PROUD), inn: offset(P, -WALL),
    W: Math.max(...xs) - Math.min(...xs), D: front - back,
    head: Math.min(HEAD, H - 0.13), nation: cls.nation,
  };
  R.hw = R.W / 2;
  R.sill = Math.min(SILL, R.head - 0.62);
  const paint = open || kind === 'cockpit' ? (opts.paint ?? navy.out) : navy.paint;
  R.pal = palette({ paint, trim: navy.trim, cream: navy.lead });
  R.solid = new Assembly(R.pal, !open);
  R.faces = new Faces();
  R.glass = [];
  R.moves = {};
  R.cards = [];
  R.needles = [];
  R.levers = [];
  R.rects = [];
  R.shade = [];
  R.outside = [opts.paint ?? navy.out, 0.6, 0];

  shell(R);
  if (kind === 'sub') fitSub(R);
  else if (kind === 'cockpit') fitCockpit(R);
  else if (modern) fitModern(R);
  else fitHouse(R);

  const g = new THREE.Group();
  g.name = 'bridge-room';
  g.position.set(xm, b.f, front);
  const mesh = new THREE.Mesh(R.solid.geometry(), kitMaterial());
  g.add(mesh);
  const fm = faceMaterial(NAVY[cls.nation] ? cls.nation : 'usa', kind === 'sub');
  g.add(new THREE.Mesh(R.faces.geometry(), fm));
  if (R.shade.length) g.add(shadeMesh(R.shade));
  if (R.glass.length) g.add(glassMesh(R.glass));
  for (const k in R.moves) g.add(R.moves[k]);
  const cards = cardMesh(R.cards, fm);
  if (cards) g.add(cards);
  const needles = needleMesh(R.needles);
  if (needles) g.add(needles);
  g.traverse((o) => { o.userData.dynamic = true; o.castShadow = false; });
  g.visible = false;

  const ways = walkMap(R, xm, front);
  const cut = convexHull(offset(P, PROUD + 0.05));
  const planes = [];
  for (let i = 0; i < cut.length; i++) {
    const a = cut[i], c = cut[(i + 1) % cut.length], l = len(a, c);
    if (l < 1e-6) continue;
    const n = [(c[1] - a[1]) / l, -(c[0] - a[0]) / l];
    planes.push([n[0], 0, n[1], -(n[0] * (a[0] + xm) + n[1] * (a[1] + front))]);
  }
  planes.push([0, 1, 0, -(b.f + (open ? 2.3 : H + 0.035))], [0, -1, 0, b.f - 0.07]);

  const v = new THREE.Vector3(), q = new THREE.Quaternion(), m4 = new THREE.Matrix4(), one = new THREE.Vector3(1, 1, 1), Z = new THREE.Vector3(0, 0, 1);
  const lay = (inst, list, turn) => {
    if (!inst) return;
    list.forEach((c, i) => { q.setFromAxisAngle(Z, turn(c)); inst.setMatrixAt(i, m4.copy(c.at).multiply(m4b.makeRotationFromQuaternion(q))); });
    inst.instanceMatrix.needsUpdate = true;
  };
  const m4b = new THREE.Matrix4();
  void v; void one;
  const scopes = kind === 'sub' ? (SCOPES[cls.id] || []).map((s) => ({ ...s, mesh: R.moves[`scope:${s.kind}`] })) : [];
  const said = { rudder: NaN, throttle: NaN, heading: NaN };
  const br = {
    group: g, walk: ways.map, stand: ways.stand, planes, kind, scopes, cls,
    spot: { floor: b.f, front, x0: xm, z: (front + back) / 2, width: R.W, depth: R.D, height: H, kind },
    title: TITLE[kind], doors: R.doors.map((d) => ({ x: d.mid[0] + xm, z: d.mid[1] + front, out: d.n })),
    items: R.items,
    where(x, z) {
      if (inPoly(P, x - xm, z - front)) return 'house';
      if (z < back + 0.2 && Math.abs(x - xm) < R.hw) return 'aft';
      return x > xm ? 'port' : 'starboard';
    },
    /**
     * The wheel over to her rudder, the telegraphs on what she is rung up to
     * (-1 astern .. 1 full), the compasses on her heading and every needle
     * where it should be. `scopesUp` is how far up her periscopes are, 0 to 1.
     */
    set({ rudder = 0, throttle = 0, heading = 0, speed = 0, depth = 0, hours = null, scopesUp = null } = {}) {
      if (scopesUp) for (const s of scopes) if (s.mesh) s.mesh.position.y = -1.5 * (1 - (scopesUp[s.kind] ?? 1));
      if (Math.abs(rudder - said.rudder) < 0.002 && Math.abs(throttle - said.throttle) < 0.002 && Math.abs(heading - said.heading) < 0.0008) return;
      said.rudder = rudder; said.throttle = throttle; said.heading = heading;
      if (R.moves.wheel) R.moves.wheel.rotation.z = -rudder * (R.pointer ? 1.9 : 4.5);
      for (const l of R.levers) l.rotation.z = R.modern ? 0 : throttle * 2.3 * (l.userData.flip || 1);
      if (R.modern) for (const l of R.levers) l.rotation.x = throttle * 0.55;
      lay(cards, R.cards, () => -heading);
      const t = hours ?? 9.4;
      lay(needles, R.needles, (c) => {
        if (c.k === 'rudder') return rudder * 1.9;
        if (c.k === 'rpm') return 2.3 - Math.abs(throttle) * 3.8;
        if (c.k === 'knots') return 2.3 - Math.min(1, Math.abs(speed) / 20.6) * 4.6;
        if (c.k === 'depth') return 2.3 - Math.min(1, depth / (cls.nation === 'usa' || cls.nation === 'gbr' ? 137 : 200)) * 4.6;
        if (c.k === 'hour') return -t / 6 * Math.PI;
        if (c.k === 'minute') return -(t % 1) * 2 * Math.PI;
        return -0.35;
      });
    },
    dispose() {
      g.removeFromParent();
      g.traverse((o) => { if (o.isMesh) { o.geometry.dispose(); if (o.isInstancedMesh) o.dispose(); } });
    },
  };
  br.set({});
  return br;
}

/** Roughly where her bridge is, before it is built: the middle of it, on its deck. */
buildBridge.seat = (cls, superAt = null) => {
  const b = bridgeOf(cls, superAt);
  if (!b) return null;
  let x = 0, z = 0;
  for (let i = 0; i < b.p.length; i += 2) { x += b.p[i]; z += b.p[i + 1]; }
  return { x: x * 2 / b.p.length, y: b.f, z: z * 2 / b.p.length };
};

// ---------------------------------------------------------- her plating --

/** One stretch of wall between u0 and u1 along an edge, y0 to y1 up it. */
function panel(R, e, u0, u1, y0, y1, ends = true) {
  if (u1 - u0 < 1e-4 || y1 - y0 < 1e-4) return;
  const { a, b, A, B, L } = e, k0 = u0 / L, k1 = u1 / L;
  const I = (k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k], O = (k) => [A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k];
  const i0 = I(k0), i1 = I(k1), o0 = O(k0), o1 = O(k1), S = R.solid, h = R.open ? 9 : R.H;
  const at = (p, y) => [p[0], y, p[1]];
  // Darker where it meets the deck and the deckhead.
  const cuts = [y0, ...[0.16, h - 0.16].filter((y) => y > y0 + 0.02 && y < y1 - 0.02), y1];
  const ao = (y) => (y < 0.02 || y > h - 0.02 ? 120 : 245);
  for (let j = 0; j + 1 < cuts.length; j++) {
    const p = cuts[j], q = cuts[j + 1];
    S.quad(at(i0, p), at(i1, p), at(i1, q), at(i0, q), 'paint', { ao: [ao(p), ao(p), ao(q), ao(q)] });
  }
  S.quad(at(o1, y0), at(o0, y0), at(o0, y1), at(o1, y1), R.outside, { inside: false });
  if (!ends) return;
  if (y1 < h - 0.01) S.quad(at(i0, y1), at(i1, y1), at(o1, y1), at(o0, y1), 'paint');
  if (y0 > 0.01) S.quad(at(o0, y0), at(o1, y0), at(i1, y0), at(i0, y0), 'paint');
  if (u0 > 1e-3) S.quad(at(o0, y0), at(i0, y0), at(i0, y1), at(o0, y1), 'paint');
  if (u1 < L - 1e-3) S.quad(at(i1, y0), at(o1, y0), at(o1, y1), at(i1, y1), 'paint');
}
/** A bar laid along a wall just inside it. */
function bar(R, e, u0, u1, y0, y1, d0, d1, slot, o) {
  const p = (u, d) => [e.a[0] + e.t[0] * u - e.n[0] * d, e.a[1] + e.t[1] * u - e.n[1] * d];
  const c = [p(u0, d0), p(u1, d0), p(u1, d1), p(u0, d1)], S = R.solid, at = (i, y) => [c[i][0], y, c[i][1]];
  S.quad(at(3, y0), at(2, y0), at(2, y1), at(3, y1), slot, o);
  S.quad(at(1, y0), at(0, y0), at(0, y1), at(1, y1), slot, o);
  S.quad(at(3, y1), at(2, y1), at(1, y1), at(0, y1), slot, o);
  S.quad(at(0, y0), at(1, y0), at(2, y0), at(3, y0), slot, o);
  S.quad(at(0, y0), at(3, y0), at(3, y1), at(0, y1), slot, o);
  S.quad(at(2, y0), at(1, y0), at(1, y1), at(2, y1), slot, o);
}

function shell(R) {
  const { P, inn, out, H, navy, kind, open, solid: S } = R;
  const n = P.length, zb = Math.min(...P.map((p) => p[1]));
  R.items = [];
  R.doors = [];
  R.edges = [];
  // --- the deck, darker round its edge where the walls stand on it
  const deck = kind === 'sub' ? [0x4b4f50, PATTERN.grating] : kind === 'cockpit' ? [0x77603f, PATTERN.grating] : R.modern ? [0x3f5a4d, PATTERN.lino] : open ? [navy.deck[0], navy.deck[1] === PATTERN.lino ? PATTERN.tread : navy.deck[1]] : navy.deck;
  const dk = open && deck[1] === PATTERN.tread ? 0x5d666c : deck[0];
  floorOf(R, inn, 0, [dk, 0.5, 0], deck[1], 1);
  // --- the walls
  for (let i = 0; i < n; i++) {
    const a = inn[i], b = inn[(i + 1) % n], L = len(a, b);
    if (L < 0.02) continue;
    const t = [(b[0] - a[0]) / L, (b[1] - a[1]) / L], nn = [t[1], -t[0]];
    const e = { i, a, b, A: out[i], B: out[(i + 1) % n], L, t, n: nn, used: [], wins: false };
    e.aft = nn[1] < -0.8 && Math.max(a[1], b[1]) < zb + 1.2;
    const d = (R.b.d || []).find((q) => q[0] === i);
    if (d && L > 0.86) {
      const u = Math.max(0.42, Math.min(L - 0.42, d[1] * L / len(P[i], P[(i + 1) % n])));
      e.door = [u - 0.37, u + 0.37];
      const mid = [a[0] + t[0] * u, a[1] + t[1] * u];
      R.doors.push({ mid, n: nn, t, e });
      e.used.push([u - 0.48, u + 0.48]);
    }
    R.edges.push(e);
  }
  const top = open ? (kind === 'cockpit' ? 0.95 : 1.14) : H;
  for (const e of R.edges) {
    const spans = e.door ? [[0, e.door[0]], [e.door[1], e.L]] : [[0, e.L]];
    if (e.door) doorway(R, e, top);
    for (const [u0, u1] of spans) {
      if (open) { bulwark(R, e, u0, u1, top); continue; }
      if (kind === 'sub' || e.aft || u1 - u0 < 0.34) { panel(R, e, u0, u1, 0, H); continue; }
      glaze(R, e, u0, u1);
    }
  }
  if (open) return;
  // --- the deckhead, its beams and what runs along it
  floorOf(R, inn, H, [navy.lead, 0.6, 0], 0, -1);
  if (kind === 'sub') return;
  const Lb = 1.25, k = Math.max(1, Math.floor((R.D - 0.6) / Lb));
  for (let i = 1; i <= k; i++) {
    const z = -0.25 - (i - 0.35) * (R.D - 0.4) / (k + 0.4), s = across(inn, z);
    if (!s) continue;
    const deep = H > 2.2 ? 0.11 : 0.06;
    S.box(s[0], H - deep, z - 0.012, s[1], H, z + 0.012, 'cream', { ao: 215 });
    S.box(s[0], H - deep - 0.012, z - 0.045, s[1], H - deep, z + 0.045, 'cream', { ao: 225 });
  }
  const fz = across(inn, -0.6);
  if (fz && H > 2.1) {
    for (const [off, r, slot] of [[0.35, 0.035, 'trim'], [0.45, 0.022, 'paint'], [0.51, 0.022, 'paint']]) {
      const x = fz[1] - off, q = [];
      for (let i = 0; i <= 8; i++) q.push([x + Math.cos(i / 4 * Math.PI) * r, H - 0.15 - r + Math.sin(i / 4 * Math.PI) * r]);
      let z0 = -0.6;
      while (z0 < -0.12) { const s = across(inn, z0 + 0.05); if (!s || s[1] < x + r + 0.02) break; z0 += 0.05; }
      const z1 = Math.max(zb + 0.14, (() => { let z = z0; while (z > zb + 0.14) { const s = across(inn, z - 0.1); if (!s || s[1] < x + 0.05) break; z -= 0.1; } return z; })());
      for (let i = 0; i < 8; i++) S.quad([q[i][0], q[i][1], z0], [q[i][0], q[i][1], z1], [q[i + 1][0], q[i + 1][1], z1], [q[i + 1][0], q[i + 1][1], z0], slot, { ao: 210 });
    }
  }
  const rows = Math.max(1, Math.round(R.D / 2.4)), cols = Math.max(1, Math.round(R.W / 3.4));
  for (let r = 0; r < rows; r++) {
    const z = -R.D * (r + 0.55) / rows, s = across(inn, z);
    if (!s) continue;
    for (let c = 0; c < cols; c++) {
      const x = s[0] + (s[1] - s[0]) * (c + 0.5) / cols;
      put(R, 'lamp', x, z, 0, { y: H - (H > 2.2 ? 0.0 : 0), free: true });
    }
  }
}

/** The deck (facing up) or the deckhead (down), with a soft dark border. */
function floorOf(R, poly, y, slot, pattern, up) {
  const S = R.solid, rim = offset(poly, -0.28), n = poly.length;
  const c = [poly.reduce((s, p) => s + p[0], 0) / n, poly.reduce((s, p) => s + p[1], 0) / n];
  const ok = rim.every((p, i) => inPoly(poly, p[0], p[1]) && len(p, poly[i]) < 0.9);
  const at = (p) => [p[0], y, p[1]];
  const q = (a, b, cc, d, ao) => (up > 0 ? S.quad(at(b), at(a), at(d), at(cc), slot, { ao: [ao[1], ao[0], ao[3], ao[2]], pattern }) : S.quad(at(a), at(b), at(cc), at(d), slot, { ao, pattern }));
  if (ok) for (let i = 0; i < n; i++) { const j = (i + 1) % n; q(poly[i], poly[j], rim[j], rim[i], [110, 110, 250, 250]); }
  const core = ok ? rim : poly;
  const v2 = core.map((p) => new THREE.Vector2(p[0], p[1]));
  for (const [i, j, k] of THREE.ShapeUtils.triangulateShape(v2, [])) {
    const a = core[i], b = core[j], d = core[k];
    const cr = (b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0]);
    const [p1, p2] = (cr > 0) === (up > 0) ? [d, b] : [b, d];
    S.quad(at(a), at(p1), at(p2), at(p2), slot, { ao: 250, pattern });
  }
  void c;
}

/** Windows along a stretch of wall, of her navy's size and spacing. */
function glaze(R, e, u0, u1) {
  const { navy, sill, head, H, solid: S } = R, w = u1 - u0;
  e.wins = true;
  const n = Math.max(1, Math.round((w - navy.bar) / (navy.win + navy.bar)));
  const gap = Math.min(navy.bar, w * 0.2), pane = (w - gap * (n + 1)) / n;
  if (pane < 0.2) { panel(R, e, u0, u1, 0, H); e.wins = false; return; }
  panel(R, e, u0, u1, 0, sill);
  panel(R, e, u0, u1, head, H);
  for (let i = 0; i <= n; i++) panel(R, e, u0 + i * (pane + gap), u0 + i * (pane + gap) + gap, sill, head);
  const f = navy.frame;
  for (let i = 0; i < n; i++) {
    const a = u0 + gap + i * (pane + gap), b = a + pane;
    // The glass in its frame, and the frame's screws' width of metal round it.
    for (const [p, q, y0, y1] of [[a, b, sill, sill + 0.035], [a, b, head - 0.035, head], [a, a + 0.035, sill + 0.035, head - 0.035], [b - 0.035, b, sill + 0.035, head - 0.035]]) bar(R, e, p, q, y0, y1, -0.05, 0.018, f, { ao: 235 });
    const g = (u) => [e.a[0] + e.t[0] * u + e.n[0] * 0.03, e.a[1] + e.t[1] * u + e.n[1] * 0.03];
    R.glass.push([g(a), g(b), sill, head]);
  }
  // A shelf under them, and the rail a man holds on to in a sea.
  if (e.n[1] > -0.3 && w > 0.5) {
    bar(R, e, u0 + 0.02, u1 - 0.02, sill - 0.075, sill - 0.045, 0, 0.16, R.modern ? 'trim' : 'wood', { ao: 235 });
    if (e.n[1] > 0.5) for (const y of [0.92]) bar(R, e, u0 + 0.05, u1 - 0.05, y - 0.016, y + 0.016, 0.21, 0.242, 'brass');
  }
  void S;
}

/** Waist-high round an open bridge, with a glass wind screen where she drives into it. */
function bulwark(R, e, u0, u1, top) {
  if (u1 - u0 < 0.05) return;
  panel(R, e, u0, u1, 0, top);
  bar(R, e, u0, u1, top, top + 0.035, -0.13, 0.04, R.kind === 'cockpit' ? 'trim' : 'wood');
  if (e.n[1] > 0.15 && R.kind !== 'sub') {
    const h = top + (R.kind === 'cockpit' ? 0.3 : 0.42), n = Math.max(1, Math.round((u1 - u0) / 0.9));
    for (let i = 0; i <= n; i++) { const u = u0 + (u1 - u0) * i / n; bar(R, e, Math.max(u0, u - 0.014), Math.min(u1, u + 0.014), top + 0.035, h, -0.075, -0.045, 'brass'); }
    bar(R, e, u0, u1, h, h + 0.02, -0.075, -0.045, 'brass');
    const g = (u) => [e.a[0] + e.t[0] * u + e.n[0] * 0.06, e.a[1] + e.t[1] * u + e.n[1] * 0.06];
    R.glass.push([g(u0), g(u1), top + 0.035, h]);
  }
  // The frames that hold it up.
  for (let u = u0 + 0.25; u < u1 - 0.1; u += 0.75) bar(R, e, u - 0.006, u + 0.006, 0.02, top - 0.02, 0, 0.09, 'paint', { ao: 225 });
}

/** The way out: its sill, its frame, the wall over it, and the door hooked back outside. */
function doorway(R, e, top) {
  const [u0, u1] = e.door, h = Math.min(2.0, R.H - 0.08);
  if (R.open) { for (const u of [u0, u1]) bar(R, e, u - 0.025, u + 0.025, 0, top + 0.035, -0.1, 0.02, 'paint'); return; }
  panel(R, e, u0, u1, h, R.H);
  panel(R, e, u0, u1, 0, 0.1);
  for (const [a, b, y0, y1] of [[u0 - 0.05, u0, 0.05, h + 0.05], [u1, u1 + 0.05, 0.05, h + 0.05], [u0, u1, h, h + 0.05], [u0, u1, 0.05, 0.12]]) { bar(R, e, a, b, y0, y1, -0.002, 0.03, 'trim'); bar(R, e, a, b, y0, y1, -0.16, -0.118, 'trim', { inside: false }); }
  // Stood straight out from her side, hinged at its after edge.
  const after = e.t[1] < 0 ? u1 : u0, x = e.a[0] + e.t[0] * after + e.n[0] * 0.17, z = e.a[1] + e.t[1] * after + e.n[1] * 0.17;
  const s = (h - 0.02) / 1.97;
  const m = new THREE.Matrix4().makeBasis(new THREE.Vector3(-e.n[0], 0, -e.n[1]), new THREE.Vector3(0, s, 0), new THREE.Vector3(e.n[1], 0, -e.n[0])).setPosition(x, 0.0, z);
  R.solid.part('doorleaf', 'body', m, false);
}

// ---------------------------------------------------------- standing things in it --

const E = new THREE.Euler(), M4 = new THREE.Matrix4(), QQ = new THREE.Quaternion(), S1 = new THREE.Vector3(1, 1, 1), P3 = new THREE.Vector3();

/** A piece where it stands: its still parts welded in, its dials laid on, its moving parts kept. */
function put(R, name, x, z, ry, { y = 0, sy = 1, free = false, keep = null } = {}) {
  const k = piece(name);
  if (!k) return false;
  const m = new THREE.Matrix4().compose(P3.set(x, y, z), QQ.setFromEuler(E.set(0, ry, 0)), S1.set(1, sy, 1));
  R.items.push({ name, x, z, y, ry });
  for (const part in k.parts) {
    const moving = part === 'wheel' || part.startsWith('lever') || part === 'scope';
    if (!moving) { const p = partOf(name, part); R.solid.part(name, part, M4.copy(m).multiply(new THREE.Matrix4().makeTranslation(...p.at))); continue; }
    const mesh = partMesh(name, part, R.pal, !R.open);
    // A holder where the piece stands, the part turning about its own middle in it.
    const hold = new THREE.Group();
    hold.position.set(x, y, z);
    hold.rotation.y = ry;
    hold.add(mesh);
    if (part.startsWith('lever')) R.levers.push(mesh);
    const id = keep || `${name}:${part}:${R.items.length}`;
    R.moves[id] = hold;
    if (part === 'wheel') { R.moves[id] = undefined; delete R.moves[id]; R.moves[`hold:${id}`] = hold; Object.defineProperty(R.moves, 'wheel', { value: mesh, enumerable: false, configurable: true }); R.pointer = name === 'helm_button' || name === 'helm_uboat'; }
    if (part === 'scope') {
      delete R.moves[id];
      R.moves[`hold:${id}`] = hold;
      Object.defineProperty(R.moves, id, { value: mesh, enumerable: false, configurable: true });
      const fs = new Faces();
      for (const f of k.faces) if (f.p === 'scope') fs.add(f, faceFrame(f));
      mesh.add(new THREE.Mesh(fs.geometry(), faceMaterial(R.nation, true)));
    }
  }
  for (const f of k.faces) {
    if (f.p === 'scope') continue;
    const at = M4.copy(m).multiply(faceFrame(f)).clone();
    if (f.k === 'compass') { R.cards.push({ at, r: f.r }); continue; }
    R.faces.add(f, at);
    const over = (dz) => at.clone().multiply(new THREE.Matrix4().makeTranslation(0, 0, dz));
    if (['rudder', 'rpm', 'knots', 'depth', 'baro'].includes(f.k)) R.needles.push({ k: f.k, at: over(0.004), r: f.r * 0.82 });
    if (f.k === 'clock') { R.needles.push({ k: 'hour', at: over(0.004), r: f.r * 0.55 }); R.needles.push({ k: 'minute', at: over(0.006), r: f.r * 0.85 }); }
  }
  if (!free && y < 0.05) {
    const f = footprint(name);
    R.shade.push([x, z, ry, f]);
  }
  return true;
}

/** The four corners of a piece's foot, laid down at (x, z). */
function corners(f, x, z, ry, grow = 0) {
  const c = Math.cos(ry), s = Math.sin(ry);
  return [[f[0] - grow, f[1] - grow], [f[2] + grow, f[1] - grow], [f[2] + grow, f[3] + grow], [f[0] - grow, f[3] + grow]].map(([a, b]) => [x + a * c + b * s, z - a * s + b * c]);
}
function overlap(A, B) {
  for (const Q of [A, B]) for (let i = 0; i < 4; i++) {
    const a = Q[i], b = Q[(i + 1) % 4], n = [b[1] - a[1], a[0] - b[0]];
    const pr = (T) => { let lo = Infinity, hi = -Infinity; for (const p of T) { const d = p[0] * n[0] + p[1] * n[1]; lo = Math.min(lo, d); hi = Math.max(hi, d); } return [lo, hi]; };
    const [l1, h1] = pr(A), [l2, h2] = pr(B);
    if (h1 <= l2 + 1e-6 || h2 <= l1 + 1e-6) return false;
  }
  return true;
}
/** Room kept clear just inside every door. */
function doorClear(R) {
  return R.doors.map((d) => { const c = [d.mid[0] - d.n[0] * 0.5, d.mid[1] - d.n[1] * 0.5]; const ry = Math.atan2(d.n[0], d.n[1]); return corners([-0.45, -0.55, 0.45, 0.55], c[0], c[1], ry); });
}
function fits(R, C, margin = 0.015) {
  for (const [x, z] of C) if (depthIn(R.inn, x, z) < margin) return false;
  for (const Q of R.rects) if (overlap(C, Q)) return false;
  for (const Q of (R.keepOff ||= doorClear(R))) if (overlap(C, Q)) return false;
  return true;
}
/** Stand a piece on the deck at the first of these places it fits. */
function stand(R, name, spots, opts = {}) {
  const f = footprint(name);
  if (!R.open && f[4] > R.H - 0.02 && !opts.sy) opts = { ...opts, sy: (R.H - 0.04) / f[4] };
  for (const [x, z, ry = 0] of spots) {
    const C = corners(f, x, z, ry, opts.grow || 0);
    if (!fits(R, C)) continue;
    put(R, name, x, z, ry, opts);
    R.rects.push(C);
    return { x, z, ry };
  }
  return null;
}
/** Ground a man needs kept for him. */
function keep(R, x0, z0, x1, z1) { (R.keepOff ||= doorClear(R)).push([[x0, z0], [x1, z0], [x1, z1], [x0, z1]]); }

/**
 * Hang a piece on a wall: the after bulkhead first, or whichever edges `pick`
 * takes. `under` lets it go below the windows of a glazed one.
 */
function hang(R, name, y, { pick = (e) => e.aft, from = 'mid', foot = false, sy = 1, side = 0, under = false } = {}) {
  const f = footprint(name), w = f[2] - f[0] + 0.05;
  const list = R.edges.filter((e) => pick(e) && e.L >= w && (!e.wins || under));
  for (const e of list) {
    const tries = [];
    for (let u = w / 2 + 0.02; u <= e.L - w / 2 - 0.01; u += 0.05) tries.push(u);
    const X = (u) => e.a[0] + e.t[0] * u;
    const mid = e.L / 2;
    tries.sort((p, q) => (side ? (X(q) - X(p)) * side : from === 'mid' ? Math.abs(p - mid) - Math.abs(q - mid) : p - q));
    for (const u of tries) {
      const round = name === 'clock' || name === 'baro', lo = y - (round ? 0.16 : 0), hi = y + Math.max(round ? 0.16 : 0, f[4] * sy);
      if (e.used.some(([a, b, c = -1, d = 9]) => u - w / 2 < b && u + w / 2 > a && lo < d && hi > c)) continue;
      const x = e.a[0] + e.t[0] * u, z = e.a[1] + e.t[1] * u, ry = Math.atan2(e.n[0], e.n[1]);
      if (foot) {
        const C = corners(f, x - e.n[0] * 0.012, z - e.n[1] * 0.012, ry).map(([p, q]) => [p - e.n[0] * 0.03, q - e.n[1] * 0.03]);
        if (!fits(R, C, -0.02)) continue;
        R.rects.push(C);
      } else if (lo < 1.4 && f[1] < -0.2) {
        const C = corners(f, x, z, ry);
        if (R.rects.some((Q) => overlap(C, Q))) continue;
        R.rects.push(C);
      }
      put(R, name, x - e.n[0] * 0.004, z - e.n[1] * 0.004, ry, { y, sy, free: !foot });
      e.used.push([u - w / 2, u + w / 2, lo, hi]);
      return { x, z, u, e };
    }
  }
  return null;
}
const fwdEdge = (e) => e.n[1] > 0.8;
const sideEdge = (e) => Math.abs(e.n[0]) > 0.75 && !e.aft;

/** Over the forward windows, and what a navigator has on every wall aft. */
function dress(R, { quick = false } = {}) {
  const { H, head } = R;
  const wide = R.edges.filter(fwdEdge).sort((a, b) => b.L - a.L)[0];
  if (!R.open && wide) {
    const y = (head + H) / 2 + 0.02;
    if (R.modern && wide.L > 1.9) put(R, 'screens', (wide.a[0] + wide.b[0]) / 2, wide.a[1] - 0.004, 0, { y: Math.min(H - 0.17, head + 0.12), free: true });
    else if (wide.L > 1.45 && H > 2.16) put(R, 'gauges', (wide.a[0] + wide.b[0]) / 2, wide.a[1] - 0.004, 0, { y: Math.min(H - 0.15, head + 0.16), free: true });
    if (!R.modern && ['gbr', 'ger', 'fra', 'ned', 'ita'].includes(R.nation) && wide.wins) {
      put(R, 'clearview', (wide.a[0] + wide.b[0]) / 2 + (wide.L > 1.6 ? -R.navy.win / 2 - R.navy.bar / 2 : 0), wide.a[1] + 0.02, 0, { y: (R.sill + head) / 2, free: true });
    }
    for (const k of [0.3, -0.34]) if (wide.L > 1) put(R, 'binos', k * wide.L, wide.a[1] - 0.08, 0.4 * Math.sign(k), { y: R.sill - 0.044, free: true });
  }
  if (R.open) return;
  const tall = Math.min(1, (H - 0.05) / 2.02);
  if (!R.doors.length) hang(R, 'door', 0, { sy: tall, side: 1 });
  hang(R, 'ladder', 0, { foot: true, sy: (H - 0.01) / 2.3, side: -1 });
  hang(R, 'clock', Math.min(1.95, H - 0.18));
  hang(R, 'phones', 1.18);
  if (quick) return;
  hang(R, 'squawk', 1.16, { side: 1 });
  hang(R, 'baro', 1.6);
  hang(R, 'fusebox', 0.95, { side: -1 });
  hang(R, 'extinguisher', 0.35);
  hang(R, 'locker', 0.9);
  if (R.W > 8.5) { hang(R, 'fusebox', 0.95); hang(R, 'locker', 0.5, { side: 1 }); hang(R, 'phones', 1.18, { side: -1 }); }
  hang(R, 'phones', 0.55, { pick: sideEdge, under: true });
  hang(R, 'squawk', 0.62, { pick: fwdEdge, under: true });
}

/** Everything along the after end that wants its back to a bulkhead. */
function chartCorner(R, name = R.open ? 'chart_open' : 'chart') {
  const f = footprint(name), zb = -R.D + 0.1 + f[3], s = across(R.inn, -R.D + 0.5) || [-1, 1], hw = (s[1] - s[0]) / 2, cx = (s[0] + s[1]) / 2;
  const spots = [];
  for (const side of [1, -1]) for (let k = 0; k < 6; k++) spots.push([cx + side * Math.max(0, hw - 0.75 - k * 0.25), -R.D + 0.115 + f[3], Math.PI]);
  for (const side of [1, -1]) for (let k = 0; k < 4; k++) spots.push([cx + side * (hw - 0.13 - f[3]), -R.D + 1.1 + k * 0.3, side * Math.PI / 2]);
  void zb;
  return stand(R, name, spots);
}
/** Beside the windows, both sides, the same thing. */
function pair(R, name, x, z, ry = 0) {
  for (const s of [1, -1]) {
    const spots = [];
    for (let k = 0; k < 8; k++) spots.push([s * (x - k * 0.16), z - (k % 3) * 0.12, ry * s]);
    stand(R, name, spots);
  }
}
const line = (x, z, ry = 0) => { const out = []; for (let k = 0; k < 9; k++) out.push([x, z - k * 0.12, ry]); return out; };

function fitHouse(R) {
  const { D, hw, nation, cls, kind, open } = R;
  const big = R.W > 6, deep = D > 3.4;
  const fw = (across(R.inn, -0.75) || [-hw, hw])[1];
  let helm = null;
  const steer = (name, z) => { helm = stand(R, name, line(0, z)); if (helm) keep(R, -0.32, helm.z - 1.15, 0.32, helm.z - 0.3); return helm; };
  // Clear to walk along under the forward windows.
  const hz = -Math.max(1.15, Math.min(2.1, D * 0.42));
  if (nation === 'usa') {
    if (ARMOURED.has(cls.id) && D > 4.4) armouredTower(R);
    else { steer('helm_us', hz); stand(R, 'telegraph_twin', [[0.85, hz], [-0.85, hz], [0.85, hz - 0.3], [-0.8, hz - 0.4]]); }
    stand(R, 'chair', [[-fw + 0.42, -0.62], [-fw + 0.6, -0.8], [-hw + 0.5, -1.2], [-hw + 0.7, -1.5]]);
    if (big) stand(R, 'chair', [[fw - 0.42, -0.62], [fw - 0.6, -0.8], [hw - 0.5, -1.3]]);
    stand(R, 'radar', [[fw - 1.15, -0.72], [fw - 0.6, -0.8], [hw - 0.45, -1.7], [-hw + 0.5, -2.0], [hw - 0.5, -D + 1.6]]);
    if (big && deep) stand(R, 'pelorus', [[0, -0.5], [0.5, -0.5]]);
    chartCorner(R);
    if (R.W > 7.5 && deep) stand(R, 'plot', [[-hw + 1.2, -D + 0.75, Math.PI], [-hw + 1.4, -D + 1.0, Math.PI], [-hw + 1.0, -D + 1.5]]);
  } else if (nation === 'gbr') {
    // Conned from here and steered from below: a compass and voice pipes, and no wheel.
    const c = stand(R, 'binnacle', line(0, -Math.min(1.25, D * 0.4)));
    if (c) keep(R, -0.35, c.z - 1.1, 0.35, c.z - 0.3);
    helm = c;
    hang(R, 'voices', 0, { pick: fwdEdge, foot: true, under: true });
    if (!hangSide(R, 'voices')) void 0;
    pair(R, 'pelorus', Math.min(fw - 0.35, 1.7), -0.55);
    stand(R, 'chair', [[-Math.min(fw - 0.35, 0.95), -0.95], [-fw + 0.45, -1.3], [-hw + 0.6, -1.7], [-0.8, -1.6]]);
    pair(R, 'director_sight', hw - 0.42, -Math.min(D - 0.6, D * 0.55), 0);
    chartCorner(R);
    if (!open && cls.id !== 'renown') stand(R, 'radar', [[hw - 0.5, -1.4], [-hw + 0.5, -D + 1.3], [hw - 0.5, -D + 1.3]]);
    if (open) { pair(R, 'lookout', hw - 0.45, -D + 0.75, 0.6); if (big) pair(R, 'signal_lamp', hw - 0.35, -D + 0.4); }
  } else if (nation === 'ger') {
    steer('helm_button', hz);
    stand(R, 'telegraph', [[0.75, hz], [0.75, hz - 0.3]]); stand(R, 'telegraph', [[-0.75, hz], [-0.75, hz - 0.3]]);
    pair(R, 'director_sight', fw - 0.4, -0.6);
    if (big) stand(R, 'pelorus', [[0, -0.5]]);
    chartCorner(R);
    stand(R, 'stool', [[-1.5, -1.0], [-hw + 0.5, -1.7], [-hw + 0.6, -2.2]]);
    hangSide(R, 'voices');
    if (R.W > 9) pair(R, 'bigbino', hw - 0.9, -1.7);
  } else if (nation === 'jpn') {
    // Great binoculars all along the front, the compass in the middle. She is steered
    // from here only on the smaller ships.
    const small = ['DD', 'CL'].includes(cls.type) && !['suzuya', 'mogami'].includes(cls.id);
    if (small && D > 3) { steer('helm_wood', hz - 0.15); stand(R, 'telegraph', [[0.95, hz], [0.9, hz - 0.3]]); stand(R, 'telegraph', [[-0.95, hz], [-0.9, hz - 0.3]]); stand(R, 'binnacle_wood', [[0, -0.5], [0.55, -0.5]]); } else {
      const c = stand(R, 'binnacle_wood', line(0, -Math.min(1.35, D * 0.42)));
      if (c) keep(R, -0.35, c.z - 1.0, 0.35, c.z - 0.3);
      helm = c;
    }
    const n = Math.max(1, Math.min(3, Math.floor((fw - 0.4) / 0.85)));
    for (let k = 0; k < n; k++) pair(R, 'bigbino', Math.min(fw - 0.42, 0.85 + k * 0.85), -0.62, 0.16 * (k + 1));
    pair(R, 'director_sight', hw - 0.42, -Math.min(D - 0.5, 1.75));
    stand(R, 'stool', [[-0.85, -1.5], [-1.1, -1.8], [-hw + 0.5, -D + 1.0]]);
    chartCorner(R);
    hangSide(R, 'voices'); hangSide(R, 'voices');
  } else {
    // Italian, French, Russian, Dutch, Argentine: a brass wheel, a telegraph a shaft, a compass before it.
    steer('helm_brass', hz - 0.2);
    stand(R, 'telegraph', [[0.85, hz - 0.1], [0.85, hz - 0.4]]); stand(R, 'telegraph', [[-0.85, hz - 0.1], [-0.85, hz - 0.4]]);
    stand(R, 'binnacle', [[0, -0.55], [0, -0.5]]);
    pair(R, 'pelorus', fw - 0.4, -0.5);
    pair(R, 'director_sight', hw - 0.42, -Math.min(D - 0.5, D * 0.5));
    if (nation === 'sov') stand(R, 'chair', [[-1.5, -1.0], [-hw + 0.5, -1.6]]);
    if (nation === 'sov' && MODERN_SHIPS.has(cls.id)) stand(R, 'radar', [[hw - 0.5, -1.5], [hw - 0.5, -2.0]]);
    chartCorner(R);
    hangSide(R, 'voices');
    if (nation === 'fra' || nation === 'ita') stand(R, 'stool', [[-1.5, -1.0], [1.5, -1.0], [-hw + 0.5, -1.8]]);
  }
  if (kind !== 'compass' && ['liberty', 'victory', 'lexington', 'texas'].includes(cls.id)) hang(R, 'flags', 1.0);
  R.helm = helm;
  dress(R);
}
function hangSide(R, name) { return hang(R, name, 0, { pick: sideEdge, foot: true, under: true }); }

/** The armoured tower in the middle of an American fast battleship's pilot house, the wheel inside it. */
function armouredTower(R) {
  const S = R.solid, { H, D } = R, rx = 1.42, rz = Math.min(1.35, D * 0.27), T = 0.3, cz = -Math.min(2.55, D * 0.52), N = 40;
  const at = (a, k, y) => [Math.sin(a) * (rx + k), y, cz + Math.cos(a) * (rz + k)];
  // Slits at a man's eye forward and to the sides; the way in is aft.
  const door = 0.36, inDoor = (a) => Math.abs(Math.atan2(Math.sin(a - Math.PI), Math.cos(a - Math.PI))) < door;
  const y0 = 1.5, y1 = 1.68;
  for (let i = 0; i < N; i++) {
    const a = i / N * 2 * Math.PI, b = (i + 1) / N * 2 * Math.PI, m = (a + b) / 2;
    if (inDoor(m)) {
      if (H > 2.02) { S.quad(at(a, 0, 1.95), at(b, 0, 1.95), at(b, 0, H), at(a, 0, H), 'paint'); S.quad(at(b, -T, 1.95), at(a, -T, 1.95), at(a, -T, H), at(b, -T, H), 'paint'); S.quad(at(b, 0, 1.95), at(a, 0, 1.95), at(a, -T, 1.95), at(b, -T, 1.95), 'paint'); }
      continue;
    }
    const slit = Math.cos(m) > -0.25 && i % 5 !== 0;
    for (const [p, q] of slit ? [[0, y0], [y1, H]] : [[0, H]]) {
      const ao = [p < 0.1 ? 140 : 240, p < 0.1 ? 140 : 240, q > H - 0.1 ? 150 : 240, q > H - 0.1 ? 150 : 240];
      S.quad(at(a, 0, p), at(b, 0, p), at(b, 0, q), at(a, 0, q), 'paint', { ao });
      S.quad(at(b, -T, p), at(a, -T, p), at(a, -T, q), at(b, -T, q), 'paint', { ao: ao.map((v) => v * 0.85) });
    }
    if (slit) {
      S.quad(at(a, 0, y0), at(b, 0, y0), at(b, -T, y0), at(a, -T, y0), 'trim', { ao: 170 });
      S.quad(at(a, -T, y1), at(b, -T, y1), at(b, 0, y1), at(a, 0, y1), 'trim', { ao: 170 });
      const pr = i % 5 === 1, nx = i % 5 === 4;
      if (pr) S.quad(at(a, 0, y0), at(a, -T, y0), at(a, -T, y1), at(a, 0, y1), 'trim', { ao: 170 });
      if (nx) S.quad(at(b, -T, y0), at(b, 0, y0), at(b, 0, y1), at(b, -T, y1), 'trim', { ao: 170 });
    } else { S.quad(at(a, 0, y0), at(a, -T, y0), at(a, -T, y1), at(a, 0, y1), 'trim', { ao: 170 }); }
  }
  // Its door's edges: you see how thick it is as you go in.
  const e0 = Math.ceil((Math.PI - door) / (2 * Math.PI) * N - 0.5) / N * 2 * Math.PI, e1 = 2 * Math.PI - e0;
  S.quad(at(e0, -T, 0), at(e0, 0, 0), at(e0, 0, Math.min(H, 1.95)), at(e0, -T, Math.min(H, 1.95)), 'steel');
  S.quad(at(e1, 0, 0), at(e1, -T, 0), at(e1, -T, Math.min(H, 1.95)), at(e1, 0, Math.min(H, 1.95)), 'steel');
  R.ring = { cz, rx, rz, T, door };
  const z = cz + 0.32;
  put(R, 'helm_us', 0.32, z, 0); R.rects.push(corners(footprint('helm_us'), 0.32, z, 0));
  put(R, 'telegraph_twin', -0.42, z + 0.05, 0, {}); R.rects.push(corners(footprint('telegraph_twin'), -0.42, z + 0.05, 0));
  keep(R, -rx - 0.5, cz - rz - 0.55, rx + 0.5, cz + rz + 0.55);
  put(R, 'pelorus', 0, -0.48, 0); R.rects.push(corners(footprint('pelorus'), 0, -0.48, 0));
}

function fitModern(R) {
  const { D, hw } = R, fw = (across(R.inn, -0.75) || [-hw, hw])[1];
  const hz = -Math.max(1.35, Math.min(2.4, D * 0.45));
  R.helm = stand(R, 'helm_modern', line(0, hz));
  if (R.helm) keep(R, -0.35, R.helm.z - 1.2, 0.35, R.helm.z - 0.3);
  stand(R, 'telegraph_modern', [[-0.95, hz], [-0.9, hz - 0.2], [0.95, hz]]);
  stand(R, 'chair_modern', [[-fw + 0.55, -0.75], [-fw + 0.8, -0.95], [-hw + 0.6, -1.4]]);
  stand(R, 'chair_modern', [[fw - 0.55, -0.75], [fw - 0.8, -0.95], [hw - 0.6, -1.4]]);
  stand(R, 'console', [[Math.min(2.0, fw - 1.7), -0.55], [1.5, -0.62], [1.35, -0.7]]);
  if (R.W > 7) stand(R, 'console', [[-Math.min(2.0, fw - 1.7), -0.55], [-1.5, -0.62], [-1.35, -0.7]]);
  if (R.W > 8) stand(R, 'console', [[hw - 0.75, -D * 0.55, Math.PI / 2], [hw - 1.2, -D * 0.6]]);
  stand(R, 'pelorus', [[0, -0.45]]);
  chartCorner(R);
  stand(R, 'plot', [[-hw + 1.0, -D + 0.8, Math.PI], [-hw + 1.4, -D + 0.9, Math.PI], [-1.6, -D + 0.9, Math.PI]]);
  stand(R, 'radar', [[hw - 1.6, -D * 0.6], [-hw + 1.0, -D * 0.5], [1.7, -D * 0.55]]);
  dress(R);
}

function fitCockpit(R) {
  const { cls, D } = R;
  if (cls.id === 'sboat') {
    R.helm = stand(R, 'helm_button', [[0, -0.42], [0, -0.5], [0, -0.6], [0, -0.7]]);
    stand(R, 'telegraph', [[0.62, -0.75], [0.66, -0.95], [0.62, -1.1]]);
    stand(R, 'telegraph', [[-0.62, -0.75], [-0.66, -0.95], [-0.62, -1.1]]);
    hang(R, 'voices', 0, { pick: (e) => e.aft, foot: true });
  } else R.helm = stand(R, 'helm_boat', [[0, -0.28], [0, -0.32], [0, -0.4], [0, -0.5]], { grow: -0.06 });
  if (D > 1.8) stand(R, 'stool', [[-R.hw + 0.35, -D + 0.42], [0.3, -D + 0.42]]);
}

function fitSub(R) {
  const { H, D, hw, cls, nation, solid: S, inn } = R;
  // Frames round her every half metre, standing in from her plating.
  for (const e of R.edges) {
    if (e.L < 0.5) { bar(R, e, 0.02, 0.05, 0, H, 0, 0.05, 'paint', { ao: 210 }); continue; }
    if (e.aft || fwdEdge(e)) continue;
    const n = Math.round(e.L / 0.55);
    for (let i = 0; i <= n; i++) { const u = Math.min(e.L - 0.02, Math.max(0.02, e.L * i / n)); bar(R, e, u - 0.012, u + 0.012, 0, H, 0, 0.055, 'paint', { ao: 205 }); }
  }
  // The deckhead comes down to her sides in a curve, as a pressure hull does.
  for (const e of R.edges) {
    const p = (u, d) => [e.a[0] + e.t[0] * u - e.n[0] * d, e.a[1] + e.t[1] * u - e.n[1] * d], K = 5, r = 0.3;
    if (e.L < 0.2) continue;
    for (let k = 0; k < K; k++) {
      const a = k / K * Math.PI / 2, b = (k + 1) / K * Math.PI / 2;
      const q = (u, t) => { const [x, z] = p(u, r * (1 - Math.cos(t))); return [x, H - r + r * Math.sin(t), z]; };
      S.quad(q(0, a), q(e.L, a), q(e.L, b), q(0, b), 'paint', { ao: 215 - k * 12 });
    }
  }
  const front = R.b.p.reduce((m, v, i) => (i & 1 ? Math.max(m, v) : m), -Infinity);
  for (const s of SCOPES[cls.id] || []) {
    const z = s.z - front, name = `scope_${s.kind}`;
    put(R, name, s.x, z, 0, { keep: `scope:${s.kind}`, free: true });
    R.rects.push(corners([-0.17, -0.2, 0.17, 0.17], s.x, z, 0));
    put(R, 'gland', s.x, z, 0, { y: H, free: true });
  }
  const fe = R.edges.filter(fwdEdge).sort((a, b) => b.L - a.L)[0];
  if (fe) put(R, nation === 'ger' ? 'helm_uboat' : 'helm_sub', (fe.a[0] + fe.b[0]) / 2, fe.a[1] - 0.005, 0, { free: true });
  R.helm = { x: 0, z: -0.3 };
  R.rects.push([[-0.3, -0.45], [0.3, -0.45], [0.3, 0], [-0.3, 0]]);
  const side = (s) => (e) => Math.abs(e.n[0]) > 0.75 && Math.sign(e.n[0]) === s;
  hang(R, 'depth', 1.62, { pick: side(1), from: 'fore' });
  if (nation === 'usa') hang(R, 'tdc', 0, { pick: side(1), foot: true });
  else hang(R, 'valves', 0.05, { pick: side(1) });
  hang(R, 'valves', 0.05, { pick: side(-1) });
  hang(R, 'phones', 1.2, { pick: side(-1) });
  hang(R, 'squawk', 1.3, { pick: side(1) });
  hang(R, 'fusebox', 0.6, { pick: side(1) });
  hang(R, 'clock', 1.72, { pick: side(-1) });
  hang(R, 'locker', 0.7, { pick: side(1) });
  hang(R, 'ladder', 0, { foot: true, sy: (H - 0.01) / 2.3 });
  hang(R, 'phones', 1.2);
  stand(R, 'stool', [[-hw + 0.4, -D + 0.9], [hw - 0.4, -D + 0.6]]);
  // The hatch over the ladder, up to her open bridge.
  const lad = R.items.find((i) => i.name === 'ladder');
  if (lad) {
    const c = [lad.x, -D + 0.52], r = 0.3, n = 20;
    for (let i = 0; i < n; i++) {
      const a = i / n * 2 * Math.PI, b = (i + 1) / n * 2 * Math.PI, q = (t, k, y) => [c[0] + Math.sin(t) * k, y, c[1] + Math.cos(t) * k];
      S.quad(q(b, r, H - 0.07), q(a, r, H - 0.07), q(a, r, H), q(b, r, H), 'trim');
      S.quad(q(a, r + 0.05, H - 0.07), q(b, r + 0.05, H - 0.07), q(b, r + 0.05, H), q(a, r + 0.05, H), 'trim');
      S.quad(q(b, r, H - 0.07), q(b, r + 0.05, H - 0.07), q(a, r + 0.05, H - 0.07), q(a, r, H - 0.07), 'brass');
      S.quad(q(b, 0, H - 0.012), q(b, r, H - 0.012), q(a, r, H - 0.012), q(a, 0, H - 0.012), 'steel', { ao: 150 });
    }
  }
  for (const z of [-0.75, -D * 0.55, -D + 0.6]) { const s = across(inn, z); if (s) put(R, 'lamp', s[1] - 0.42, z, 0, { y: H - 0.01, free: true }); }
}

// ---------------------------------------------------------- glass, shade and dials --

let GLASS = null;
function glassMesh(list) {
  const pos = [], nrm = [], ix = [];
  for (const [a, b, y0, y1] of list) {
    const k = pos.length / 3, l = len(a, b) || 1, n = [(b[1] - a[1]) / l, 0, -(b[0] - a[0]) / l];
    pos.push(a[0], y0, a[1], b[0], y0, b[1], b[0], y1, b[1], a[0], y1, a[1]);
    for (let i = 0; i < 4; i++) nrm.push(...n);
    ix.push(k, k + 1, k + 2, k, k + 2, k + 3);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(nrm, 3));
  g.setIndex(ix);
  // Clear looked through, and shining only at a slant.
  GLASS ||= Object.assign(new THREE.MeshLambertMaterial({ color: 0xbfd4d8, transparent: true, opacity: 1, depthWrite: false, side: THREE.DoubleSide }), {
    onBeforeCompile(s) {
      s.fragmentShader = s.fragmentShader.replace('#include <dithering_fragment>', `#include <dithering_fragment>
  float gf = pow(1.0 - abs(dot(normalize(vViewPosition), normal)), 4.0);
  gl_FragColor.a = 0.035 + 0.3 * gf;`);
    },
  });
  const m = new THREE.Mesh(g, GLASS);
  m.renderOrder = 7;
  return m;
}

let SHADE = null;
/** Soft dark under what stands on the deck. */
function shadeMesh(list) {
  const pos = [], uv = [], ix = [];
  for (const [x, z, ry, f] of list) {
    const k = pos.length / 3;
    corners(f, x, z, ry, 0.16).forEach(([a, b], i) => { pos.push(a, 0.004, b); uv.push(i === 1 || i === 2 ? 1 : 0, i > 1 ? 1 : 0); });
    ix.push(k, k + 2, k + 1, k, k + 3, k + 2);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(ix);
  SHADE ||= new THREE.ShaderMaterial({
    transparent: true, depthWrite: false,
    vertexShader: 'varying vec2 vU; void main() { vU = uv * 2.0 - 1.0; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: 'varying vec2 vU; void main() { vec2 q = max(vec2(0.0), abs(vU) - 0.45) / 0.55; gl_FragColor = vec4(0.0, 0.0, 0.0, 0.5 * (1.0 - smoothstep(0.0, 1.0, length(q)))); }',
  });
  const m = new THREE.Mesh(g, SHADE);
  m.renderOrder = 1;
  return m;
}

/** Every compass card on the bridge in one draw, each turning about its own middle. */
function cardMesh(list, mat) {
  if (!list.length) return null;
  const f = new Faces();
  f.add({ k: 'compass', r: 1 }, new THREE.Matrix4());
  const m = new THREE.InstancedMesh(f.geometry(), mat, list.length);
  for (const c of list) c.at.scale(new THREE.Vector3(c.r, c.r, 1));
  m.frustumCulled = false;
  return m;
}
let NEEDLE = null;
function needleMesh(list) {
  if (!list.length) return null;
  const g = new THREE.BufferGeometry();
  // A tapered hand with a tail and a boss.
  g.setAttribute('position', new THREE.Float32BufferAttribute([-0.05, -0.22, 0, 0.05, -0.22, 0, 0.028, 1, 0, -0.028, 1, 0, -0.09, 0, 0.002, 0, -0.09, 0.002, 0.09, 0, 0.002, 0, 0.09, 0.002], 3));
  g.setIndex([0, 1, 2, 0, 2, 3, 4, 5, 6, 4, 6, 7]);
  NEEDLE ||= new THREE.MeshBasicMaterial({ color: 0xb5402c });
  const m = new THREE.InstancedMesh(g, NEEDLE, list.length);
  for (const c of list) c.at.scale(new THREE.Vector3(c.r, c.r, 1));
  m.frustumCulled = false;
  return m;
}

// ---------------------------------------------------------- walking in it --

/** The ground outside, out of its runs: height over the deck by cell, NaN where there is none. */
export function wingsOf(b) {
  if (!b.w) return null;
  const [x0, z0, w, h, s, cell = 0.15] = b.w, y = new Float32Array(w * h).fill(NaN);
  let i = 0;
  for (const r of s.split(',')) {
    if (!r) continue;
    const v = r.charCodeAt(0) - 97, n = r.length > 1 ? parseInt(r.slice(1), 36) : 1;
    if (v) y.fill((v - 6) / 10, i, i + n);
    i += n;
  }
  return { x0, z0, w, h, cell, y };
}

/**
 * The map a man walks her bridge on, in her frame, in the same form as her
 * plan (see walker.js) but exact: a wall is a wall however thin it is drawn.
 * Inside, everywhere clear of the walls and of what stands on the deck;
 * outside, whatever of her own wings and decks her doors lead to.
 */
function walkMap(R, xm, front) {
  const { b, inn, W, D } = R, F = b.f, cell = 0.08, wings = R.doors.length ? wingsOf(b) : null;
  let x0 = xm - W / 2 - 0.4, x1 = xm + W / 2 + 0.4, z0 = front - D - 0.4, z1 = front + 0.4;
  if (wings) { x0 = Math.min(x0, wings.x0 - 0.3); x1 = Math.max(x1, wings.x0 + wings.w * wings.cell + 0.3); z0 = Math.min(z0, wings.z0 - 0.3); z1 = Math.max(z1, wings.z0 + wings.h * wings.cell + 0.3); }
  const halfX = (x1 - x0) / 2, halfZ = (z1 - z0) / 2, w = Math.ceil(2 * halfX / cell), h = Math.ceil(2 * halfZ / cell);
  const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
  const heights = new Float32Array(w * h).fill(F + 20);
  const rects = R.rects.map((C) => { const m = [(C[0][0] + C[2][0]) / 2, (C[0][1] + C[2][1]) / 2]; return C.map((p) => { const l = len(m, p) || 1; const k = (l + BODY * 0.8) / l; return [m[0] + (p[0] - m[0]) * k, m[1] + (p[1] - m[1]) * k]; }); });
  const body = Math.min(BODY, W * 0.13);
  const ring = R.ring;
  const free = new Uint8Array(w * h);
  for (let j = 0; j < h; j++) {
    const z = cz + ((j + 0.5) / h * 2 - 1) * halfZ;
    for (let i = 0; i < w; i++) {
      const x = cx - ((i + 0.5) / w * 2 - 1) * halfX, lx = x - xm, lz = z - front, k = j * w + i;
      let y = NaN;
      if (wings && !inPoly(R.out, lx, lz)) {
        const a = Math.floor((x - wings.x0) / wings.cell), c = Math.floor((z - wings.z0) / wings.cell);
        if (a >= 0 && c >= 0 && a < wings.w && c < wings.h) y = wings.y[c * wings.w + a];
      }
      if (depthIn(inn, lx, lz) >= body) y = 0;
      for (const d of R.doors) {
        const u = (lx - d.mid[0]) * d.t[0] + (lz - d.mid[1]) * d.t[1], o = (lx - d.mid[0]) * d.n[0] + (lz - d.mid[1]) * d.n[1];
        if (Math.abs(u) < 0.2 && o > -0.5 && o < 0.62) y = Number.isFinite(y) ? y : 0;
      }
      if (ring && Number.isFinite(y)) {
        const a = Math.atan2(lx / ring.rx, (lz - ring.cz) / ring.rz), r = Math.hypot(lx / ring.rx, (lz - ring.cz) / ring.rz), gap = Math.abs(Math.atan2(Math.sin(a - Math.PI), Math.cos(a - Math.PI))) < ring.door * 0.62;
        if (!gap && r > (ring.rx - ring.T - 0.18) / ring.rx && r < 1 + 0.2 / ring.rz) y = NaN;
      }
      if (Number.isFinite(y)) for (const C of rects) if (inPoly(C, lx, lz)) { y = NaN; break; }
      if (!Number.isFinite(y)) continue;
      heights[k] = F + y;
      free[k] = 1;
    }
  }
  const map = { w, h, halfX, halfZ, heights, cx, cz, exact: true };
  // Behind whoever has the wheel, or as near it as there is clear deck; and only
  // the ground that can be got to from there is ground.
  const hm = R.helm || { x: 0, z: -D * 0.45 };
  const want = [xm + (R.ring ? 1.95 : hm.x), front + (R.ring ? -1.0 : hm.z - (R.kind === 'sub' ? 0.6 : 0.95))];
  // In a boat, abaft her periscopes, where he sees them and all of the tower before him.
  const mast = R.kind === 'sub' ? (SCOPES[R.cls.id] || []).filter((q) => inPoly(R.P, q.x - xm, q.z - front)) : [];
  if (mast.length) want[1] = Math.max(front - D + 0.45, Math.min(...mast.map((q) => q.z)) - 0.95);
  const pick = (from) => {
    let best = -1, bd = Infinity;
    for (let k = 0; k < free.length; k++) {
      if (free[k] !== from) continue;
      const x = cx - (((k % w) + 0.5) / w * 2 - 1) * halfX, z = cz + ((Math.floor(k / w) + 0.5) / h * 2 - 1) * halfZ;
      if (!inPoly(R.P, x - xm, z - front)) continue;
      const d = Math.hypot(x - want[0], z - want[1]) + (z > want[1] + 0.2 ? 0.4 : 0);
      if (d < bd) { bd = d; best = k; }
    }
    return best;
  };
  // The biggest piece of clear deck in the room, not a pocket behind the chart table.
  let id = 1, big = 0, bigId = 0;
  const seen = [];
  for (let k = 0; k < free.length; k++) {
    if (free[k] !== 1) continue;
    id++;
    let n = 0;
    const q = [k];
    const tag = Math.min(255, id);
    free[k] = tag;
    while (q.length) {
      const c = q.pop(), i = c % w;
      n++;
      for (const nb of [i > 0 ? c - 1 : -1, i < w - 1 ? c + 1 : -1, c - w, c + w]) {
        if (nb < 0 || nb >= free.length || free[nb] !== 1 || Math.abs(heights[nb] - heights[c]) > 0.5) continue;
        free[nb] = tag; q.push(nb);
      }
    }
    seen.push([tag, n]);
  }
  for (const [t, n] of seen) { const p = pick(t); if (p >= 0 && n > big) { big = n; bigId = t; } }
  for (let k = 0; k < free.length; k++) if (free[k] !== bigId) heights[k] = F + 20;
  const s = pick(bigId);
  const standAt = s < 0 ? { x: xm, z: front - D / 2 } : { x: cx - (((s % w) + 0.5) / w * 2 - 1) * halfX, z: cz + ((Math.floor(s / w) + 0.5) / h * 2 - 1) * halfZ };
  return { map, stand: standAt, area: big * cell * cell };
}

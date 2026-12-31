// An aircraft carrier off one of the owner's whole-ship models, as
// build/kriss-hull.mjs cuts it with its `carrier` option: her hull, island and
// galleries one painted mesh with her flight deck taken up and its outline
// kept, and her guns in the frame of their own mountings. What the Hornet's
// module (hornet.js) does for her, done here for any of them -- the Essex and
// the Lexington -- off a description of each:
//
//   * her runway laid afresh over the outline of her flight deck, with her
//     lift wells cut through it -- on the centreline, or out at her deck edge,
//     where a lift runs on the outside of her hull (`x` off the centreline);
//   * her lifts, which run: idle each on its own slow round, and at a launch
//     the after one brings the aeroplane up out of her hangar;
//   * her hangar under her flight deck, and her air group struck below in it;
//   * her guns, each the model's own mounting nearest where her datasheet
//     stands one;
//   * her deck evolution: the aeroplane up the after lift, taxied to the spot,
//     run up against the brakes and flown off over the bow, off the integrated
//     launch of her own type (see deckplane.js); and coming home, a wire over
//     her round-down and the after lift taking her below;
//   * her armour and her insides, fitted to her own lines.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as THREE from '../../../vendor/three.module.js';
import { cutCards } from './cards.js';
import { mergeStatic, mergeMoving } from './merge.js';
import { dressShip, steelMap, woodMap, finish } from './textures.js';
import { satsumaMaps } from './satsumaLook.js';
import { buildInterior, bySection } from './interior.js';
import { arm, idleStow } from './mounts.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { DECK_RUN, lightMounts } from '../../../shared/sim.js';
import { box, cyl, strip, sheet } from './shipkit.js';
import { decodeSlices, heldWhileBuilding, decodePiece, surfaceOf } from './sculpt.js';
import { hellcat, sbd, tbd, tbf, wildcat, seafire, firefly, a5m, b4y, zero, b5n, val, suisei, tenzan, corsair, d373, ln401, pl7, re2001, re2001g, bf109, ju87c, ju87d } from './planekit.js';
import { KIT, kitLoadFor } from './kitPlane.js';
import { SUISEI } from './suiseiModel.js';
import { engineStart } from './deckengine.js';
import { propBlur, propRate, recoveryAt } from './deckplane.js';
import { AERO } from './aero.js';
import { flyoffProfile, handling, timetable, rowAt, legsUp, sitsUp } from './flyoff.js';

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const ease = (k) => { const c = clamp(k, 0, 1); return c * c * (3 - 2 * c); };

/** One of the kit's machines for the table below: `loads` what she has a choice of. */
function kit(build, kind, spread, folded, loads = null) {
  return {
    spread, folded, ...(loads ? { loads } : {}), exhaust: () => KIT[kind] && KIT[kind].exhaust,
    build: (g, x, y, z, ry, f, o) => build(g, x, y, z, ry, f, o),
  };
}

/** How long each type is, tail to nose, as [z of her tail, z of her nose] with her wings folded: a test measures them. */
const ENDS = {
  hellcat: [-5.47, 4.31], dauntless: [-5.83, 4.25], devastator: [-5.89, 4.85], corsair: [-5.34, 4.66],
  zero: [-4.65, 4.23], val: [-5.38, 4.66], suisei: [-6.04, 4.02], bf109: [-4.91, 3.81], ju87: [-6.13, 4.99],
  avenger: [-6.10, 6.16], wildcat: [-4.31, 4.57], seafire: [-4.54, 4.54], firefly: [-5.73, 5.73],
  b5n: [-5.11, 5.05], tenzan: [-5.34, 5.34], a5m: [-3.82, 3.82], b4y: [-5.11, 5.09], d373: [-3.68, 3.68],
  ln401: [-4.82, 4.82], pl7: [-7.15, 5.80], re2001: [-4.21, 4.21],
};

/**
 * Each type she can fly, as it is built: half its span spread and folded,
 * whether it folds, and where its exhaust is (off its own model, once the
 * aircraft are loaded).
 */
const TYPES = {
  hellcat: kit(hellcat, 'hellcat', 6.53, 2.9),
  dauntless: kit((g, x, y, z, ry, f, o) => sbd(g, x, y, z, ry, false, o), 'dauntless', 6.33, 6.33),
  devastator: { ...kit(tbd, 'devastator', 7.62, 4.0), build: (g, x, y, z, ry, f, o) => tbd(g, x, y, z, ry, f, false, o) },
  // The Illustrious's Corsair: her outer panels fold
  // up over her. Her exhausts are the stubs down either side under her cowling.
  corsair: kit(corsair, 'corsair', 6.25, 2.8),
  // The Zero and the Val, whose wingtips fold, and the Suisei, which does not
  // fold at all. The Val's exhausts are the stubs either side of her cowling.
  zero: kit(zero, 'zero', 6.0, 5.5),
  val: kit(val, 'val', 7.18, 5.45),
  suisei: { spread: 5.75, folded: 5.75, build: (g, x, y, z, ry, f, o) => suisei(g, x, y, z, ry, false, o), exhaust: () => SUISEI && SUISEI.exhaust },
  // The Graf Zeppelin's: the Bf 109T, and the Stuka in both her forms.
  bf109: kit(bf109, 'bf109', 5.54, 2.55),
  ju87c: { ...kit(ju87c, 'ju87', 6.9, 2.5), ends: 'ju87' },
  ju87d: { ...kit(ju87d, 'ju87', 6.9, 2.5), ends: 'ju87' },
  // And the machines made with the kit in Blender (kitPlane.js). One with a
  // choice of loads is ranged with the one her flight went out with.
  avenger: { ...kit(tbf, 'avenger', 8.25, 3.2), build: (g, x, y, z, ry, f, o) => tbf(g, x, y, z, ry, f, false, o) },
  wildcat: kit(wildcat, 'wildcat', 5.8, 2.4),
  seafire: kit(seafire, 'seafire', 5.62, 2.7),
  firefly: kit(firefly, 'firefly', 6.8, 3.27, ['bombs', 'rockets']),
  b5n: kit(b5n, 'b5n', 7.77, 3.55, ['torpedo', 'bombs']),
  tenzan: kit(tenzan, 'tenzan', 7.45, 3.77, ['torpedo', 'bombs']),
  a5m: kit(a5m, 'a5m', 5.5, 5.5),
  b4y: kit(b4y, 'b4y', 7.5, 3.35, ['torpedo', 'bombs']),
  d373: kit(d373, 'd373', 5.75, 5.75),
  ln401: kit(ln401, 'ln401', 7.0, 2.47),
  pl7: kit(pl7, 'pl7', 9.0, 3.5, ['torpedo', 'bombs']),
  re2001: kit(re2001, 're2001', 5.5, 5.5),
  re2001g: kit(re2001g, 're2001', 5.5, 5.5, ['bombs', 'torpedo']),
};
TYPES.re2001g.ends = 're2001';
for (const [k, T] of Object.entries(TYPES)) [T.tail, T.nose] = ENDS[T.ends || k];

/** Room left round an aeroplane on a lift, in metres. */
const CLEAR = 0.06;
/**
 * Whether one of type `T`, folded, goes down lift `l` inside its edge: 'on' as
 * she taxies, 'across' turned square to that, or null.
 */
export function liftFit(T, l) {
  const long = (T.nose - T.tail) / 2 + CLEAR, wide = T.folded + CLEAR;
  if (wide <= l.hw && long <= l.hd) return 'on';
  if (long <= l.hw && wide <= l.hd) return 'across';
  return null;
}
/** The types, for the tests: how big each is folded and which lift takes her. */
export { TYPES as DECK_TYPES };

/**
 * A carrier. `id` her class; `data` her hull data module; `lifts` her lifts,
 * `{ z, x?, hw, hd, ch }`, the after one last; `hangar` `{ y, z: [z0, z1],
 * hw }`; `citadel` `{ z: [z0, z1], deck, top, foot }`; `paints` for what is
 * built here. A lift with `x` runs on the outside of her hull, one with `well` too in a
 * well through her deck. `look: 'satsuma'`, `weathered` and `lift` as krissShip.js takes
 * them: the Satsuma's plating and teak, at full strength, and her paint not
 * lightened as a dark ship's is.
 */
export function carrier({ id, data: D, lifts: LIFTS, strike = null, hangar: H, citadel: CIT, paints = {}, look = null, weathered = false, lift = true, insideInset = [], dress = null, ends = {} }) {
  const CLS = SHIP_CLASSES[id];
  const LOA = CLS.hull.length;
  const BEAM = CLS.hull.beam;
  const KINDS = CLS.planes.types;
  const P = {
    steel: 0x323f56, steelDark: 0x2a3343, deckSteel: 0x474e56, gunDark: 0x2a3138, cave: 0x14181c,
    armour: 0x4a5158, stripe: 0xd4d0c2, wire: 0x2a2d30, hangar: 0x8a9096, canvas: 0x6b6759, ...paints,
  };
  const MATS = {};
  const M = new Proxy({}, { get: (_, k) => { if (!MATS[k]) MATS[k] = new THREE.MeshLambertMaterial({ color: P[k] ?? P.steel }); return MATS[k]; } });

  const cards = cutCards(D.CARDS, P);
  const surface = surfaceOf(D.SURFACE);
  let mats = null;
  function materials() {
    if (mats) return mats;
    const SL = look === 'satsuma' ? satsumaMaps({ weathered }) : null;
    const plate = (SL && SL.steel) || steelMap();
    const planks = (SL && SL.wood) || woodMap();
    mats = {
      plating: new THREE.MeshPhongMaterial({ vertexColors: true, map: plate, specularMap: plate, specular: 0x3a4148, shininess: 30, side: THREE.DoubleSide }),
      planked: new THREE.MeshPhongMaterial({ vertexColors: true, map: planks, specularMap: planks, specular: 0x16181c, shininess: 5, side: THREE.DoubleSide }),
      sheet: new THREE.MeshPhongMaterial({ vertexColors: true, map: plate, specularMap: plate, specular: 0x3a4148, shininess: 30, side: THREE.DoubleSide }),
      // Her flight deck: deck blue on an American carrier, or whatever her
      // own navy painted it (`paints.flightDeck`).
      deck: new THREE.MeshPhongMaterial({ color: P.flightDeck ?? 0x3e4856, map: planks, specularMap: planks, specular: 0x16181c, shininess: 5 }),
    };
    finish(mats.plating); finish(mats.sheet); finish(mats.planked, 'wood'); finish(mats.deck, 'wood');
    return mats;
  }
  const slices = heldWhileBuilding(() => decodeSlices(D.HULL_B64));
  function hullModel(g) {
    const m = materials();
    for (const geo of slices()) g.add(new THREE.Mesh(geo, [m.plating, m.planked, m.sheet][geo.userData.surface] || m.plating));
  }
  const guns = new Map();
  function gunPiece(kind, ix = -1) {
    // Each mounting as her model draws it, where it has its own piece; a number, the one it is drawn as.
    let own = ix >= 0 && D.GUNS[kind] && D.GUNS[kind].each && D.GUNS[kind].each[ix];
    if (typeof own === 'number') { ix = own; own = D.GUNS[kind].each[ix]; }
    const key = own ? `${kind}#${ix}` : kind;
    if (!guns.has(key)) {
      const p = own || D.GUNS[kind];
      guns.set(key, { house: decodePiece(p.house), guns: p.guns ? decodePiece(p.guns) : null, trunnion: p.trunnion, muzzles: p.muzzles, pitch: p.pitch, roof: p.roof, yaw: p.yaw || 0, yaws: p.yaws || null });
    }
    return guns.get(key);
  }

  // ------------------------------------------------------- her lines ----
  const L = D.LINES;
  const along = (z) => Math.max(0, Math.min(L.nz - 1.0001, (z - L.z0) / L.dz));
  const zAt = (t) => (t * LOA) / 2;
  function keelY(t) {
    const f = along(zAt(t));
    const i = Math.floor(f);
    const a = L.keel[i] > 50 ? L.keel[Math.min(L.nz - 1, i + 1)] : L.keel[i];
    const b = L.keel[Math.min(L.nz - 1, i + 1)] > 50 ? a : L.keel[Math.min(L.nz - 1, i + 1)];
    return Math.max(a, b);
  }
  function shellAt(t, y) {
    const f = along(zAt(t));
    const gg = Math.max(0, Math.min(L.ny - 1.0001, (y - L.y0) / L.dy));
    const i = Math.floor(f), j = Math.floor(gg), u = f - i, v = gg - j;
    const at = (a, b) => L.half[Math.min(L.nz - 1, a) * L.ny + Math.min(L.ny - 1, b)];
    return (at(i, j) * (1 - u) + at(i + 1, j) * u) * (1 - v) + (at(i, j + 1) * (1 - u) + at(i + 1, j + 1) * u) * v;
  }
  function platingAt(z, y) {
    const I = L.inner;
    const k = Math.round((z - I.z0) / I.dz), j = Math.round((y - I.y0) / I.dy);
    if (k < 0 || k >= I.nz || j < 0 || j >= I.ny) return 0;
    return I.w[k * I.ny + j];
  }

  // ------------------------------------------------------- her decks ----
  const FD = D.DECK.y;
  const HANGAR = H.y;
  // Her hangar's deckhead: a gallery deck's height under her flight deck,
  // or -- a flush-decked carrier with nothing between them -- where her
  // description puts it (`hangar.top`).
  const HANGAR_TOP = H.top ?? FD - 2.6;
  // `hangar.under`: how high her bulkheads and frames go, where the deck outside her hangar
  // lies lower than its floor and they would come up through it (her fantail, her forecastle);
  // a function of the place along her where that is so only past its ends (the Akagi's).
  const insideTop = typeof H.under === 'function' ? H.under : () => H.under ?? HANGAR;
  const HANGAR_Z = H.z;
  const HANGAR_HW = H.hw;
  function planAt(side, z) {
    const f = (z - D.DECK.z0) / D.DECK.dz;
    const i = Math.floor(f);
    if (i < 0 || i >= D.DECK.nz - 1) return 0;
    const u = f - i;
    return D.DECK[side][i] * (1 - u) + D.DECK[side][i + 1] * u;
  }
  const FD_FWD = D.DECK.flat.fwd;
  const FD_AFT = D.DECK.flat.aft;
  // Her round-downs, drawn here: a metre at her after end, a hand forward,
  // unless `ends` says where the model's own deck stands past hers (a deck
  // drawn lower than that left a step there, with her beams up through it).
  const FLAT = { aft: FD_AFT + 9, fwd: FD_FWD - 4 };
  const DROP = { aft: 1.0, fwd: 0.25, ...ends };
  const rounded = (d, len, drop) => (d <= 0 ? 0 : drop * Math.min(1, d / len) ** 2);
  // A flight deck the model draws sloping -- the Hosho's, carried out over
  // her stern and running down to it -- is laid along the model's own
  // profile of it (`DECK.profile`, [z, y] from aft forward), and has no
  // round-down drawn on top of that.
  const PRO = D.DECK.profile || null;
  function fdY(z) {
    if (PRO) {
      if (z <= PRO[0][0]) return PRO[0][1];
      for (let i = 1; i < PRO.length; i++) {
        if (z <= PRO[i][0]) return PRO[i - 1][1] + ((PRO[i][1] - PRO[i - 1][1]) * (z - PRO[i - 1][0])) / (PRO[i][0] - PRO[i - 1][0]);
      }
      return PRO[PRO.length - 1][1];
    }
    if (z < FLAT.aft) return FD - rounded(FLAT.aft - z, FLAT.aft - FD_AFT, DROP.aft);
    if (z > FLAT.fwd) return FD - rounded(z - FLAT.fwd, Math.max(0.5, FD_FWD - FLAT.fwd), DROP.fwd);
    return FD;
  }
  const liftX = (l) => l.x || 0;
  // One that runs up the outside of her hull, and not in a well through her deck.
  const atEdge = (l) => !!l.x && !l.well;
  // Where her deck stands at a station: a sloping deck (the Akagi's runs
  // up from her stern) carries her lifts, and an aeroplane on it, up its
  // slope; a flat one is her flight deck's height all along, round-downs
  // apart, which no lift or aeroplane stands on.
  const deckAt = (z) => (PRO ? fdY(z) : FD);
  const liftTop = (l) => deckAt(l.z);
  function liftOutline(hw, hd, ch) {
    return [[-hw + ch, -hd], [hw - ch, -hd], [hw, -hd + ch], [hw, hd - ch], [hw - ch, hd], [-hw + ch, hd], [-hw, hd - ch], [-hw, -hd + ch]];
  }
  function wellHalf(l, dz) {
    const a = Math.abs(dz);
    if (a > l.hd) return 0;
    if (a <= l.hd - l.ch) return l.hw;
    return l.hw - (a - (l.hd - l.ch));
  }
  const inWell = (z, margin = 0) => LIFTS.some((l) => !atEdge(l) && Math.abs(z - l.z) < l.hd + margin);

  /** Her runway over the outline of her flight deck, her lift wells cut out of it. */
  function runway(g) {
    const zs = [];
    for (let z = FD_AFT; z <= FD_FWD + 1e-6; z += 0.5) zs.push(z);
    for (const l of LIFTS) for (const dz of [-l.hd, -l.hd + l.ch, l.hd - l.ch, l.hd]) zs.push(l.z + dz);
    zs.sort((a, b) => a - b);
    const pos = [], uv = [], idx = [];
    const quad = (xa0, xa1, za, xb0, xb1, zb) => {
      if (xa1 - xa0 < 0.01 && xb1 - xb0 < 0.01) return;
      const n = pos.length / 3;
      const ya = fdY(za) + 0.02, yb = fdY(zb) + 0.02;
      pos.push(xa0, ya, za, xa1, ya, za, xb1, yb, zb, xb0, yb, zb);
      uv.push(xa0, za, xa1, za, xb1, zb, xb0, zb);
      idx.push(n, n + 2, n + 1, n, n + 3, n + 2);
    };
    for (let i = 0; i < zs.length - 1; i++) {
      const za = zs[i], zb = zs[i + 1];
      if (zb - za < 1e-4) continue;
      const la = -planAt('stbd', za), ra = planAt('port', za);
      const lb = -planAt('stbd', zb), rb = planAt('port', zb);
      if (ra - la < 0.5 && rb - lb < 0.5) continue;
      const mid = (za + zb) / 2;
      const lift = LIFTS.find((l) => mid > l.z - l.hd && mid < l.z + l.hd);
      if (!lift) { quad(la, ra, za, lb, rb, zb); continue; }
      const x = liftX(lift);
      const ea = wellHalf(lift, za - lift.z), eb = wellHalf(lift, zb - lift.z);
      quad(la, Math.max(la, Math.min(ra, x - ea)), za, lb, Math.max(lb, Math.min(rb, x - eb)), zb);
      quad(Math.min(ra, Math.max(la, x + ea)), ra, za, Math.min(rb, Math.max(lb, x + eb)), rb, zb);
    }
    // Carried a little on under the model's own deck past her ends, where the
    // two don't quite meet (`ends.lap`, metres).
    const lap = (z, d) => {
      const y = fdY(z) - 0.05, [l, r] = [-planAt('stbd', z), planAt('port', z)], n = pos.length / 3;
      const [za, zb] = d < 0 ? [z + d, z + 0.02] : [z - 0.02, z + d];
      pos.push(l, y, za, r, y, za, r, y, zb, l, y, zb);
      uv.push(l, za, r, za, r, zb, l, zb);
      idx.push(n, n + 2, n + 1, n, n + 3, n + 2);
    };
    if (ends.lap?.[0]) lap(FD_AFT, -ends.lap[0]);
    if (ends.lap?.[1]) lap(FD_FWD, ends.lap[1]);
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    geo.setIndex(idx);
    geo.computeVertexNormals();
    const deck = new THREE.Mesh(geo, materials().deck);
    deck.userData.deck = true;
    g.add(deck);
    // And its underside: drawn from above only, the sky showed through her
    // deck's edges to anyone low down beside her.
    const under = new THREE.Mesh(geo, underMat());
    under.position.y = -0.03;
    g.add(under);
    return deck;
  }
  let underCache = null;
  /** Her flight deck from below: dark steel. */
  function underMat() {
    if (!underCache) underCache = new THREE.MeshLambertMaterial({ color: P.steelDark ?? 0x2b3036, side: THREE.BackSide });
    return underCache;
  }
  /** A broken white centreline, and her arrester wires across her after end. */
  function deckMarks(g) {
    for (let z = FD_AFT + 12; z < FD_FWD - 6; z += 8) {
      if (inWell(z, 3.5)) continue;
      box(g, M.stripe, 0.45, 0.03, 4.5, 0, fdY(z) + 0.035, z);
    }
    for (let z = FD_AFT + 14; z <= FD_AFT + 50; z += 4.5) {
      if (inWell(z, 1)) continue;
      const half = Math.min(planAt('stbd', z), planAt('port', z)) - 1.2;
      if (half < 2) continue;
      const w = cyl(g, M.wire, 0.05, 0.05, half * 2, 0, fdY(z) + 0.12, z, 6);
      w.rotation.z = Math.PI / 2;
      for (const s of [-1, 1]) cyl(g, M.gunDark, 0.18, 0.2, 0.22, s * half, fdY(z) + 0.11, z, 10);
    }
  }
  // `hangar.trunkHead`: how far under her flight deck the lifts' trunks stop.
  const TRUNK_HEAD = H.trunkHead ?? 0.12;
  /** The wells through her flight deck: coamings and trunks down to her hangar. */
  function liftWells(g) {
    for (const l of LIFTS) {
      if (atEdge(l)) continue;
      const pts = liftOutline(l.hw + 0.05, l.hd + 0.05, l.ch).map(([px, pz]) => [px + liftX(l), pz]);
      for (let i = 0; i < pts.length; i++) {
        const [ax, az] = pts[i], [bx, bz] = pts[(i + 1) % pts.length];
        const len = Math.hypot(bx - ax, bz - az) + 0.2;
        const ry = Math.atan2(bx - ax, bz - az);
        const top = deckAt(l.z + (az + bz) / 2);
        box(g, M.steelDark, 0.3, 0.16, len, (ax + bx) / 2, top + 0.06, l.z + (az + bz) / 2, ry);
        // The trunk down to her hangar -- unless the model draws its own
        // (`trunk: false`), when this stood just outboard of it.
        // Its head stands under the deck's plate, not level with it: level, it flickered through her runway round the lift.
        if (l.trunk !== false) box(g, M.steelDark, 0.24, top - TRUNK_HEAD - HANGAR_TOP, len, (ax + bx) / 2, (top - TRUNK_HEAD + HANGAR_TOP) / 2, l.z + (az + bz) / 2, ry).userData.inside = true;
      }
      if (l.trunk === false) continue;
      for (const sgn of [-1, 1]) {
        for (const dz of [-l.hd + 1.6, l.hd - 1.6]) {
          const top = deckAt(l.z + dz) - TRUNK_HEAD;
          box(g, M.gunDark, 0.3, top - HANGAR, 0.3, liftX(l) + sgn * (l.hw + 0.12), (top + HANGAR) / 2, l.z + dz).userData.inside = true;
        }
      }
    }
  }
  /** Her lifts, each a planked platform on its grillage, each its own group. */
  function elevators(g) {
    return LIFTS.map((l, i) => {
      const lift = new THREE.Group();
      const top = liftTop(l);
      lift.position.set(liftX(l), top, l.z);
      lift.userData.dynamic = true;
      g.add(lift);
      const pts = liftOutline(l.hw - 0.06, l.hd - 0.06, l.ch - 0.025);
      const pos = [], uv = [], idx = [];
      const n = pts.length;
      for (const [px, pz] of pts) { pos.push(px, 0.02, pz); uv.push(px, pz + l.z); }
      for (const [px, pz] of pts) { pos.push(px, -0.25, pz); uv.push(px, pz + l.z); }
      pos.push(0, 0.02, 0); uv.push(0, l.z);
      pos.push(0, -0.25, 0); uv.push(0, l.z);
      const hubTop = 2 * n, hubBot = 2 * n + 1;
      for (let k = 0; k < n; k++) {
        const j = (k + 1) % n;
        idx.push(hubTop, j, k, hubBot, n + k, n + j, k, n + j, n + k, k, j, n + j);
      }
      const geo = new THREE.BufferGeometry();
      geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
      geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
      geo.setIndex(idx);
      geo.computeVertexNormals();
      lift.add(new THREE.Mesh(geo, materials().deck));
      for (let k = -3; k <= 3; k++) box(lift, M.steelDark, 0.26, 0.16, 2 * l.hd - 2.4, k * (l.hw / 4), -0.33, 0);
      box(lift, M.steelDark, 2 * l.hw - 1.2, 0.16, 0.5, 0, -0.33, 0);
      // A deck-edge lift runs on rails up the outside of her hull.
      if (atEdge(l)) for (const dz of [-l.hd + 1.0, l.hd - 1.0]) box(lift, M.steel, 0.5, 0.5, 0.5, -Math.sign(l.x) * (l.hw - 0.3), -0.3, dz);
      mergeStatic(lift);
      return { group: lift, phase: i / LIFTS.length, edge: atEdge(l), top, drop: top - HANGAR, z: l.z, hw: l.hw, hd: l.hd, ch: l.ch };
    });
  }
  // A reading that is the model's own girders or lift trunk inside her, not
  // her side: far short of her breadth there, or within a lift's line where
  // she is well broader. Taken for her side, it stood a bulkhead down the
  // middle of a lift's well (the Ranger's, the Ryujo's).
  const own = (z, y, w) => {
    const s = shellAt((2 * z) / LOA, y);
    if (w < 0.5 * s) return true;
    const l = LIFTS.find((q) => !atEdge(q) && Math.abs(z - q.z) < q.hd + 3.5);
    return !!l && w < l.hw + 1.5 && s > l.hw + 2;
  };
  function hangarHalf(z, y0, y1) {
    let plating = Infinity;
    for (let dz = -3; dz <= 3; dz++) {
      for (let y = y0; y <= y1 + 1e-6; y += 0.5) {
        const w = platingAt(z + dz, y);
        if (w > 0 && !own(z + dz, y, w)) plating = Math.min(plating, w);
      }
    }
    // `hangar.inset`: how far inside her plating it stands (a lift hard against her side needs all of it).
    return Math.max(0.5, Math.min(HANGAR_HW, plating - (H.inset ?? 1.2)));
  }
  function hangar(g) {
    const [z0, z1] = HANGAR_Z, y0 = HANGAR, y1 = HANGAR_TOP;
    const half = (z) => hangarHalf(z, y0 + 0.5, y1);
    const N = 60;
    sheet(g, M.deckSteel, z0, z1, half, () => y0, N).userData.inside = true;
    // `hangar.open`: her deckhead is cut away under her lifts' wells, so a lift
    // is seen going down into her hangar and not into a dark lid.
    const wells = H.open ? LIFTS.filter((l) => !atEdge(l)).map((l) => [l.z - l.hd - 0.1, l.z + l.hd + 0.1, l.hw + 0.1, liftX(l)]).sort((a, b) => a[0] - b[0]) : [];
    if (!wells.length) sheet(g, M.steelDark, z0, z1, half, () => y1, N, false).userData.inside = true;
    else {
      const lid = strip();
      const lay = (a, b, k = 0, x = 0) => {
        const n = Math.max(1, Math.round((b - a) / 2));
        for (let i = 0; i < n; i++) {
          const za = a + ((b - a) * i) / n, zb = a + ((b - a) * (i + 1)) / n;
          for (const sgn of [-1, 1]) if (half(za) > k && half(zb) > k) lid.quad([x + sgn * k, y1, za], [sgn * half(za), y1, za], [sgn * half(zb), y1, zb], [x + sgn * k, y1, zb], [0, -1, 0]);
        }
      };
      let at = z0;
      for (const [a, b, w, x] of wells) { lay(at, a); lay(a, b, w, x); at = b; }
      lay(at, z1);
      const m = lid.mesh(g, M.steelDark);
      if (m) m.userData.inside = true;
    }
    for (const out of [1, -1]) {
      const w = strip();
      for (let i = 0; i < N; i++) {
        const za = z0 + ((z1 - z0) * i) / N, zb = z0 + ((z1 - z0) * (i + 1)) / N;
        for (const sgn of [-1, 1]) w.quad([sgn * half(za), y0, za], [sgn * half(za), y1, za], [sgn * half(zb), y1, zb], [sgn * half(zb), y0, zb], [sgn * out, 0, 0]);
      }
      const m = w.mesh(g, out > 0 ? M.steel : M.hangar);
      if (m) m.userData.inside = true;
    }
    for (const [z, out] of [[z0, -1], [z1, 1]]) {
      for (const face of [1, -1]) {
        const e = strip();
        const w = half(z);
        e.quad([-w, y0, z], [w, y0, z], [w, y1, z], [-w, y1, z], [0, 0, out * face]);
        const m = e.mesh(g, face > 0 ? M.steel : M.hangar);
        if (m) m.userData.inside = true;
      }
    }
    for (let z = z0 + 4; z < z1 - 2; z += 4.2) {
      const w = half(z);
      for (const sgn of [-1, 1]) box(g, M.steelDark, 0.28, y1 - y0, 0.38, sgn * (w - 0.16), (y0 + y1) / 2, z).userData.inside = true;
      if (inWell(z, 0.4)) continue;
      box(g, M.steelDark, w * 2 - 0.4, 0.32, 0.28, 0, y1 - 0.2, z).userData.inside = true;
    }
    // The bulkheads of her gallery deck over it, up to her flight deck --
    // unless the model draws its own there (`hangar.gallery: false`).
    if (H.gallery === false) return;
    // Beside a lift whose trunk is the model's own, just inside its line,
    // behind the model's walls: outboard of them it stood in her open gallery.
    const own = LIFTS.filter((l) => l.trunk === false && !atEdge(l));
    const gh = (z) => {
      const w = hangarHalf(z, HANGAR + 0.5, FD - 0.2);
      const l = own.find((q) => Math.abs(z - q.z) < q.hd + 1.5);
      return l ? Math.min(w, l.hw - 0.3) : w;
    };
    const w = strip();
    for (let i = 0; i < N; i++) {
      const za = z0 + ((z1 - z0) * i) / N, zb = z0 + ((z1 - z0) * (i + 1)) / N;
      const ta = deckAt(za) - 0.2, tb = deckAt(zb) - 0.2;
      for (const sgn of [-1, 1]) w.quad([sgn * gh(za), y1, za], [sgn * gh(za), ta, za], [sgn * gh(zb), tb, zb], [sgn * gh(zb), y1, zb], [sgn, 0, 0]);
    }
    const m = w.mesh(g, M.steelDark);
    if (m) m.userData.inside = true;
  }
  const WHEELS = 0.04;
  function machine(g, role, x, y, z, yaw, folded, opts = { lod: true }) {
    const T = TYPES[KINDS[role]] || TYPES.avenger;
    return T.build(g, x, y, z, yaw, folded, opts);
  }
  /** Where her air group is struck below: folded down both sides, and one down the middle. */
  function hangarSpots() {
    const spots = [];
    const [z0, z1] = HANGAR_Z;
    let side = 0;
    for (let z = z1 - 7; z > z0 + 6; z -= 13) {
      const w = hangarHalf(z, HANGAR + 0.5, HANGAR_TOP);
      const role = side++ % 2 ? 'fighter' : 'torpedo';
      const T = TYPES[KINDS[role]] || TYPES.avenger;
      if (w >= 2 * T.folded + 1.0 && !inWell(z, 6.5)) {
        const x = w - T.folded - 0.4;
        spots.push({ x: -x, y: HANGAR, z, role, folded: true });
        spots.push({ x, y: HANGAR, z, role, folded: true });
      }
      const zm = z - 6.5;
      const D2 = TYPES[KINDS.dive] || TYPES.dauntless;
      if (zm > z0 + 5 && hangarHalf(zm, HANGAR + 0.5, HANGAR_TOP) >= D2.folded + 0.5 && !inWell(zm, 5)) {
        spots.push({ x: 0, y: HANGAR, z: zm, role: 'dive', folded: true });
      }
    }
    // Fighters too broad folded to stand two abreast in her (a Zero folds only
    // her wingtips): in line down the middle, wherever nothing stands yet.
    if (!spots.some((s) => s.role === 'fighter')) {
      const F = TYPES[KINDS.fighter];
      for (let z = z1 - 7; F && z > z0 + 6; z -= 0.5) {
        if (hangarHalf(z, HANGAR + 0.5, HANGAR_TOP) < F.folded + 0.5 || inWell(z, 5)) continue;
        if (spots.some((s) => Math.abs(s.z - z) < 10.5)) continue;
        spots.push({ x: 0, y: HANGAR, z, role: 'fighter', folded: true });
      }
    }
    return spots;
  }
  function airGroup(g) {
    for (const s of hangarSpots()) {
      const a = machine(g, s.role, s.x, s.y + WHEELS, s.z, s.x < 0 ? 0.04 : s.x > 0 ? -0.04 : 0, s.folded);
      a.traverse((o) => { o.userData.inside = true; });
    }
  }

  // -------------------------------------------------------- her guns ----
  const stowed = (m) => (m.rest === undefined ? m.angle : m.rest);
  function sculpted(g, kind, x, y, z, rest, trainRate, name, ix = -1) {
    const piece = gunPiece(kind, ix);
    const m = new THREE.Group();
    m.position.set(x, y, z);
    // turned to look along its barrels: stands as its model drew it (`yaws`)
    const yaw = piece.yaws && ix >= 0 ? (piece.yaws[ix] ?? piece.yaw) : piece.yaw;
    m.rotation.y = rest + yaw;
    m.userData.drawnYaw = yaw;
    m.userData.rest = 0;
    m.userData.dynamic = true;
    m.userData.mounting = true;
    m.userData.trainRate = trainRate;
    if (name) m.userData.name = name;
    m.add(new THREE.Mesh(piece.house, materials().sheet));
    const cradle = new THREE.Group();
    cradle.position.set(...piece.trunnion);
    cradle.rotation.x = -piece.pitch;
    if (piece.guns) cradle.add(new THREE.Mesh(piece.guns, materials().sheet));
    m.add(cradle);
    arm(m, cradle, piece.muzzles);
    g.add(m);
    return m;
  }
  function seatFor(kind, x, z, what) {
    let best = null, bd = Infinity;
    for (const s of D.MOUNTS[kind] || []) {
      const d = Math.hypot(s.x - x, s.z - z);
      if (d < bd) { bd = d; best = s; }
    }
    if (!best || bd > 0.8) throw new Error(`the ${CLS.name} has a ${what} at ${x}, ${z} her model does not`);
    return { ...best, ix: (D.MOUNTS[kind] || []).indexOf(best) };
  }
  function mainBattery(g) {
    const turrets = CLS.turrets.map((t) => {
      const s = seatFor(t.piece || 'dp', t.x, t.z, 'dual-purpose gun');
      const m = sculpted(g, t.piece || 'dp', s.x, s.y, s.z, stowed(t), CLS.gun.traverse, t.name, s.ix);
      m.userData.rest = undefined;
      return m;
    });
    g.userData.turrets = turrets;
    return turrets;
  }
  function mountings(g) {
    // Her secondary battery, where she has one besides her main: the Akagi's
    // high-angle twelve-centimetre twins beside her casemate 20 cm.
    const sec = (CLS.secondary ? CLS.secondary.mounts : []).map((spec) => {
      const kind = spec.piece || CLS.secondary.piece || 'dp';
      const s = seatFor(kind, spec.x, spec.z, `${CLS.secondary.caliber} mm`);
      const m = sculpted(g, kind, s.x, s.y, s.z, stowed(spec), CLS.secondary.traverse, undefined, s.ix);
      m.userData.rest = 0;
      m.userData.sector = { angle: spec.angle, arc: spec.arc, stow: idleStow(stowed(spec), spec, m.userData.drawnYaw) };
      // and started there: drawn outside its arc, it was caught out of it
      if (m.userData.drawnYaw) m.rotation.y = m.userData.sector.stow;
      m.userData.stops = CLS.secondary.elev || null;
      m.userData.lift = spec.lift || null;
      return m;
    });
    g.userData.secMounts = sec;
    const aa = [];
    for (const gun of CLS.aa.guns) {
      for (const spec of gun.mounts) {
        const s = seatFor(gun.piece, spec.x, spec.z, `${gun.caliber} mm`);
        const a = sculpted(g, gun.piece, s.x, s.y, s.z, stowed(spec), gun.caliber < 25 ? 0.8 : 0.6, undefined, s.ix);
        a.userData.rest = 0;
        a.userData.sector = { angle: spec.angle, arc: spec.arc, stow: idleStow(stowed(spec), spec, a.userData.drawnYaw) };
        // and started there: drawn outside its arc, it was caught out of it
        if (a.userData.drawnYaw) a.rotation.y = a.userData.sector.stow;
        a.userData.stops = gun.elev || null;
        a.userData.lift = spec.lift || null;
        aa.push(a);
      }
    }
    if (aa.length !== lightMounts(CLS).length) throw new Error(`the ${CLS.name} built a light battery her datasheet does not list`);
    g.userData.aaMounts = aa;
    return { sec, aa };
  }

  // ------------------------------------------------------ her armour ----
  function armour(g) {
    const inside = (o) => { if (o) o.userData.inside = o.userData.held = true; return o; };
    // Inside the narrower of her two sides: her half-breadth is the wider
    // one's, and where a sponson or gallery makes her wider to one side (the
    // Shinano's port side amidships, 1.6 m) the belt came out through the
    // other's plating.
    const at = (z, y, in_) => {
      const s = shellAt((2 * z) / LOA, y), p = platingAt(z, y);
      return Math.max(0.4, (p > 0 ? Math.min(s, p) : s) - in_);
    };
    const N = 56;
    const [z0, z1] = CIT.z;
    // `turns`: heights her side turns at between the belt's top and its foot
    // (build/true-beam.mjs), which a plate straight across would stand out through.
    const ROWS = [CIT.top, ...(CIT.turns || []), CIT.foot];
    const belt = strip();
    for (let i = 0; i < N; i++) {
      const za = z0 + ((z1 - z0) * i) / N, zb = z0 + ((z1 - z0) * (i + 1)) / N;
      for (const sgn of [-1, 1]) for (let j = 1; j < ROWS.length; j++) {
        const t = ROWS[j - 1], f = ROWS[j];
        belt.quad([sgn * at(za, t, 0.8), t, za], [sgn * at(za, f, 0.8), f, za],
          [sgn * at(zb, f, 0.8), f, zb], [sgn * at(zb, t, 0.8), t, zb], [-sgn, 0, 0]);
      }
    }
    inside(belt.mesh(g, M.armour));
    for (const up of [true, false]) inside(sheet(g, M.armour, z0, z1, (z) => at(z, CIT.deck, 1.0), () => CIT.deck + (up ? 0.06 : -0.06), 48, up));
  }
  let screwGeo = null;
  function screws(g) {
    if (!screwGeo) screwGeo = D.SCREWS.map((s) => decodePiece(s.piece));
    D.SCREWS.forEach((s, i) => {
      const hub = new THREE.Group();
      hub.position.set(s.x, s.y, s.z);
      hub.userData.dynamic = true;
      hub.userData.screw = { hand: s.x < 0 ? -1 : 1 };
      hub.add(new THREE.Mesh(screwGeo[i], materials().sheet));
      g.add(hub);
    });
  }

  // --------------------------------------------------------- deck cycle ----
  const LIFT_DROP = FD - HANGAR;
  // Where her aeroplanes start their run, and where one coming home picks up a wire.
  const SPOT = FD_AFT + 24;
  const landZ = () => FD_AFT + 20;
  function deckAircraft(g) {
    const plane = new THREE.Group();
    plane.userData.dynamic = true;
    g.add(plane);
    const kinds = {};
    for (const role of ['torpedo', 'fighter', 'dive']) {
      const T = TYPES[KINDS[role]] || TYPES.avenger;
      // A type with a choice of loads (the Hosho's B4Y) is ranged with the
      // one her flight went out with: built once for each of them.
      for (const load of T.loads || [null]) {
        const body = T.build(plane, 0, 0, 0, 0, role === 'torpedo', load ? { load } : {});
        const prop = body.userData.prop || null;
        kinds[load && load !== (T.loads || [])[0] ? `${role}:${load}` : role] = {
          body, prop, props: body.userData.props || (prop ? [prop] : []), wings: null,
          fold: body.userData.fold || null, gear: body.userData.gear || null, blur: propBlur(prop), exhaust: T.exhaust() || [],
        };
      }
    }
    const out = { group: plane, kinds, role: 'torpedo' };
    out.pick = (role, load = null) => {
      // A flight bombing from the level is her carrier's attack type.
      const base = kinds[role] ? role : role === 'level' && kinds.dive ? 'dive' : 'torpedo';
      const r = load && kinds[`${base}:${load}`] ? `${base}:${load}` : base;
      for (const [k, v] of Object.entries(kinds)) v.body.visible = k === r;
      const k = kinds[r];
      // Another aeroplane's wings are not where this one's were left.
      if (out.is !== r) { out.is = r; out.out = null; }
      out.role = base;
      out.load = load;
      out.prop = k.prop; out.props = k.props; out.wings = k.wings; out.fold = k.fold; out.gear = k.gear;
      out.blur = k.blur; out.exhaust = k.exhaust;
    };
    out.pick('torpedo');
    return out;
  }
  const ON = 0.04;
  // Her deck's rise forward at a station, as an angle (none on a flat one).
  const slope = (z) => (PRO ? Math.atan2(deckAt(z + 1) - deckAt(z - 1), 2) : 0);
  /**
   * The lift that works each of her aeroplanes, and how she stands on it: the
   * aftmost on her centreline that she fits, straight if any will take her so
   * and turned across it if not. A Val was struck down by the Akagi's midships
   * lift, being too long for the after one. `strike` names the lift they are struck down by
   * where it is not the aftmost: the Enterprise's stands right at her stern, abaft her wires.
   */
  const WORKS = {};
  const FAR = 60;
  for (const [role, kind] of Object.entries(KINDS)) {
    const T = TYPES[kind] || TYPES.avenger;
    const order = LIFTS.map((l, i) => i).filter((i) => !atEdge(LIFTS[i])).reverse();
    const aft = order.length ? order[0] : LIFTS.length - 1;
    const near = (strike != null && liftFit(T, LIFTS[strike]) ? strike : undefined) ?? order.find((i) => i === aft && liftFit(T, LIFTS[i]))
      ?? order.find((i) => liftFit(T, LIFTS[i]) === 'on') ?? order.find((i) => liftFit(T, LIFTS[i])) ?? aft;
    const across = liftFit(T, LIFTS[near]) === 'across';
    const mid = (T.nose + T.tail) / 2, home = LIFTS[near].z - mid;
    // Her line: a little ahead of the lift that brings her up, where there is deck enough before her
    // to get off from there. Where there is not, back down the deck: a little way by hand, tail
    // first, or under her own power nose aft and about on it, no further off than FAR.
    const need = FD_FWD - flyoffProfile(AERO[kind] || AERO.avenger, 400, kind).lift - 14, on = home + 17;
    let spot = on, mode = 'on';
    if (need < on) {
      spot = need;
      if (need < home + 8) {
        spot = Math.min(home - 2, Math.max(SPOT, need, home - FAR));
        mode = home - spot > 20 ? 'back' : 'pushed';
      }
    }
    WORKS[role] = { lift: near, yaw: across ? Math.PI / 2 : 0, mid, spot, back: mode === 'back', mode, kind };
  }
  const spotOf = (role) => (WORKS[role] ? WORKS[role].spot : SPOT);
  const workFor = (deck, role) => {
    const w = WORKS[role] || WORKS.torpedo || Object.values(WORKS)[0];
    return { ...w, lift: deck.lifts[w.lift] };
  };
  /** Where she stands on a lift: her middle on its middle, whichever way she is turned. */
  const stand = (w, yaw) => [w.lift.group.position.x - w.mid * Math.sin(yaw), w.lift.group.position.z - w.mid * Math.cos(yaw)];
  function below(deck, p, w) {
    if (deck.owner && p.parent !== deck.owner) return;
    const [x, z] = stand(w, w.yaw);
    p.position.set(x, HANGAR + ON, z);
    p.rotation.set(0, w.yaw, 0);
  }

  const PROFILES = new Map(), DRILLS = new Map();
  /** One integrated run off her deck for a type off a line. */
  function profileFor(kind, spot) {
    const key = `${kind} ${spot}`;
    if (!PROFILES.has(key)) PROFILES.set(key, flyoffProfile(AERO[kind] || AERO.avenger, FD_FWD - spot, kind));
    return PROFILES.get(key);
  }
  /** What is done with one of her aeroplanes from her hangar to the line. */
  function drillFor(deck, role) {
    const w = workFor(deck, role), key = `${role} ${w.kind}`;
    if (!DRILLS.has(key)) {
      const yaw = w.yaw || (w.back ? Math.PI : 0), [x, z] = stand(w, yaw);
      DRILLS.set(key, handling({ from: [x, z], yaw, to: [0, w.spot], mode: w.mode, kind: w.kind }));
    }
    return DRILLS.get(key);
  }
  /**
   * Where an aeroplane's run leaves her, in the ship's own frame and at the attitude she is drawn
   * at; and how far nose up her model sits, which is no part of the way she flies.
   */
  function endPoseOf(kind, spot, lane = 0) {
    const pr = profileFor(kind, spot), e = pr.rows[pr.rows.length - 1], z = spot + e[0];
    return { x: lane + e[7], y: Math.max(deckAt(Math.min(z, FD_FWD)), deckAt(spot)) + e[1] + ON, z, pitch: e[2], sits: sitsUp(kind), legs: legsUp(pr.rows.length * pr.dt - pr.legs) };
  }

  /** One of her deck's aeroplanes that nothing is being done with: three at the most, each made when first wanted. */
  function spare(deck) {
    let m = deck.machines.find((q) => !q.busy);
    if (!m && deck.machines.length < 3) {
      m = deckAircraft(deck.owner);
      if (deck.outfit) deck.outfit(m);
      m.group.visible = false;
      deck.machines.push(m);
    }
    if (!m) {
      // All of them out: whatever was begun first is let go of.
      const a = deck.actors.shift();
      m = a.m;
    }
    m.busy = true;
    m.engine = {};
    for (const h of m.props || []) h.rotation.z = 0;
    return m;
  }
  function putBelow(deck, a) {
    a.done = true;
    a.m.busy = false;
    a.m.group.visible = false;
    if (a.m.gear) a.m.gear(1);
    below(deck, a.m.group, workFor(deck, a.role));
  }
  const setWings = (m, out) => { if (m.fold && m.out !== out) { m.out = out; m.fold(1 - out); } };
  const spin = (m, rate, dt) => { for (const h of m.props || []) h.rotation.z += rate * dt; };
  // Stopped as her model stands them, no blade upright: a tall machine's
  // would go up through the flight deck when she is struck below.
  const still = (m, share) => {
    for (const h of m.props || []) h.rotation.z += (Math.ceil(h.rotation.z / (Math.PI * 2) - 1e-6) * Math.PI * 2 - h.rotation.z) * share;
  };

  const POSE = {}, ROW = [];
  /**
   * One launch at `t`: up the lift that works her, over the deck to her line, run up on her brakes
   * and flown off the bow (flyoff.js). Each is an aeroplane of her own with her own clock, whatever
   * else is ordered while she is at it: the next order comes in the moment the simulation has this
   * one in the air, which is a moment before the picture has her off the bow, and it used to take
   * her off the deck there and then.
   */
  function stepLaunch(deck, a, t, dt) {
    const { m, H, pr } = a, p = m.group;
    let w, k = -1;
    if (a.t0 === null) {
      // Fetched up while the one before her goes, and waiting on the lift with her engine turning over.
      w = Math.min(H.wait, H.start + Math.max(0, t - a.r0));
      if (a.off !== undefined) {
        w = Math.max(H.start, a.offW - Math.max(0, t - a.off) * 1.4);
        if (w <= 0) { putBelow(deck, a); return; }
      }
    } else {
      [w, k] = a.clock.at(t - a.t0);
    }
    const o = H.pose(w, POSE), aboard = !(deck.owner && p.parent !== deck.owner);
    const lift = a.lift == null ? null : deck.lifts[a.lift];
    if (!lift) { /* ranged on her deck already */ } else if (w < H.clear) {
      // The lift down for her from wherever it was, and up with her on it.
      const u = w < 0 ? 0 : o.lift;
      const from = a.liftFrom ?? 0;
      lift.at = w < 0 ? lift.top - lift.drop * Math.max(from, from + (1 - from) * ease((w - H.start) / -H.start)) : lift.top - lift.drop * (1 - u);
      lift.by = a;
    } else if (lift.by === a) lift.at = lift.top;
    if (k >= a.flown) {
      if (!a.done) {
        gone(deck, a, a.t0 + a.clock.dur);
        putBelow(deck, a);
      }
      return;
    }
    if (!aboard) return;
    p.visible = true;
    let speed = 0;
    if (k < 0) {
      // In her hangar until the lift is down for her.
      const y = w < 0 ? HANGAR : w < H.clear ? lift.at : deckAt(o.z);
      setWings(m, w < H.clear ? 0 : o.wings);
      if (m.gear) m.gear(0);
      p.position.set(o.x, y + ON + o.bob, o.z);
      p.rotation.set(-o.pitch - slope(o.z) * Math.cos(o.yaw) * (w < H.clear ? 0 : 1), o.yaw, o.roll);
    } else {
      const [s, h, up, , v, bank, yaw, x] = rowAt(pr, k, ROW), z = a.spot + s;
      setWings(m, 1);
      speed = v;
      o.power = 1;
      // On a sloping deck her run climbs it, the deck under her wheels until she lifts off it.
      const deckY = z < FD_FWD ? deckAt(z) : Math.max(deckAt(FD_FWD), deckAt(a.spot));
      p.position.set(a.lane + x, deckY + ON + h, z);
      p.rotation.set(-up - slope(z) * Math.max(0, 1 - Math.max(0, h) / 1.5), yaw, bank);
      if (m.gear) m.gear(legsUp(k - pr.legs));
    }
    const on = w >= H.engine && a.off === undefined;
    if (on && a.lit === undefined) a.lit = t;
    if (!on && w < H.engine) a.lit = undefined;
    const rate = propRate(engineStart(m.engine, on, on ? t - a.lit : 0, o.power, dt, deck.fx, p, m.exhaust), speed, pr.vr);
    if (rate < 0.3 && !on) still(m, 1); else spin(m, rate, dt);
    if (m.blur) m.blur(rate);
    // The stacks as she opens right up on her brakes.
    if (deck.fx && o.power > 0.9 && k < 0.6 && (a.puff = (a.puff || 0) - dt) <= 0) {
      a.puff = 0.12;
      smoke(deck.fx, p, m.exhaust);
    }
  }
  const PUFF = new THREE.Vector3();
  function smoke(fx, p, stacks) {
    if (!fx.spawn || !stacks) return;
    p.updateMatrixWorld();
    for (const at of stacks) {
      PUFF.fromArray(at).applyMatrix4(p.matrixWorld);
      fx.spawn({ x: PUFF.x, y: PUFF.y, z: PUFF.z, vx: (Math.random() - 0.5) * 1.2, vy: 0.5, vz: (Math.random() - 0.5) * 1.2,
        size: 0.35, grow: 2.2, ttl: 0.9, color: 0x5c5a56, opacity: 0.3, drag: 0.6, lift: 0.5, billow: true });
    }
  }
  /** She is off and away at `at`: where from and what she is, kept for the game to hand to her flight. */
  function gone(deck, a, at) {
    deck.gone.push({ endPose: a.endPose, at, role: a.role, kind: a.kind, load: a.load });
    if (deck.gone.length > 4) deck.gone.shift();
    if (deck.current === a) { deck.airborneAt = at; deck.airborne = true; }
  }

  /** One coming home at `t`: the wire, up the deck to the lift that takes her, and below on it. */
  function stepTrap(deck, a, t, dt) {
    const { m } = a, p = m.group, work = workFor(deck, a.role), lift = work.lift, HOME = stand(work, 0)[1];
    const at = recoveryAt(t - a.t0, landZ(), HOME);
    if (at.done) {
      lift.by = null;
      putBelow(deck, a);
      if (deck.current === a) { deck.landAt = null; deck.stowed = true; }
      return;
    }
    if (at.lift > 0) { lift.at = lift.top - lift.drop * at.lift; lift.by = a; }
    const ly = at.lift > 0 ? lift.at : lift.top;
    if (deck.owner && p.parent !== deck.owner) return;
    p.visible = true;
    if (m.gear) m.gear(0);
    setWings(m, at.wings);
    // Turned across the lift over the last of the way to it, her wings in by then.
    const q = work.yaw * (at.lift > 0 ? 1 : ease(1 - (HOME - at.z) / 9));
    const [qx, qz] = stand(work, q);
    // One off her centreline is steered for over the last of the way too.
    const side = lift.group.position.x * ease(1 - (HOME - at.z) / 12);
    p.position.set(q ? qx : side, (at.lift > 0 ? ly : deckAt(at.z)) + ON, q ? qz + (at.z - HOME) : at.z);
    p.rotation.set(at.lift > 0 ? 0 : -slope(at.z), q, 0);
    if (at.lift > 0) still(m, Math.min(1, at.lift * 4)); else spin(m, at.turning, dt);
    if (m.blur) m.blur(at.lift > 0 ? 0 : at.turning);
  }

  /**
   * Her deck at `t`: her lifts on their idle rounds, and whatever aeroplanes are on their way off
   * it or home to it, each on her own clock.
   */
  function stepDeck(deck, t) {
    if (!deck) return;
    const { lifts } = deck, actors = deck.actors || [];
    const dt = Math.max(0, Math.min(0.5, t - (deck.lastT ?? t)));
    deck.lastT = t;
    // Flush while anything is on it, and for a moment after.
    const FLUSH = 1.4;
    const busy = actors.length > 0 || deck.hold || t < (deck.flushTo ?? -Infinity);
    deck.flush = clamp((deck.flush ?? 0) + (busy ? dt / FLUSH : -dt / FLUSH), 0, 1);
    for (const l of lifts) l.at = null;
    // The next one is fetched as soon as the lift is hers: when the one going is off it and clear.
    const next = deck.next;
    if (next && t >= next.from) {
      deck.next = null;
      if (t < next.by) begin(deck, next.role, next.load, { r0: next.from }).until = next.by + 8;
    }
    for (const a of actors.slice()) {
      if (a.done) continue;
      if (a.plan === 'trap') stepTrap(deck, a, t, dt);
      else {
        // Ranged for an order that never came: she is struck below again.
        if (a.t0 === null && a.off === undefined && t > a.until) sendBelow(a, t);
        a.step(deck, a, t, dt);
      }
    }
    if (actors.some((a) => a.done)) {
      deck.actors = actors.filter((a) => !a.done);
      if (!deck.actors.length) deck.flushTo = t + 2;
    }
    const PERIOD = 42;
    for (const l of lifts) {
      if (l.at !== null) { l.group.position.y = l.at; continue; }
      let u = ((t / PERIOD) + l.phase) % 1;
      if (u < 0) u += 1;
      let k = 0;
      if (u < 0.36) k = 0;
      else if (u < 0.48) k = (u - 0.36) / 0.12;
      else if (u < 0.86) k = 1;
      else k = 1 - (u - 0.86) / 0.14;
      const idle = l.top - l.drop * ease(k);
      l.group.position.y = idle + (l.top - idle) * ease(deck.flush);
    }
  }
  /** One fetched up for an order that is not coming: back down with the lift she is on. */
  function sendBelow(a, t) {
    a.off = t;
    a.offW = Math.min(a.H.rise, a.H.start + Math.max(0, t - a.r0));
  }
  /** An aeroplane begun on her way off, for an order already given (`t0`) or one to come (`r0`). */
  function begin(deck, role, load, { t0 = null, r0 = null, dur = DECK_RUN, more = null } = {}) {
    const m = spare(deck);
    m.pick(role, more ? null : kitLoadFor(KINDS[role] || KINDS.torpedo, role, load));
    if (more) {
      // One of a deckload, off the deck she is ranged on (hornet.js).
      const a = { plan: 'launch', step: stepLaunch, m, role: m.role, load: m.load, lift: null, t0, r0, until: Infinity, ...more };
      a.flown = a.pr.rows.length * a.pr.dt;
      a.endPose = endPoseOf(a.kind, a.spot, a.lane);
      if (t0 !== null) a.clock = timetable(a.H, a.flown, dur);
      m.group.visible = true;
      if (m.gear) m.gear(0);
      deck.actors.push(a);
      return a;
    }
    const work = WORKS[m.role] || WORKS.torpedo, kind = work.kind, H = drillFor(deck, m.role), pr = profileFor(kind, work.spot);
    const lift = deck.lifts[work.lift];
    const a = {
      plan: 'launch', step: stepLaunch, m, role: m.role, load: m.load, kind, H, pr, spot: work.spot, lane: 0, lift: work.lift, t0, r0,
      flown: pr.rows.length * pr.dt, endPose: endPoseOf(kind, work.spot), until: Infinity,
      liftFrom: clamp((lift.top - lift.group.position.y) / lift.drop, 0, 1),
    };
    if (t0 !== null) a.clock = timetable(a.H, a.flown, dur);
    m.group.visible = true;
    below(deck, m.group, workFor(deck, m.role));
    setWings(m, 0);
    if (m.gear) m.gear(0);
    deck.actors.push(a);
    return a;
  }
  /** What a deck is told of the aeroplane after the one just ordered: when her lift will be free, and what she is. */
  function comingNext(deck, a, nx) {
    deck.next = null;
    if (!nx || !nx.r) return;
    const role = WORKS[nx.r] ? nx.r : nx.r === 'level' && WORKS.dive ? 'dive' : 'torpedo';
    const l = LIFTS[WORKS[role].lift], pr = a.pr;
    let free = 0;
    // Hers starts her run abaft that lift: not until she has gone over it.
    if (a.spot < l.z + l.hd + 8) { while (free < a.flown - 0.1 && a.spot + rowAt(pr, free, ROW)[0] < l.z + l.hd + 8) free += 0.1; }
    else free = -1.6;
    const from = a.t0 + a.clock.before + free / Math.max(1, a.flown / (a.clock.dur - a.clock.before));
    const by = a.t0 + a.clock.dur;
    if (by - from > 1) deck.next = { role, load: nx.ld || null, from, by: by + 1 };
  }

  // ------------------------------------------------------------- build ----
  const STATIC = [
    ['hullModel', hullModel], ['runway', runway], ['deckMarks', deckMarks], ['liftWells', liftWells],
    ['hangar', hangar], ['armour', armour], ['airGroup', airGroup], ['screws', screws],
  ];
  function build() {
    const g = new THREE.Group();
    for (const [, b] of STATIC) b(g);
    // `dress(g, { M })`: fittings of her own laid on the model (the Sōryū's
    // island), merged with the rest of her.
    if (dress) dress(g, { M });
    // `insideInset: [[z0, z1, metres]]`: her insides drawn that much further
    // in from her side over that run of her, where what her plating is
    // measured off reaches outside it (the Illustrious's anchors, hung at her
    // bow, made her measured breadth there theirs, and her bulkheads stood
    // out through her plating by up to 0.9 m).
    const inset = insideInset;
    const insideShell = inset.length ? (t, y) => {
      const z = zAt(t);
      const d = Math.max(0, ...inset.filter(([a, b]) => z >= a && z <= b).map(([, , m]) => m));
      return Math.max(0, shellAt(t, y) - d);
    } : shellAt;
    buildInterior(g, { loa: LOA, shellAt: insideShell, keelY: (t) => keelY(t) + 0.15, sheer: (t) => insideTop(zAt(t)), zAt, hollow: true });
    const lifts = elevators(g);
    const plane = deckAircraft(g);
    mergeStatic(g, bySection(LOA));
    cards(g);
    const turrets = mainBattery(g);
    mountings(g);
    mergeMoving(g);
    g.userData.classId = id;
    if (D.BRAND) g.userData.brand = D.BRAND;
    // `lift: false`: her paint is the shade it is meant to be (see krissShip.js).
    if (lift === false) g.userData.paintMean = 1;
    else if (typeof lift === 'number') g.userData.paintMean = lift;
    const deck = {
      lifts, plane, machines: [plane], actors: [], gone: [], next: null, current: null, launchAt: null, landAt: null,
      stowed: true, owner: g, flush: 0, lastT: 0, airborne: false, pending: [], flightId: 0,
    };
    plane.engine = {};
    deck.profiles = {};
    deck.endPoses = {};
    for (const role of Object.keys(KINDS)) {
      deck.profiles[role] = profileFor(KINDS[role], spotOf(role));
      deck.endPoses[role] = endPoseOf(KINDS[role], spotOf(role));
    }
    deck.profile = deck.profiles.torpedo;
    deck.endPose = deck.endPoses.torpedo;
    // For the Hornet, whose deckload goes off the same deck its own way (hornet.js).
    deck.begin = (role, load, o) => begin(deck, role, load, o);
    deck.profileFor = profileFor;
    deck.strike = (a) => putBelow(deck, a);
    g.userData.deck = deck;
    g.userData.deckPlane = plane.group;
    g.userData.landingSpot = [0, deckAt(landZ()) + ON, landZ()];
    g.userData.step = (t) => stepDeck(deck, t);
    // Worked on the battle's own clock, like the catapults and the jets: each goes off the bow when
    // the picture has got to the moment the simulation has her in the air (see the game's deckClock).
    g.userData.simClock = true;
    /** The order come for one ranged and waiting for it: on from wherever she has got to. */
    deck.called = (a, t, dur) => {
      a.clock = timetable(a.H, a.flown, dur, Math.min(a.H.wait, a.H.start + Math.max(0, t - a.r0)));
      a.t0 = t;
    };
    /** The deck's word for what it is doing now: `a`, just ordered. */
    deck.order = (a, t, dur) => {
      // One with more of her run left than a late picture accounts for was given up on.
      for (const q of deck.actors) if (q !== a && !q.done && q.plan === 'launch' && (q.t0 === null ? q.off === undefined : q.t0 + q.clock.dur > t + 1.2)) putBelow(deck, q);
      deck.actors = deck.actors.filter((q) => !q.done);
      deck.current = a;
      deck.plane = a.m;
      deck.launchAt = t; deck.landAt = null; deck.stowed = false; deck.airborne = false; deck.dur = dur;
      deck.profile = a.pr;
      deck.endPose = a.endPose;
      a.m.group.visible = true;
    };
    // `given` is the moment on the battle's clock the order was given, and `nx` the one that will
    // follow her, if there is one: she is fetched up while this one goes.
    g.userData.launch = (t, role, dur = DECK_RUN, kind = null, index = null, load = null, side = null, given = undefined, nx = null) => {
      if (Number.isFinite(given)) t = given;
      // The one ranged for this order, if it is the one that was expected.
      let a = deck.actors.find((q) => q.t0 === null && q.off === undefined && !q.done && q.lift != null);
      const want = kitLoadFor(KINDS[role] || KINDS.torpedo, role, load);
      if (a && (a.role !== (KINDS[role] ? role : a.role) || (want && a.load !== want))) { putBelow(deck, a); a = null; }
      if (a) {
        deck.called(a, t, dur);
      } else a = begin(deck, role, load, { t0: t, dur });
      deck.order(a, t, dur);
      comingNext(deck, a, nx);
    };
    g.userData.recover = (t = deck.lastT ?? 0, role = null) => {
      deck.next = null;
      for (const q of deck.actors) if (q.t0 === null && q.off === undefined && q.lift != null) sendBelow(q, t);
      const m = spare(deck);
      if (role) m.pick(role);
      const a = { plan: 'trap', m, role: WORKS[m.role] ? m.role : 'torpedo', t0: t };
      deck.actors.push(a);
      deck.current = a;
      deck.plane = m;
      deck.landAt = t; deck.launchAt = null; deck.stowed = false; deck.airborne = false;
      if (m.gear) m.gear(0);
      m.group.visible = true;
    };
    // Told the deck is done with what it was on. Each of hers has her own clock and goes on to the
    // end of what she is doing: struck below here, one still on her run vanished off the deck.
    g.userData.stow = () => {
      deck.current = null;
      deck.airborne = false; deck.launchAt = null; deck.landAt = null; deck.stowed = true;
    };
    // The simulation has her in the air and the picture still has her on the deck: the first of
    // those still going is put off the bow now, and the game hands her on from there.
    g.userData.forceOff = () => {
      const a = deck.actors.find((q) => q.plan === 'launch' && q.t0 !== null && !q.done);
      if (!a) return false;
      gone(deck, a, deck.lastT ?? a.t0);
      putBelow(deck, a);
      deck.actors = deck.actors.filter((q) => !q.done);
      return true;
    };
    plane.group.visible = false;
    below(deck, plane.group, workFor(deck, 'torpedo'));
    dressShip(g);
    return {
      group: g, turrets, lifts, deckPlane: plane.group,
      length: LOA, beam: BEAM, deckY: HANGAR, flightDeckY: FD,
      secMounts: g.userData.secMounts || [], aaMounts: g.userData.aaMounts || [], torpMounts: [],
    };
  }
  function parts() {
    const out = [];
    for (const [name, b] of [...STATIC, ['mainBattery', mainBattery], ['mountings', mountings]]) {
      const g = new THREE.Group();
      b(g);
      g.updateMatrixWorld(true);
      g.traverse((o) => {
        if (!o.isMesh || !o.geometry) return;
        let moving = false;
        for (let n = o; n; n = n.parent) if (n.userData && n.userData.dynamic) { moving = true; break; }
        o.geometry.computeBoundingBox();
        const lb = o.geometry.boundingBox;
        const bb = lb.clone().applyMatrix4(o.matrixWorld);
        out.push({ from: name, min: [bb.min.x, bb.min.y, bb.min.z], max: [bb.max.x, bb.max.y, bb.max.z], size: [lb.max.x - lb.min.x, lb.max.y - lb.min.y, lb.max.z - lb.min.z], moving });
      });
    }
    return out;
  }
  return {
    CLS, LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, LIFT_DROP, zAt, keelY, shellAt, fdY, surfaceY: surface.surfaceY, seatY: surface.seatY,
    LINES: { loa: LOA, sheer: () => HANGAR, keelY, shellAt, zAt }, MOUNT_SEATS: D.MOUNTS, ISLAND: D.ISLAND,
    hangarSpots, stepDeck, build, parts, landZ, WORKS,
  };
}

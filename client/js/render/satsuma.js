// donotredo: the Shikishima is finished and checked (no holes, no misshapes,
// nothing extra). Leave her model and this file as they are when the ships
// are redone before release.
//
// IJN Shikishima (the class `satsuma`, first built as the Satsuma): the
// "super Yamato", on the Yamato's own model drawn bigger.
//
// The Design A-150 that was to follow the Yamatos was never built, and what
// is known of her is guesswork: around 90,000 tonnes at deep load against the
// Yamato's 72,000, on a hull of the Yamato's own form, with six 51 cm guns in
// three twin turrets. So the Satsuma is the Yamato's model -- "Yamato" by
// vvmilleriii (https://skfb.ly/pzJ8Q), under Creative Commons Attribution 4.0
// -- grown alike in every direction, keeping her lines exactly: a hull a
// quarter again as heavy, at the same block and the same proportions, is the
// cube root of 1.25 (about 1.076) bigger each way. That makes her
//
//   283 m over all  (Yamato 263 m)
//    41.9 m beam    (Yamato 38.9 m)
//    11.2 m draught (Yamato 10.4 m)
//
// She is cut from the model at that size by build/prepare-satsuma-hull.mjs
// (satsumaHull.data.js: her lines, decks, armour and where every mounting
// stands), and drawn as the model draws itself -- the Yamato's skin, every
// face of it with its own pictures, grown (see skin.js). Her 15.5 cm triples
// are the Yamato's; her light battery is the Shikishima's, on the Yamato's
// seats (see below).
// Her main battery is the owner's 51 cm twin turret, every face of the model
// as it came (shikishimaGun.data.js, see build/prepare-shikishima-gun.mjs and
// packedModel.js), on the Yamato's three barbettes.
import * as THREE from '../../../vendor/three.module.js';
import * as D from './satsumaHull.data.js';
import * as GUN51 from './shikishimaGun.data.js';
import { krissShip } from './krissShip.js';
import { packedModel } from './packedModel.js';
import { yamatoSkin } from './yamato.js';
import { arm } from './mounts.js';
import { lightMounts } from '../../../shared/sim.js';
import { MOGAMI_SEC } from './mogamiSec.data.js';
import { decodePiece } from './sculpt.js';
import { gunPiece as yukikazeGun } from './yukikazeHull.js';

/** How much bigger than the Yamato she is drawn, every way. */
export const SATSUMA_SCALE = 283 / 263;

// Her skin: the Yamato's own model grown (see the factory below for the
// Satsuma's, her own).
const SKIN = yamatoSkin({ scale: SATSUMA_SCALE });
const GUN = packedModel(GUN51);
const G = GUN51.GUN;

/** Her three 51 cm twins, each on its barbette, trained and laid as the Yamato's are. */
function mainBattery(g, ctx) {
  const seats = ctx.MOUNT_SEATS.main;
  return ctx.CLS.turrets.map((t) => {
    let s = seats[0], bd = Infinity;
    for (const q of seats) { const d = Math.hypot(q.x - t.x, q.z - t.z); if (d < bd) { bd = d; s = q; } }
    if (bd > 0.8) throw new Error(`the Satsuma has a turret at ${t.x}, ${t.z} her model does not`);
    const m = new THREE.Group();
    m.position.set(s.x, s.y, s.z);
    m.rotation.y = ctx.stowed(t);
    m.userData.rest = 0;
    m.userData.dynamic = true;
    m.userData.mounting = true;
    m.userData.trainRate = ctx.CLS.gun.traverse;
    m.userData.name = t.name;
    // Drawn as its model draws it, after the welds (see dressSkin): its
    // gunhouse on it, its barrels and their housings on its cradle, the
    // ports they leave when raised closed in steel.
    m.userData.skin = GUN;
    m.userData.skinKey = 'main';
    const cradle = new THREE.Group();
    cradle.position.set(...G.trunnion);
    cradle.rotation.x = -G.pitch;
    m.add(cradle);
    arm(m, cradle, G.muzzles);
    g.add(m);
    return m;
  });
}

// ---------------------------------------------------- her light battery --
// The Shikishima's, on the Yamato's seats:
//
//   * her twelve 100 mm/65 twins, six a side: three on the barbettes the
//     Yamato's shielded 12.7 cm stood on, each in a destroyer's gunhouse --
//     the owner's sculpt of the Yukikaze's (see yukikazeHull.js), its guns on
//     their own cradle -- and three over them in the tubs, open-backed
//     twins with no gunhouse: the Mogami's, the same gun as her model draws
//     it (mogamiSec.data.js);
//   * her fourteen 40 mm twins, each in the Yamato's own shielded pod (her
//     model's 25 mm triple's), the three 25 mm barrels of it taken out and
//     two 40 mm put through it in their place, on a cradle that elevates --
//     not the five a side out at her deck edge abreast the 100 mm, which
//     the Shikishima has not;
//   * her open 25 mm triples, the Yamato's, as her model draws them, and six
//     more of them on the roofs of her 51 cm turrets.
const stowedOf = (spec) => (spec.rest === undefined ? spec.angle : spec.rest);

// Her 100 mm are drawn in the Yamato's own plating, as the rest of her is:
// the weathered, rust-streaked steel of her model's 12.7 cm gunhouse (its
// picture), laid on each face of them from the plain run of plating along
// the middle of that picture, at the scale it lies on her own mountings.
// Their sculpts' own shading (their ports, their seams) is kept, as a
// darkening of it, and nothing of their lighter paint.
const PLATE = { u0: 0.13, u1: 0.57, v0: 0.566, v1: 0.632, perMetre: 0.05 };
const plated = new Map();
function inPlating(geo) {
  if (plated.has(geo)) return plated.get(geo);
  const src = geo.index ? geo.toNonIndexed() : geo.clone();
  const p = src.attributes.position, n = p.count;
  const uv = new Float32Array(n * 2);
  const W = PLATE.u1 - PLATE.u0, H = PLATE.v1 - PLATE.v0, D = PLATE.perMetre;
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), e1 = new THREE.Vector3(), e2 = new THREE.Vector3();
  for (let t = 0; t < n; t += 3) {
    a.fromBufferAttribute(p, t); b.fromBufferAttribute(p, t + 1); c.fromBufferAttribute(p, t + 2);
    e1.subVectors(b, a); e2.subVectors(c, a); e1.cross(e2);
    const nx = Math.abs(e1.x), ny = Math.abs(e1.y), nz = Math.abs(e1.z);
    const ax = ny >= nx && ny >= nz ? 1 : nx >= nz ? 0 : 2;
    const pick = (v) => (ax === 1 ? [v.x, v.z] : ax === 0 ? [v.z, v.y] : [v.x, v.y]);
    const q = [pick(a), pick(b), pick(c)];
    // The whole face from one place in the run, so none is torn across it.
    const cu = (q[0][0] + q[1][0] + q[2][0]) / 3 * D, cv = (q[0][1] + q[1][1] + q[2][1]) / 3 * D;
    const su = Math.floor(cu / W) * W, sv = Math.floor(cv / H) * H;
    for (let k = 0; k < 3; k++) {
      uv[(t + k) * 2] = PLATE.u0 + q[k][0] * D - su;
      uv[(t + k) * 2 + 1] = PLATE.v0 + q[k][1] * D - sv;
    }
  }
  src.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  // Its shading against its commonest shade: the paint gone, the shadow kept.
  const col = src.attributes.color;
  if (col) {
    const lum = new Float32Array(col.count);
    for (let i = 0; i < col.count; i++) lum[i] = Math.max(col.getX(i), col.getY(i), col.getZ(i));
    const sorted = Float32Array.from(lum).sort();
    const base = sorted[Math.floor(sorted.length * 0.7)] || 1;
    for (let i = 0; i < col.count; i++) {
      const k = Math.min(1, lum[i] / base);
      col.setXYZ(i, k, k, k);
    }
  }
  plated.set(geo, src);
  return src;
}

/**
 * The 100 mm/65's own barrels: 6.73 m long and slim. Both sculpts are the older
 * 12.7 cm's, so from `from` ahead of the trunnions each is drawn out to `to`
 * and drawn in to `thin` of its thickness about its bore.
 */
function slimBarrels(geo, muzzles, { from, to, thin }) {
  const out = geo.clone(), p = out.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const z = p.getZ(i);
    if (z <= from) continue;
    const m = muzzles.reduce((a, b) => (Math.abs(b[0] - p.getX(i)) < Math.abs(a[0] - p.getX(i)) ? b : a));
    const dx = p.getX(i) - m[0], dy = p.getY(i) - m[1];
    const k = 1 - (1 - thin) * Math.min(1, (z - from) / 0.5);
    p.setXYZ(i, m[0] + dx * k, m[1] + dy * k, from + (z - from) * ((to - from) / (m[2] - from)));
  }
  return { guns: out, muzzles: muzzles.map(([x, y]) => [x, y, to]) };
}

/**
 * A super Yamato as the Shikishima is built: her 51 cm twins, her 100 mm,
 * her 40 mm in the Yamato's pods and the 25 mm on her turret roofs, each on
 * the seat her cut finds for it -- off her hull data `data` and her model's
 * skin `skin`, with her armour `armour` (see krissShip.js). The Shikishima's
 * is built below; the Satsuma's, lengthened aft for a fourth turret, in
 * satsuma2.js.
 */
export function shikishimaShip({ id, data, skin: SKIN, armour, trueSize }) {
  let plateMat = null;
  function plating() {
    if (!plateMat) {
      // The 12.7 cm gunhouse's own material, its picture put on it as it
      // comes in (see skin.js), followed here.
      const from = SKIN.meshes('ha#0')[0].material;
      plateMat = from.clone();
      plateMat.vertexColors = true;
      plateMat.side = THREE.DoubleSide;
      plateMat.userData = { ...from.userData };
      const follow = () => {
        if (plateMat.map !== from.map || plateMat.normalMap !== from.normalMap) {
          plateMat.map = from.map; plateMat.normalMap = from.normalMap;
          plateMat.normalScale.copy(from.normalScale);
          plateMat.color.copy(from.color);
          plateMat.needsUpdate = true;
        }
      };
      plateMat.userData.follow = follow;
      follow();
    }
    return plateMat;
  }
  const platedMesh = (geo) => {
    const m = new THREE.Mesh(inPlating(geo), plating());
    m.onBeforeRender = plateMat.userData.follow;
    return m;
  };

  let destroyerTwin = null;
  function lowerPiece() {
    if (!destroyerTwin) {
      const p = yukikazeGun('twin');
      const muzzles = p.muzzles.map((m) => (Array.isArray(m) ? m : [m.x, m.y, m.z]));
      destroyerTwin = { ...p, ...slimBarrels(p.guns, muzzles, { from: 0.9, to: 4.6, thin: 0.8 }) };
    }
    return destroyerTwin;
  }
  /** A 100 mm twin in its gunhouse, on the seat of the 12.7 cm it stands in place of. */
  function hundred(g, seat, spec, M) {
    const piece = lowerPiece();
    const m = new THREE.Group();
    m.position.set(seat.x, seat.y, seat.z);
    m.rotation.y = stowedOf(spec);
    m.add(platedMesh(piece.house));
    const cradle = new THREE.Group();
    cradle.position.set(...piece.trunnion);
    cradle.add(platedMesh(piece.guns));
    m.add(cradle);
    arm(m, cradle, piece.muzzles);
    g.add(m);
    return m;
  }

  // The Mogami's 100 mm twin, as the owner's model of her draws it (the same
  // gun, mogamiSec.data.js): open at the back, its shield over the breeches.
  let mogamiTwin = null;
  function mogamiPiece() {
    if (!mogamiTwin) {
      const p = MOGAMI_SEC;
      // Drawn in the Yamato's plating, as the 100 mm beside it are (see inPlating).
      mogamiTwin = { house: decodePiece(p.house), trunnion: p.trunnion, pitch: p.pitch,
        ...slimBarrels(decodePiece(p.guns), p.muzzles, { from: 0.9, to: 5.1, thin: 0.68 }) };
    }
    return mogamiTwin;
  }
  /** One of her upper 100 mm, the Mogami's, in the tub the Yamato's open 12.7 cm stood in. */
  function upperHundred(g, seat, spec) {
    const piece = mogamiPiece();
    const m = new THREE.Group();
    m.position.set(seat.x, seat.y, seat.z);
    m.rotation.y = stowedOf(spec);
    m.add(platedMesh(piece.house));
    const cradle = new THREE.Group();
    cradle.position.set(...piece.trunnion);
    cradle.rotation.x = -piece.pitch;
    cradle.add(platedMesh(piece.guns));
    m.add(cradle);
    arm(m, cradle, piece.muzzles);
    g.add(m);
    return m;
  }

  // The pod as her model draws it, without its 25 mm: every face of it but
  // those of the three barrels standing out of its face over its slots.
  const BARRELS = (x, y, z) => y > 1.2 && z > 0.9 && Math.abs(x) < 0.6;
  const stripped = new Map();
  function podOnly(geo) {
    if (stripped.has(geo)) return stripped.get(geo);
    const p = geo.attributes.position, ix = geo.index;
    const keep = [];
    for (let t = 0; t < ix.count; t += 3) {
      let x = 0, y = 0, z = 0;
      for (let k = 0; k < 3; k++) { const v = ix.getX(t + k); x += p.getX(v) / 3; y += p.getY(v) / 3; z += p.getZ(v) / 3; }
      if (!BARRELS(x, y, z)) keep.push(ix.getX(t), ix.getX(t + 1), ix.getX(t + 2));
    }
    const out = geo.clone();
    out.setIndex(keep);
    stripped.set(geo, out);
    return out;
  }
  const POD = {
    get scale() { return SKIN.scale; },
    frame: (key) => SKIN.frame(key),
    has: (key) => SKIN.has(key),
    meshes: (key) => SKIN.meshes(key).map((m) => { m.geometry = podOnly(m.geometry); return m; }),
    ready: () => SKIN.ready(),
  };

  // A 40 mm/60 barrel, turned: its jacket, the recoil spring over its breech
  // end, and the cone of its flash hider; its bore dark. Along +z from its
  // breech, 2.4 m to its muzzle.
  const BORE = 2.4;
  let barrelGeo = null;
  function barrel() {
    if (barrelGeo) return barrelGeo;
    const prof = [[0, -0.55], [0.11, -0.55], [0.11, -0.05], [0.085, -0.05], [0.085, 0.55], [0.07, 0.6], [0.058, 0.65],
      [0.05, BORE - 0.42], [0.055, BORE - 0.4], [0.098, BORE - 0.03], [0.1, BORE], [0.022, BORE], [0.022, BORE - 0.3], [0, BORE - 0.3]];
    const geo = new THREE.LatheGeometry(prof.map(([r, z]) => new THREE.Vector2(r, z)), 20);
    geo.rotateX(Math.PI / 2);
    geo.computeVertexNormals();
    barrelGeo = geo;
    return geo;
  }
  const POD_TRUNNION = [0, 1.32, 0.42];
  const POD_GUNS = [-0.24, 0.24];
  /** A 40 mm twin in the Yamato's pod, on the seat of the 25 mm triple it stands in place of. */
  function forty(g, seat, spec, M) {
    const m = new THREE.Group();
    m.position.set(seat.x, seat.y, seat.z);
    m.rotation.y = stowedOf(spec);
    m.userData.skin = POD;
    m.userData.skinKey = `aa3#${seat.ix}`;
    const cradle = new THREE.Group();
    cradle.position.set(...POD_TRUNNION);
    for (const x of POD_GUNS) {
      const b = new THREE.Mesh(barrel(), M.gun);
      b.position.x = x;
      cradle.add(b);
      // Its breech and the slide it recoils in, inside the pod.
      const slide = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.26, 0.9), M.gunDark);
      slide.position.set(x, 0, -0.25);
      cradle.add(slide);
    }
    m.add(cradle);
    arm(m, cradle, POD_GUNS.map((x) => [x, 0, BORE]));
    g.add(m);
    return m;
  }

  // A 25 mm triple on a 51 cm turret's roof, in one of the two railed
  // platforms on the back of it: the Yamato's own open triple, as her model
  // draws it, riding round with the turret -- the scene puts it where its spot
  // on the roof has trained to each frame (see `ride` in scene.js) and lays it
  // in her frame like every other.
  const ROOF_FLOOR = 4.08;
  function roof(g, spec, ctx) {
    const carrier = (g.userData.turrets || []).find((t) => t.userData.name === spec.turret);
    let base;
    if (carrier) base = carrier.position;
    else {
      // Built on its own (her parts, for the tests): on the turret's seat.
      const t = ctx.CLS.turrets.find((q) => q.name === spec.turret);
      base = ctx.MOUNT_SEATS.main.reduce((a, q) => (Math.hypot(q.x - t.x, q.z - t.z) < Math.hypot(a.x - t.x, a.z - t.z) ? q : a));
    }
    const r = carrier ? carrier.rotation.y : ctx.stowed(ctx.CLS.turrets.find((q) => q.name === spec.turret));
    const [lx, lz] = spec.roof, c = Math.cos(r), sn = Math.sin(r);
    const a = ctx.sculpted(g, 'aa2', base.x + lx * c + lz * sn, base.y + ROOF_FLOOR, base.z - lx * sn + lz * c, stowedOf(spec), 2.4, undefined, 0);
    if (carrier) a.userData.ride = { turret: carrier, x: lx, y: ROOF_FLOOR, z: lz };
    return a;
  }

  // The drums her model stands the pods it does not keep on, out at her deck
  // edge abreast the 100 mm (see ships.js): taken out of her hull's skin,
  // every face of them over her deck there, so the deck is clear, and the
  // sponsons they stood out over her side on, so her side is clean.
  const DRUM = { r: 2.18, over: 8.6, under: 6 };
  function clearDrums(g, ctx) {
    const kept = lightMounts(ctx.CLS).filter((m) => !m.turret);
    const gone = (ctx.MOUNT_SEATS.aa3 || []).filter((q) => !kept.some((m) => Math.hypot(m.x - q.x, m.z - q.z) < 0.8));
    if (!gone.length) return;
    // Her side abreast each, off her plating clear of them all.
    const hullMeshes = [];
    g.traverse((o) => { if (o.isMesh && o.name === 'skin:hull') hullMeshes.push(o); });
    const sides = gone.map((q) => {
      let w = 0;
      for (const o of hullMeshes) {
        const p = o.geometry.attributes.position;
        for (let v = 0; v < p.count; v++) {
          const x = p.getX(v), y = p.getY(v), z = p.getZ(v);
          if (Math.sign(x) !== Math.sign(q.x) || y < 5 || y > DRUM.over || Math.abs(z - q.z) > 8) continue;
          if (gone.some((r) => Math.hypot(x - r.x, z - r.z) < DRUM.r + 0.8)) continue;
          w = Math.max(w, Math.abs(x));
        }
      }
      return w || Math.abs(q.x) + 1.22;
    });
    for (const o of hullMeshes) {
      const p = o.geometry.attributes.position, ix = o.geometry.index;
      const keep = [];
      let cut = 0;
      for (let t = 0; t < ix.count; t += 3) {
        let x = 0, y = 0, z = 0;
        for (let k = 0; k < 3; k++) { const v = ix.getX(t + k); x += p.getX(v) / 3; y += p.getY(v) / 3; z += p.getZ(v) / 3; }
        if (y > DRUM.over && gone.some((q) => Math.hypot(x - q.x, z - q.z) < DRUM.r)) { cut++; continue; }
        // And the sponson under it: every face of it out past her side.
        if (y > DRUM.under && gone.some((q, i) => Math.hypot(x - q.x, z - q.z) < DRUM.r + 0.6
          && [0, 1, 2].some((k) => Math.abs(p.getX(ix.getX(t + k))) > sides[i] + 0.05))) { cut++; continue; }
        keep.push(ix.getX(t), ix.getX(t + 1), ix.getX(t + 2));
      }
      if (cut) o.geometry.setIndex(keep);
    }
    // Her deck's picture has the drum's foot painted in it there (see below).
    const decks = [];
    g.traverse((o) => { if (o.isMesh && o.name === 'skin:hull') decks.push(o); });
    if (!decks.length) return;
    // Her deck's faces out there, binned by the metre: the highest under a
    // point is the deck at it, with its picture's coordinates there.
    const CELL = 1, bins = new Map();
    const reach = Math.max(...gone.map((q) => Math.abs(q.z))) + 70;
    for (const o of decks) {
      const p = o.geometry.attributes.position, t = o.geometry.attributes.uv, ix = o.geometry.index;
      if (!t) continue;
      for (let f = 0; f < ix.count; f += 3) {
        const v = [ix.getX(f), ix.getX(f + 1), ix.getX(f + 2)];
        const P = v.map((i) => [p.getX(i), p.getY(i), p.getZ(i)]);
        if (Math.min(...P.map((a) => Math.abs(a[0]))) < 13 || Math.abs(P[0][2]) > reach) continue;
        const ux = P[1][0] - P[0][0], uz = P[1][2] - P[0][2], wx = P[2][0] - P[0][0], wz = P[2][2] - P[0][2];
        const area = ux * wz - uz * wx;
        if (Math.abs(area) < 1e-6) continue;
        // Facing up, near enough.
        const uy = P[1][1] - P[0][1], wy = P[2][1] - P[0][1];
        const nx = uy * wz - uz * wy, ny = uz * wx - ux * wz, nz = ux * wy - uy * wx;
        if (Math.abs(ny) < 0.9 * Math.hypot(nx, ny, nz)) continue;
        const tri = { P, T: v.map((i) => [t.getX(i), t.getY(i)]), area, mesh: o };
        const x0 = Math.floor(Math.min(P[0][0], P[1][0], P[2][0]) / CELL), x1 = Math.floor(Math.max(P[0][0], P[1][0], P[2][0]) / CELL);
        const z0 = Math.floor(Math.min(P[0][2], P[1][2], P[2][2]) / CELL), z1 = Math.floor(Math.max(P[0][2], P[1][2], P[2][2]) / CELL);
        for (let i = x0; i <= x1; i++) for (let j = z0; j <= z1; j++) {
          const k = `${i},${j}`;
          if (!bins.has(k)) bins.set(k, []);
          bins.get(k).push(tri);
        }
      }
    }
    const deckHit = (x, z) => {
      let best = null;
      for (const tr of bins.get(`${Math.floor(x / CELL)},${Math.floor(z / CELL)}`) || []) {
        const [a, b, c] = tr.P;
        const l1 = ((b[0] - x) * (c[2] - z) - (b[2] - z) * (c[0] - x)) / tr.area;
        const l2 = ((c[0] - x) * (a[2] - z) - (c[2] - z) * (a[0] - x)) / tr.area;
        const l3 = 1 - l1 - l2;
        if (l1 < -1e-6 || l2 < -1e-6 || l3 < -1e-6) continue;
        const y = l1 * a[1] + l2 * b[1] + l3 * c[1];
        if (best && best.y >= y) continue;
        best = { y, u: l1 * tr.T[0][0] + l2 * tr.T[1][0] + l3 * tr.T[2][0], v: l1 * tr.T[0][1] + l2 * tr.T[1][1] + l3 * tr.T[2][1], mesh: tr.mesh };
      }
      return best;
    };
    // Where, along her from a spot, at the same breadth, the deck is clear
    // and level with it: the nearest the whole disc can be lifted off.
    const SHIFTS = [];
    for (let dz = 6; dz <= 70; dz += 1) SHIFTS.push([0, dz], [0, -dz]);
    const seats = Object.values(ctx.MOUNT_SEATS).flat().filter((q) => q && q.x !== undefined);
    const clear = (x, z) => !seats.some((q) => Math.hypot(x - q.x, z - q.z) < 3.4);
    // Each spot, painted over in her deck's picture itself with the planking
    // the nearest clear, level deck along her at the same breadth carries,
    // its edge blended into what is round it: no more of her drawn over it,
    // so nothing to show at an edge or through her bulwark.
    const R = DRUM.r + 0.7, FEATHER = 0.6, STEP = 0.05;
    const repaints = new Map();
    for (const q of gone) {
      const at = deckHit(q.x, q.z);
      if (!at || repainted.has(at.mesh.material)) continue;
      const level = (h) => h && Math.abs(h.y - at.y) < 0.15;
      let dz = null;
      for (const [, d] of SHIFTS) {
        let ok = true, miss = 0, n = 0;
        for (let x = -R - FEATHER; x <= R + FEATHER && ok; x += 0.5) {
          for (let z = -R - FEATHER; z <= R + FEATHER; z += 0.5) {
            if (Math.hypot(x, z) > R + FEATHER) continue;
            if (!clear(q.x + x, q.z + z + d)) { ok = false; break; }
            if (!level(deckHit(q.x + x, q.z + z))) continue;
            n++;
            if (!level(deckHit(q.x + x, q.z + z + d))) miss++;
          }
        }
        if (ok && miss <= n * 0.03) { dz = d; break; }
      }
      if (dz === null) continue;
      const mat = at.mesh.material;
      if (!repaints.has(mat)) repaints.set(mat, []);
      const list = repaints.get(mat);
      for (let x = -R - FEATHER; x <= R + FEATHER; x += STEP) {
        for (let z = -R - FEATHER; z <= R + FEATHER; z += STEP) {
          const r = Math.hypot(x, z);
          if (r > R + FEATHER) continue;
          const to = deckHit(q.x + x, q.z + z), from = deckHit(q.x + x, q.z + z + dz);
          if (!level(to) || !level(from) || to.mesh.material !== mat || from.mesh.material !== mat) continue;
          list.push(to.u, to.v, from.u, from.v, r <= R ? 1 : 1 - (r - R) / FEATHER);
        }
      }
    }
    for (const [mat, list] of repaints) repaint(mat, list);
  }

  // Her deck's pictures, painted over where the spots were (see clearDrums):
  // her own copy of each (the Yamato's skin is not the Satsuma's), done once,
  // when it has come in.
  const repainted = new Set();
  function repaint(mat, list) {
    if (repainted.has(mat) || typeof document === 'undefined') return;
    repainted.add(mat);
    SKIN.ready().then(() => {
      const tex = mat.map, img = tex && tex.image;
      if (!img || !img.width) return;
      const W = img.width, H = img.height;
      const cv = document.createElement('canvas');
      cv.width = W; cv.height = H;
      const c2 = cv.getContext('2d');
      c2.drawImage(img, 0, 0);
      const data = c2.getImageData(0, 0, W, H);
      const was = new Uint8ClampedArray(data.data);
      const px = (u, n) => Math.min(n - 1, Math.floor((u - Math.floor(u)) * n));
      const done = new Float32Array(W * H);
      for (let i = 0; i < list.length; i += 5) {
        const d = px(list[i + 1], H) * W + px(list[i], W);
        const w = list[i + 4];
        if (w <= done[d]) continue;
        done[d] = w;
        const s = px(list[i + 3], H) * W + px(list[i + 2], W);
        for (let k = 0; k < 3; k++) data.data[d * 4 + k] = was[d * 4 + k] * (1 - w) + was[s * 4 + k] * w;
      }
      c2.putImageData(data, 0, 0);
      tex.image = cv;
      tex.needsUpdate = true;
    });
  }

  function light(g, battery, spec, ctx, seat) {
    if (spec.turret) return roof(g, spec, ctx);
    if (battery.draw === 'hundred') return hundred(g, seat, spec, ctx.M);
    if (battery.draw === 'mogami') return upperHundred(g, seat, spec);
    if (battery.draw === 'forty') return forty(g, seat, spec, ctx.M);
    return null;
  }

  const SHIP = krissShip({ trueSize,
    id, data,
    paints: { steel: 0x6e7175, steelDark: 0x4d5155, gun: 0x6e7175, gunDark: 0x4d5155, deckDark: 0x6b5242 },
    armour,
    skin: SKIN,
    own: { turrets: (g, ctx) => { clearDrums(g, ctx); return mainBattery(g, ctx); }, light },
  });

  return SHIP;
}

const SHIP = shikishimaShip({
  id: 'satsuma', data: D, skin: SKIN,
  // Her 15.5 cm turrets and her 25 mm are the Yamato's very guns: at their own
  // size on her, not grown with her hull.
  trueSize: { sec: [1 / SATSUMA_SCALE, 1 / SATSUMA_SCALE, 1 / SATSUMA_SCALE], aa2: [1 / SATSUMA_SCALE, 1 / SATSUMA_SCALE, 1 / SATSUMA_SCALE] },
  // The Yamato's citadel, deck, foot and barbettes, grown with her.
  armour: { citadel: [-75 * SATSUMA_SCALE, 66 * SATSUMA_SCALE], deck: 3.2 * SATSUMA_SCALE, foot: -3.6 * SATSUMA_SCALE, inset: 1.6 * SATSUMA_SCALE, barbette: 6.2 * SATSUMA_SCALE },
});
export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAUGHT = 10.4 * SATSUMA_SCALE;
export const satsumaSurfaceY = SHIP.surfaceY;
export const buildSatsuma = () => SHIP.build();
export const satsumaParts = SHIP.parts;
/** Once her pictures have come in (for a picture of her taken at once). */
export const skinReady = () => Promise.all([SKIN.ready(), GUN.ready()]);

/** Her hull alone, every mounting of hers taken off (for a picture of her lines). */
export function buildSatsumaHull() {
  const ship = SHIP.build();
  const g = ship.group;
  const off = [];
  g.traverse((o) => { if (o !== g && o.userData && o.userData.mounting) off.push(o); });
  for (const o of off) o.removeFromParent();
  return { group: g, length: LOA, beam: BEAM, draught: DRAUGHT };
}

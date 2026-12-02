// IJN Satsuma: the "super Yamato", on the Yamato's own model drawn bigger.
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
import { gunPiece as yukikazeGun, yukikazeMaterials } from './yukikazeHull.js';

/** How much bigger than the Yamato she is drawn, every way. */
export const SATSUMA_SCALE = 283 / 263;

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
//   * her twelve 100 mm/65 twins, six a side -- three on the barbettes the
//     Yamato's shielded 12.7 cm stood on, three over them in the tubs her
//     open ones stood in -- each a destroyer's gunhouse: the owner's sculpt of
//     the Yukikaze's (see yukikazeHull.js), its guns on their own cradle;
//   * her twenty-four 40 mm twins, each in the Yamato's own shielded pod
//     (her model's 25 mm triple's), the three 25 mm barrels of it taken out
//     and two 40 mm put through it in their place, on a cradle that elevates;
//   * her open 25 mm triples, the Yamato's, as her model draws them.
const stowedOf = (spec) => (spec.rest === undefined ? spec.angle : spec.rest);

// The Yukikaze's sculpt, painted her lighter grey: drawn in the Yamato's, as
// the rest of her is seen beside it.
let houseMat = null;
function gunhouse() {
  if (!houseMat) {
    houseMat = yukikazeMaterials().plating.clone();
    houseMat.color.setRGB(0.62, 0.64, 0.68);
  }
  return houseMat;
}

/** A 100 mm twin in its gunhouse, on the seat of the 12.7 cm it stands in place of. */
function hundred(g, seat, spec, M) {
  const piece = yukikazeGun('twin');
  const m = new THREE.Group();
  m.position.set(seat.x, seat.y, seat.z);
  m.rotation.y = stowedOf(spec);
  m.add(new THREE.Mesh(piece.house, gunhouse()));
  const cradle = new THREE.Group();
  cradle.position.set(...piece.trunnion);
  cradle.add(new THREE.Mesh(piece.guns, M.gun));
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

function light(g, battery, spec, ctx, seat) {
  if (battery.draw === 'hundred') return hundred(g, seat, spec, ctx.M);
  if (battery.draw === 'forty') return forty(g, seat, spec, ctx.M);
  return null;
}

const SHIP = krissShip({
  id: 'satsuma', data: D,
  paints: { steel: 0x6e7175, steelDark: 0x4d5155, gun: 0x6e7175, gunDark: 0x4d5155, deckDark: 0x6b5242 },
  // The Yamato's citadel, deck, foot and barbettes, grown with her.
  armour: { citadel: [-75 * SATSUMA_SCALE, 66 * SATSUMA_SCALE], deck: 3.2 * SATSUMA_SCALE, foot: -3.6 * SATSUMA_SCALE, inset: 1.6 * SATSUMA_SCALE, barbette: 6.2 * SATSUMA_SCALE },
  skin: SKIN,
  own: { turrets: mainBattery, light },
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

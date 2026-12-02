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
// face of it with its own pictures, grown (see skin.js). Her secondaries and
// her light battery are the Yamato's of 1945, each where it stands on her.
// Her main battery is the owner's 51 cm twin turret (shikishimaGun.data.js,
// see build/prepare-shikishima-gun.mjs) on the Yamato's three barbettes.
import * as THREE from '../../../vendor/three.module.js';
import * as D from './satsumaHull.data.js';
import * as GUN51 from './shikishimaGun.data.js';
import { krissShip } from './krissShip.js';
import { skinOf } from './skin.js';
import { yamatoSkin } from './yamato.js';
import { arm } from './mounts.js';

/** How much bigger than the Yamato she is drawn, every way. */
export const SATSUMA_SCALE = 283 / 263;

const SKIN = yamatoSkin({ scale: SATSUMA_SCALE });
const GUN = skinOf(GUN51);
const G = GUN51.GUN;

// What is seen through a gunport with the guns raised: the dark of the
// gunhouse's inside, which the model leaves open behind its ports.
let darkGeo = null;
const darkMat = new THREE.MeshBasicMaterial({ color: 0x0e1012 });
function dark() {
  if (!darkGeo) {
    const [x0, y0, z0, x1, y1, z1] = G.dark;
    darkGeo = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0);
    darkGeo.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
  }
  const m = new THREE.Mesh(darkGeo, darkMat);
  m.name = 'gunhouse inside';
  return m;
}

// Behind each gunport, the steel shield its barrel slides up through, and
// the floor and walls of the trough in her face its jacket lies in: seen only when her
// guns are raised and their jackets go up with them (see
// build/prepare-shikishima-gun.mjs).
let plateGeos = null;
const plateMat = new THREE.MeshPhongMaterial({ color: 0x3d4149, specular: 0x14161a, shininess: 12, side: THREE.DoubleSide });
function plates() {
  if (!plateGeos) {
    plateGeos = (G.shields || []).map(([x0, y0, x1, y1, z]) => {
      const geo = new THREE.PlaneGeometry(x1 - x0, y1 - y0);
      geo.translate((x0 + x1) / 2, (y0 + y1) / 2, z);
      return geo;
    });
    for (const [x0, z0, x1, z1, y] of G.floors || []) {
      const geo = new THREE.PlaneGeometry(x1 - x0, z1 - z0);
      geo.rotateX(-Math.PI / 2);
      geo.translate((x0 + x1) / 2, y, (z0 + z1) / 2);
      plateGeos.push(geo);
    }
    for (const [x, z0, z1, y0, y1] of G.walls || []) {
      const geo = new THREE.PlaneGeometry(z1 - z0, y1 - y0);
      geo.rotateY(Math.PI / 2);
      geo.translate(x, (y0 + y1) / 2, (z0 + z1) / 2);
      plateGeos.push(geo);
    }
  }
  return plateGeos.map((geo) => { const m = new THREE.Mesh(geo, plateMat); m.name = 'gunport plating'; return m; });
}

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
    // Drawn as its model draws it, after the welds (see dressSkin).
    m.userData.skin = GUN;
    m.userData.skinKey = 'main';
    m.add(dark());
    for (const p of plates()) m.add(p);
    const cradle = new THREE.Group();
    cradle.position.set(...G.trunnion);
    cradle.rotation.x = -G.pitch;
    m.add(cradle);
    arm(m, cradle, G.muzzles);
    g.add(m);
    return m;
  });
}

const SHIP = krissShip({
  id: 'satsuma', data: D,
  paints: { steel: 0x6e7175, steelDark: 0x4d5155, gun: 0x6e7175, gunDark: 0x4d5155, deckDark: 0x6b5242 },
  // The Yamato's citadel, deck, foot and barbettes, grown with her.
  armour: { citadel: [-75 * SATSUMA_SCALE, 66 * SATSUMA_SCALE], deck: 3.2 * SATSUMA_SCALE, foot: -3.6 * SATSUMA_SCALE, inset: 1.6 * SATSUMA_SCALE, barbette: 6.2 * SATSUMA_SCALE },
  skin: SKIN,
  own: { turrets: mainBattery },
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

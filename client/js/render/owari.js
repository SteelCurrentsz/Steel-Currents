// IJN Owari, the Ise made over (see shared/ships.js): drawn off the Ise's
// model -- "Japanese Battleship Hyuga" by kriss50 (https://skfb.ly/ptuAM),
// under Creative Commons Attribution 4.0 -- as build/prepare-owari-hull.mjs
// cuts it: the Ise's funnel, boats and boat crane taken off her, and the
// trunked funnel of the owner's model of the Owari stood in their place,
// painted in her colours. Her casemates and the rest built onto the Ise are
// built onto her the same (iseDress.js).
//
// Her radar is the Yamato's Type 21 aerials, as her model draws them
// ("Yamato" by vvmilleriii, https://skfb.ly/pzJ8Q, CC BY 4.0), stood on the
// ends of her pagoda's rangefinder arms (build/prepare-owari-radar.mjs).
import * as D from './owariHull.data.js';
import * as R from './owariRadar.data.js';
import { krissShip } from './krissShip.js';
import { satsumaGuns } from './yamatoGuns.js';
import { batteryWalls } from './iseDress.js';
import { skinOf } from './skin.js';
import * as THREE from '../../../vendor/three.module.js';

const SHIP = krissShip({
  id: 'owari', data: D,
  paints: { steel: 0x6b6d73, steelDark: 0x4e5055, gun: 0x6b6d73, gunDark: 0x4e5055, deckDark: 0x736c66 },
  // The Ise's look and colours (see ise.js).
  look: 'satsuma', weathered: true, lift: false,
  // Her 25 mm triples: the Satsuma's own, textured (yamatoGuns.js); her
  // 12.7 cm, the two added ones too, the Ise's own model's.
  own: { light: satsumaGuns },
  armour: { citadel: [-70, 65], deck: 4.4, foot: -3.0, inset: 0.6, barbette: 4.4 },
});

const RADAR = skinOf(R);
/** Her radar's skin, in her own frame: dressSkin moves nothing. */
const RADAR_SKIN = { scale: 1, frame: () => null, has: (k) => RADAR.has(k), meshes: (k) => RADAR.meshes(k), ready: () => RADAR.ready() };

function dress(g, ctx) {
  batteryWalls(g, ctx);
  const radar = new THREE.Group();
  radar.userData.skin = RADAR_SKIN;
  radar.userData.skinKey = 'radar';
  g.add(radar);
}

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const owariSurfaceY = SHIP.surfaceY;
export const buildOwari = () => SHIP.build(dress);
export const owariParts = SHIP.parts;

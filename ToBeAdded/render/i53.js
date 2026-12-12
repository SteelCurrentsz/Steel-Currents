// IJN I-53, drawn from the owner's model of her.
//
// A Type C3 boat -- a hundred and eight metres, six 53 cm tubes in her bow --
// as she was refitted in 1945 to carry Kaiten: her deck gun landed, and six
// of the manned torpedoes on cradles on her casing, three abaft her tower and
// three forward of it, their pilots getting into them through trunks from
// inside her before she let them go. She came home from her last patrol; the
// Kaiten she launched on it did not.
//
// Her hull, her casing and her tower are the model, cut by
// build/prepare-i53-hull.mjs (see build/kriss-hull.mjs) and put together by
// krissShip.js. The model's own Kaiten are taken off her there; the six on
// her deck are the owner's Kaiten model (kaiten.js), each on the cradle her
// datasheet stands it on (`kaiten.racks` in shared/ships.js), so that each is
// gone from her deck the moment it is pushed off it -- the one in the sea is
// drawn by the battle's Kaitens.
import * as D from './i53Hull.data.js';
import { krissShip } from './krissShip.js';
import { kaitenMesh } from './kaiten.js';
import { box } from './shipkit.js';

const SHIP = krissShip({
  id: 'i53', data: D,
  paints: { steel: 0x34373a, steelDark: 0x1a1c1e, gun: 0x34373a, gunDark: 0x1a1c1e, cradle: 0x2a2c2e },
  // Her pressure hull, from her forward torpedo room to her after one.
  armour: { citadel: [-44, 42], deck: 0.8, foot: -4.4, inset: 0.5, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const i53SurfaceY = SHIP.surfaceY;
export const i53Parts = SHIP.parts;

export function buildI53() {
  const racks = SHIP.CLS.kaiten.racks;
  const fish = [];
  const built = SHIP.build((g, ctx) => {
    for (const r of racks) {
      // Its cradle: two saddles on her casing, under it fore and aft.
      const deck = ctx.surfaceY(r.x, r.z);
      for (const dz of [-4.2, 3.6]) box(g, ctx.M.cradle, 1.0, Math.max(0.1, r.y - 0.6 - deck), 0.5, r.x, (r.y - 0.6 + deck) / 2, r.z + dz);
      const k = kaitenMesh();
      k.position.set(r.x, r.y, r.z);
      k.userData.dynamic = true;
      g.add(k);
      fish.push(k);
    }
  });
  // Which of them are still on her deck: bit k of `gone` is set once the
  // Kaiten on rack k has been pushed off it.
  built.group.userData.kaitens = (gone) => fish.forEach((k, i) => { k.visible = !(gone & (1 << i)); });
  built.kaitens = fish;
  return built;
}

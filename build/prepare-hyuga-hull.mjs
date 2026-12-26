// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Hyuga, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-hyuga-hull.mjs
//
// Writes client/js/render/hyugaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Hyuga', id: 'hyuga', src: 'assets/models/IJN-Hyuga-blender.glb',
  credit: 'IJN Hyuga, made for Steel Currents', loa: 215.8, draught: 9.2, deckFallback: 6.4, deckFromAbove: true,
  // Her rocket launchers go by the name shared/ships.js has them under (aaRockets).
  as: { rk12: 'rocket' },
  // Her high-angle guns are the finer ones first drawn for the Shinano, in their riveted shields.
  budgets: { ha: { tris: 13000, barrelTris: 3600 } },
});

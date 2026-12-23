// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Bogue (CVE-9), made for the game in Blender (build/cve/), cut for it.
//
//   node build/prepare-bogue-hull.mjs
//
// Writes client/js/render/bogueHull.data.js, which is committed.
import { cutCarrier } from './cve/prepare.mjs';

await cutCarrier({
  name: 'Bogue', id: 'bogue', loa: 151.1, draught: 7.9,
  minY: 13, profile: [[-71.5, 14.4], [63.5, 14.4]], half: 12.25,
  island: { x0: -18.5, x1: -12.35, z0: 14, z1: 34, face: -12.45 },
});

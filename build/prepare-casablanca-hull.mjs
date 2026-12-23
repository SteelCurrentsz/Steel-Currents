// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Casablanca (CVE-55), made for the game in Blender (build/cve/), cut for it.
//
//   node build/prepare-casablanca-hull.mjs
//
// Writes client/js/render/casablancaHull.data.js, which is committed.
import { cutCarrier } from './cve/prepare.mjs';

await cutCarrier({
  name: 'Casablanca', id: 'casablanca', loa: 156.1, draught: 6.5,
  minY: 12, profile: [[-71, 12.9], [74.5, 12.9]], half: 12.25,
  island: { x0: -18.5, x1: -12.35, z0: 21, z1: 41, face: -12.45 },
});

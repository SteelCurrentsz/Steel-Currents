// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS New Orleans (CA-32), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-neworleans-hull.mjs
//
// Writes client/js/render/neworleansHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

// Her upper deck ends on a camber over the flat plate that carries it on aft: the
// step between the two was open, 20 cm amidships, and her insides showed through it.
const LIP = [[8.5, 6.30], [7.11, 6.37], [5.69, 6.43], [4.27, 6.47], [2.85, 6.50], [1.42, 6.52], [0, 6.53]];
const lip = [[-8.5, 6.24, -5.63], [8.5, 6.24, -5.63], ...[...LIP, ...LIP.slice(0, -1).reverse().map(([x, y]) => [-x, y])].map(([x, y]) => [x, y, -5.63])];

await cutShip({
  name: 'New Orleans', id: 'neworleans', src: 'assets/models/USS-New-Orleans-blender.glb',
  credit: 'USS New Orleans, made for Steel Currents', loa: 179.344, draught: 6.626, deckFallback: 5.6, deckFromAbove: true,
  plates: [{ poly: lip, like: [3, 6.3, -5.62] }],
});

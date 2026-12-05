// IJN Hyuga, the battlecarrier, drawn from the owner's model of her.
//
// The Ise's sister as rebuilt in 1943: her two after turrets taken off and a
// hangar and a flight deck built over her quarter in their place, her
// aircraft thrown off two catapults on sponsons abreast No.4. Eight 35.6 cm
// in four twins -- two forward and two amidships facing aft -- eight twin
// 12.7 cm, and 25 mm and rocket launchers all along her flight deck.
//
// Her hull, her pagoda, her funnel, her mainmast and her flight deck, her
// turrets and her guns are the model -- "Ise-class battleship" by kriss50
// (https://skfb.ly/ptM6K), under Creative Commons Attribution 4.0 -- cut by
// build/prepare-hyuga-hull.mjs (see build/kriss-hull.mjs), and put together
// by krissShip.js with her armour and her insides, in the Satsuma's
// colours and her look (satsumaLook.js).
//
// The model draws her hull in sections -- forward, her quarter, and her
// bulges over the citadel in three lengths -- butted together and not
// welded; where the edges do not meet, a bulkhead closes the slit
// (seams.js).
import * as D from './hyugaHull.data.js';
import { krissShip } from './krissShip.js';
import { satsumaGuns } from './yamatoGuns.js';
import * as THREE from '../../../vendor/three.module.js';
import { seamPlates, rod } from './seams.js';
import { FLUSH, along, flushEdge } from './hyugaLines.js';

export { FLUSH, flushEdge };

const SHIP = krissShip({
  id: 'hyuga', data: D,
  paints: { steel: 0x6b6d73, steelDark: 0x4e5055, gun: 0x6b6d73, gunDark: 0x4e5055, deckDark: 0x736c66 },
  // In the Satsuma's look at its full strength, her paint the shade it is
  // (not lightened as a dark ship's is).
  look: 'satsuma', weathered: true, lift: false,
  // Her 25 mm triples: the Satsuma's own, textured as her model draws them
  // (yamatoGuns.js); her 12.7 cm her own model's.
  own: { light: satsumaGuns },
  // Her belt from forward of No.1 to abaft No.4, her armour deck over it,
  // and the barbettes of her four turrets.
  armour: { citadel: [-30, 68], deck: 4.4, foot: -3.0, inset: 0.6, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hyugaSurfaceY = SHIP.surfaceY;
/** Where one section of her plating meets the next. */
export const SEAMS = [64.98, 22.43, 17.06, -31.1];
/** The Satsuma's colours for her shell, as build/kriss-paints.mjs paints it. */
export const SHELL = { bottom: 0x5c3427, boot: 0x17181b, side: 0x6b6d73 };
/** Her mainmast yard's two raked arms, from the mast out and down. */
const LIFTS = [[[3.5, 39.95, -42.62], [0.08, 42.15, -42.62]], [[-3.5, 39.95, -42.62], [-0.08, 42.15, -42.62]]];

function flushSide(g, ctx) {
  const F = FLUSH;
  const Z = [];
  for (let z = F.z0; z < F.z1; z += 0.25) Z.push(z);
  Z.push(F.z1);
  // Where the slant meets her side, so a station falls on the corner --
  const zc = F.z0 + (along(F.side, 11) + 0.015 - F.slant.x) / F.slant.k;
  // and the side's foot steps straight down there, off her upper deck.
  Z.push(zc, zc + 1e-3); Z.sort((a, b) => a - b);
  const lin = (hex) => { const c = new THREE.Color(hex); return [c.r, c.g, c.b]; };
  const STEEL = lin(SHELL.side), WOOD = lin(0x736c66);
  const parts = { deck: { p: [], c: [] }, steel: { p: [], c: [] } };
  const quad = (k, col, a, b, c, d) => { const q = parts[k]; for (const v of [a, b, c, a, c, d]) { q.p.push(...v); q.c.push(...col); } };
  const roof = (z) => along(F.deck, z) - F.under;
  const foot = (z) => (z <= zc ? F.slant.deck : F.foot);
  for (const sgn of [-1, 1]) {
    const X = (x) => sgn * x;
    for (let i = 1; i < Z.length; i++) {
      const za = Z[i - 1], zb = Z[i];
      const ya = roof(za), yb = roof(zb), oa = flushEdge(za), ob = flushEdge(zb);
      const ia = along(F.inner, za), ib = along(F.inner, zb);
      quad('deck', WOOD, [X(ia), ya, za], [X(oa), ya, za], [X(ob), yb, zb], [X(ib), yb, zb]);
      quad('steel', STEEL, [X(ia), ya - F.under, za], [X(oa), ya - F.under, za], [X(ob), yb - F.under, zb], [X(ib), yb - F.under, zb]);
      const fa = foot(za), fb = foot(zb);
      for (const off of [0, F.t]) quad('steel', STEEL, [X(oa - off), fa, za], [X(ob - off), fb, zb], [X(ob - off), yb - F.under, zb], [X(oa - off), ya - F.under, za]);
      for (const off of [0, F.t]) quad('steel', STEEL, [X(oa - off), ya, za], [X(ob - off), yb, zb], [X(ob - off), yb + F.lip, zb], [X(oa - off), ya + F.lip, za]);
      quad('steel', STEEL, [X(oa), ya + F.lip, za], [X(ob), yb + F.lip, zb], [X(ob - F.t), yb + F.lip, zb], [X(oa - F.t), ya + F.lip, za]);
    }
    // Her rail along the new edge.
    const R = F.rail, n = Math.ceil((F.z1 - 0.3 - F.z0) / R.every);
    let prev = null;
    for (let k = 0; k <= n + 1; k++) {
      const z = k > n ? R.to[0] : F.z0 + ((F.z1 - 0.3 - F.z0) * k) / n, x = k > n ? R.to[1] : flushEdge(z) - R.in, y = roof(Math.min(z, F.z1)) + F.under;
      if (k <= n) rod(g, ctx.M.steel, [X(x), y, z], [X(x), y + R.h[1], z], R.post);
      if (prev) for (const h of R.h) rod(g, ctx.M.steel, [X(prev[0]), prev[1] + h, prev[2]], [X(x), y + h, z], R.bar);
      prev = [x, y, z];
    }
  }
  const mats = ctx.materials();
  for (const [k, mat] of [['deck', mats.deck], ['steel', mats.plating]]) {
    const q = parts[k];
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(q.p, 3));
    geo.setAttribute('color', new THREE.Float32BufferAttribute(q.c, 3));
    geo.computeVertexNormals();
    const nn = geo.getAttribute('normal'), pos = geo.getAttribute('position');
    const uv = new Float32Array(pos.count * 2);
    for (let i = 0; i < pos.count; i++) {
      const ax = Math.abs(nn.getX(i)), ay = Math.abs(nn.getY(i)), az = Math.abs(nn.getZ(i));
      const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
      if (ay >= ax && ay >= az) { uv[i * 2] = x; uv[i * 2 + 1] = z; } else if (ax >= az) { uv[i * 2] = z; uv[i * 2 + 1] = y; } else { uv[i * 2] = x; uv[i * 2 + 1] = y; }
    }
    geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    const mesh = new THREE.Mesh(geo, mat);
    mesh.name = `flush-${k}`;
    g.add(mesh);
  }
}
export const buildHyuga = () => SHIP.build((g, ctx) => {
  seamPlates(g, ctx, SEAMS, SHELL);
  for (const [a, b] of LIFTS) rod(g, ctx.M.steelDark, a, b, 0.07);
  flushSide(g, ctx);
});
export const hyugaParts = SHIP.parts;

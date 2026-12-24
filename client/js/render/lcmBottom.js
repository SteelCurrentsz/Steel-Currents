// The Landing Craft Mechanized's bottom.
//
// Her model stops at a flat sheet a metre up her frame, where the sea meets
// her: a well with nothing under it. This is the hull it stands on, a double
// bottom a metre and a half deep: flat for most of her length so she takes the
// ground upright, raked up forward in one slope to the foot of her ramp, and
// swept up aft over her two screws, with a skeg on the middle line to keep
// her keel off the sand there. Her screws, shafts and rudders are
// sternGear.js's.
import * as THREE from '../../../vendor/three.module.js';

/** Her side at the waterline, [z, port of the middle, starboard], as her model has it. */
const PLAN = [
  [-11.05, -2.431, 2.597], [-10, -2.431, 2.82], [-9, -2.431, 2.98], [-8, -2.431, 3.107], [-7, -2.686, 3.19], [-6, -2.947, 3.19],
  [-5, -3.043, 3.19], [-2.5, -3.036, 3.19], [0, -2.96, 3.19], [1.5, -2.902, 3.19], [2, -2.877, 3.158], [2.5, -2.852, 3.094], [3, -2.826, 3.03], [4, -2.756, 2.909],
  [4.45, -2.488, 2.636], [4.95, -2.265, 2.413], [6, -2.265, 2.413], [7.45, -2.265, 2.413],
];
/** The sea meets her here, and here is the flat of her bottom. */
export const LCM_WATER = 1.0;
export const LCM_KEEL = -0.45;
/** Where her bottom starts up toward her ramp, and toward her transom. */
const RAKE = 3.6, RUN = -5.8, RUN_END = -8.9, COUNTER = 0.5;
const ease = (t) => t * t * (3 - 2 * t);

/** The height of her bottom at a station. */
export function lcmBottomY(z) {
  if (z > RAKE) {
    // A foot of curve out of the flat, then one straight slope.
    const L = 7.45 - RAKE, t = (z - RAKE) / L, k = 0.18;
    const s = 1 / (1 - k / 2);
    return LCM_KEEL + (LCM_WATER - LCM_KEEL) * (t < k ? (s * t * t) / (2 * k) : s * (t - k / 2));
  }
  if (z < RUN) return LCM_KEEL + (COUNTER - LCM_KEEL) * ease(Math.min(1, (RUN - z) / (RUN - RUN_END)));
  return LCM_KEEL;
}

const plan = (z) => {
  let i = 0;
  while (i < PLAN.length - 2 && PLAN[i + 1][0] < z) i++;
  const [a, b] = [PLAN[i], PLAN[i + 1]], t = Math.min(1, Math.max(0, (z - a[0]) / (b[0] - a[0])));
  return [a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
};

/** Her bottom as a geometry in her own frame, coloured a colour a point. */
export function lcmBottom() {
  const zs = [...new Set([...PLAN.map((p) => p[0]), ...Array.from({ length: 12 }, (_, i) => RUN_END + ((RUN - RUN_END) * i) / 11), -3, -1.2, ...Array.from({ length: 12 }, (_, i) => RAKE + ((7.45 - RAKE) * i) / 11)].map((z) => +z.toFixed(3)))].sort((a, b) => a - b);
  const pos = [], col = [];
  // The colours are multiplied by the craft's own haze grey.
  const RED = [0.42, 0.13, 0.09], BOOT = [0.05, 0.053, 0.058];
  const tri = (a, b, c, k) => { for (const p of [a, b, c]) { pos.push(...p); col.push(...k); } };
  const quad = (a, b, c, d, k) => { tri(a, b, c, k); tri(a, c, d, k); };
  // Round each station: up her side from the turn of her bilge, and across.
  const ring = (z) => {
    const [l, r] = plan(z), y = lcmBottomY(z), d = LCM_WATER - y, e = Math.min(0.42, d * 0.45);
    return [[l, LCM_WATER, z], [l, y + e, z], [l + e * 0.35, y + e * 0.3, z], [l + e * 1.1, y, z], [(l + r) / 2, y, z], [r - e * 1.1, y, z], [r - e * 0.35, y + e * 0.3, z], [r, y + e, z], [r, LCM_WATER, z]];
  };
  for (let i = 0; i + 1 < zs.length; i++) {
    const a = ring(zs[i]), b = ring(zs[i + 1]);
    for (let j = 0; j + 1 < a.length; j++) quad(a[j], a[j + 1], b[j + 1], b[j], RED);
  }
  // Under her well deck: the model cuts her lashing sockets, crosses, right
  // through the deck, and her red bottom was seen down them.
  const SOCKET = [0.11, 0.115, 0.125], under = LCM_WATER - 0.06, floor = zs.filter((z) => z > -8 && z < 4.5);
  for (let i = 0; i + 1 < floor.length; i++) {
    const [l0, r0] = plan(floor[i]), [l1, r1] = plan(floor[i + 1]), n = 0.12;
    quad([l0 + n, under, floor[i]], [l1 + n, under, floor[i + 1]], [r1 - n, under, floor[i + 1]], [r0 - n, under, floor[i]], SOCKET);
  }
  // Her transom under water.
  const t = ring(zs[0]);
  for (let j = 1; j + 1 < t.length; j++) tri(t[0], t[j + 1], t[j], RED);
  // Her boot topping, a hand deep, lying just outside her plating.
  const band = zs.filter((z) => z < 7.5).map((z) => { const [l, r] = plan(z); return [z, l - 0.03, r + 0.03]; });
  for (let i = 0; i + 1 < band.length; i++) {
    const [z0, l0, r0] = band[i], [z1, l1, r1] = band[i + 1], y0 = LCM_WATER - 0.03, y1 = LCM_WATER + 0.17;
    quad([l0, y1, z0], [l0, y0, z0], [l1, y0, z1], [l1, y1, z1], BOOT);
    quad([r0, y0, z0], [r0, y1, z0], [r1, y1, z1], [r1, y0, z1], BOOT);
  }
  const [z0, l0, r0] = band[0];
  quad([l0, LCM_WATER - 0.03, z0 - 0.015], [l0, LCM_WATER + 0.17, z0 - 0.015], [r0, LCM_WATER + 0.17, z0 - 0.015], [r0, LCM_WATER - 0.03, z0 - 0.015], BOOT);
  // Her skeg.
  const c = 0.066, w = 0.09, S = 8;
  for (let i = 0; i < S; i++) {
    const a = RUN + 0.4 - (3.5 * i) / S, b = RUN + 0.4 - (3.5 * (i + 1)) / S, ya = lcmBottomY(a) + 0.05, yb = lcmBottomY(b) + 0.05, k = LCM_KEEL;
    quad([c - w, ya, a], [c - w, k, a], [c - w, k, b], [c - w, yb, b], RED);
    quad([c + w, k, a], [c + w, ya, a], [c + w, yb, b], [c + w, k, b], RED);
    quad([c - w, k, a], [c + w, k, a], [c + w, k, b], [c - w, k, b], RED);
    if (i === S - 1) quad([c - w, k, b], [c + w, k, b], [c + w, yb, b], [c - w, yb, b], RED);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  g.setIndex(Array.from({ length: pos.length / 3 }, (_, i) => i));
  g.computeVertexNormals();
  return g;
}

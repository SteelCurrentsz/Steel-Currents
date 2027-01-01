// A man on foot inside a heavy bomber: how he walks her.
//
// Her inside itself is made in Blender with the rest of her (build/airkit/, kitHeavy.js); what it
// comes with is `walk`: the floor's height, how wide it is and how high the deckhead is at any point
// along her, the bulkheads and their doors, and what stands on the floor.

const clampTo = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

/**
 * One step of a man walking her, in her own frame: `w` is him ({ x, z, y,
 * yaw, pitch, bob }), `W` her `walk`, `move` what he wants ({ fwd, side,
 * turn, run }, each -1 to 1). He is kept to her floor -- in from her sides,
 * through her bulkheads only by their doors, round what stands in his way,
 * up over her spars, and stooping where her deckhead comes down -- and `w.y`
 * is left at his eye.
 */
export function walkStep(w, W, move, dt) {
  w.yaw += (move.turn || 0) * dt * 1.8;
  let fwd = move.fwd || 0, side = move.side || 0;
  const len = Math.hypot(fwd, side);
  if (len > 1) { fwd /= len; side /= len; }
  const speed = move.run ? 2.6 : 1.4;
  const sn = Math.sin(w.yaw), cs = Math.cos(w.yaw);
  // Facing +z at yaw nought; his right is -x.
  let nx = w.x + (fwd * sn - side * cs) * speed * dt;
  let nz = clampTo(w.z + (fwd * cs + side * sn) * speed * dt, W.z0, W.z1);
  // A bulkhead is passed through its door and nowhere else.
  for (const b of W.walls) {
    if ((w.z - b.z) * (nz - b.z) < 0 && Math.abs(nx) > b.door) nz = w.z;
  }
  // What stands on her floor: walked round, not through.
  const R = 0.2;
  for (const t of W.things) {
    let dx = nx - t.x;
    const dz = nz - t.z, m = t.r + R;
    if (Math.hypot(dx, dz) >= m) continue;
    // Met head on, he steps to one side of him rather than stopping dead.
    if (Math.abs(dx) < m * 0.25) dx = (dx >= 0 ? 1 : -1) * m * 0.25;
    const d = Math.hypot(dx, dz);
    nx = t.x + (dx / d) * m; nz = t.z + (dz / d) * m;
  }
  const half = Math.max(0, W.half(nz) - R);
  nx = clampTo(nx, -half, half);
  nz = clampTo(nz, W.z0, W.z1);
  const moved = Math.hypot(nx - w.x, nz - w.z);
  w.x = nx; w.z = nz;
  // His feet on her floor, or on a spar he is stepping over; his eye a man's
  // height above them, or as high as her deckhead lets him stand.
  let feet = W.floorAt(w.z);
  for (const h of W.humps) if (Math.abs(w.z - h.z) < h.len / 2 + 0.15) feet += h.h;
  const eye = clampTo(W.ceil(w.z) - feet - 0.1, 0.45, 1.62);
  w.bob = (w.bob || 0) + moved * 7;
  const want = feet + eye + Math.sin(w.bob) * 0.025;
  w.y += (want - w.y) * Math.min(1, dt * 10);
}

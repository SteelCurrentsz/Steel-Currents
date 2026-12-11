// A missile launcher off a carrier's model, cut in two so it can be laid as
// the real one is: what trains (its base, its yoke or its column, and the
// trunnions) and what elevates on the trunnions (the guide boxes and their
// cells). Used by build/prepare-ford-hull.mjs and prepare-nimitz-hull.mjs for
// the Mk 29 Sea Sparrow and the Mk 49 RAM launchers.
//
// `local` is the launcher in the frame of its mounting (pivot at the origin,
// foot at y = 0), each face's run of faces in `LF`. Returns the two halves in
// that frame -- the half that elevates levelled and put about its trunnion --
// and how far the model had the launcher raised (`pitch`), which is where it
// stows.

/** The launcher turned `turn` radians about its pivot, so it points along +Z. */
function turned(m, turn) {
  if (!turn) return m;
  const c = Math.cos(turn), s = Math.sin(turn);
  const P = m.P.slice();
  for (let i = 0; i < P.length; i += 3) {
    const x = m.P[i], z = m.P[i + 2];
    P[i] = x * c + z * s;
    P[i + 2] = -x * s + z * c;
  }
  return { ...m, P };
}

/** The faces of `m` that `keep` picks (by face), as a mesh of their own. */
function subset(m, keep) {
  const map = new Map();
  const P = [], T = [], C = [], LF = [], S = m.S ? [] : null;
  for (let t = 0; t < m.T.length / 3; t++) {
    if (!keep(t)) continue;
    for (let k = 0; k < 3; k++) {
      const v = m.T[t * 3 + k];
      let w = map.get(v);
      if (w === undefined) { w = P.length / 3; map.set(v, w); P.push(m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2]); }
      T.push(w);
    }
    C.push(m.C[t]);
    LF.push(m.LF[t]);
    if (S) S.push(m.S[t]);
  }
  return S ? { P, T, C, LF, S } : { P, T, C, LF };
}

/**
 * opts:
 *   turn       radians to turn it about its pivot so its cells face +Z
 *   elevates   (box, faces) => true for a run of faces that elevates; box is
 *              { lo: [x, y, z], hi: [x, y, z] } after the turn
 *   trunnion   [y, z] of its trunnions after the turn, or a function of the
 *              runs that elevate's box returning [y, z]
 *   pitch      how far it is raised, if not measured off the runs that elevate
 *   drop       (box, faces) => true for a run of faces that goes altogether
 */
export function cutLauncher(local, { turn = 0, elevates, trunnion, pitch = null, drop = () => false }) {
  const m = turned(local, turn);
  const nf = m.T.length / 3;
  const runs = new Map();
  for (let t = 0; t < nf; t++) {
    const r = m.LF[t];
    if (!runs.has(r)) runs.set(r, { n: 0, lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity] });
    const b = runs.get(r);
    b.n++;
    for (let k = 0; k < 3; k++) {
      const v = m.T[t * 3 + k];
      for (let a = 0; a < 3; a++) { b.lo[a] = Math.min(b.lo[a], m.P[v * 3 + a]); b.hi[a] = Math.max(b.hi[a], m.P[v * 3 + a]); }
    }
  }
  const up = new Set(), gone = new Set();
  for (const [r, b] of runs) {
    if (drop(b, b.n)) gone.add(r);
    else if (elevates(b, b.n)) up.add(r);
  }
  if (!up.size) throw new Error('nothing of the launcher elevates');
  const guns = subset(m, (t) => up.has(m.LF[t]));
  const house = subset(m, (t) => !up.has(m.LF[t]) && !gone.has(m.LF[t]));

  // How far the model has it raised: the long axis of what elevates, in its
  // side view (z along, y up).
  let mz = 0, my = 0;
  const n = guns.P.length / 3;
  for (let i = 0; i < n; i++) { mz += guns.P[i * 3 + 2]; my += guns.P[i * 3 + 1]; }
  mz /= n; my /= n;
  let szz = 0, syy = 0, szy = 0;
  for (let i = 0; i < n; i++) {
    const dz = guns.P[i * 3 + 2] - mz, dy = guns.P[i * 3 + 1] - my;
    szz += dz * dz; syy += dy * dy; szy += dz * dy;
  }
  const e = pitch ?? 0.5 * Math.atan2(2 * szy, szz - syy);

  const glo = [Infinity, Infinity, Infinity], ghi = [-Infinity, -Infinity, -Infinity];
  for (let i = 0; i < n; i++) for (let a = 0; a < 3; a++) { glo[a] = Math.min(glo[a], guns.P[i * 3 + a]); ghi[a] = Math.max(ghi[a], guns.P[i * 3 + a]); }
  // Its trunnions: where the axis of what elevates crosses the given station,
  // if only a station is given.
  let [ty, tz] = typeof trunnion === 'function' ? trunnion({ lo: glo, hi: ghi }) : trunnion;
  if (ty === null) ty = my + (tz - mz) * Math.tan(e);

  // Levelled, about its trunnions: the cradle raises it again by `pitch`.
  const c = Math.cos(e), s = Math.sin(e);
  for (let i = 0; i < n; i++) {
    const y = guns.P[i * 3 + 1] - ty, z = guns.P[i * 3 + 2] - tz;
    guns.P[i * 3 + 1] = y * c - z * s;
    guns.P[i * 3 + 2] = y * s + z * c;
  }
  // Its muzzle: the middle of its face, the furthest of it forward.
  let far = -Infinity;
  for (let i = 0; i < n; i++) far = Math.max(far, guns.P[i * 3 + 2]);
  let fy = 0, fn = 0;
  for (let i = 0; i < n; i++) if (guns.P[i * 3 + 2] > far - 0.15) { fy += guns.P[i * 3 + 1]; fn++; }
  let roof = 0;
  for (let i = 1; i < house.P.length; i += 3) roof = Math.max(roof, house.P[i]);
  roof = Math.max(roof, ty + (ghi[1] - glo[1]) / 2);
  return {
    house, guns, pitch: e, trunnion: [0, ty, tz],
    muzzle: [0, fy / fn, far], roof,
    log: `${house.T.length / 3} faces train, ${guns.T.length / 3} elevate on trunnions at y ${ty.toFixed(2)} z ${tz.toFixed(2)}, stowed ${(e * 180 / Math.PI).toFixed(1)} deg`,
  };
}

// A ship drawn as her model draws her: its own faces, its own normals, its own
// texture coordinates and its own pictures, nothing decimated, cut or
// repainted.
//
// build/kriss-hull.mjs (`skin`) sorts every face of a whole-ship model into
// what the game draws apart -- her hull, her rigging, her screws, and each of
// her mountings and its barrels, each in the frame krissShip.js stands it in
// -- and writes them as a data module (`<ship>Skin.data.js`). krissShip.js
// still cuts her from the same model for everything the game reckons with --
// her lines, her deck, her seats, her armour and her insides -- and draws
// this over it, in place of the painted hull and mountings it cuts.
//
// Her hull is split by compartment as the weld splits a painted one
// (`mergeKey` 'out:<section>'), so a compartment's plating is still taken off
// her when it is blown out (see plating.js), and it is put on after the weld,
// which would lay its own texture coordinates over the model's.
import * as THREE from '../../../vendor/three.module.js';
import { sectionAt } from '../../../shared/sim.js';

const b64bytes = (s) => {
  if (typeof Buffer !== 'undefined') return new Uint8Array(Buffer.from(s, 'base64'));
  const bin = atob(s);
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
};

/**
 * Her skin, off her skin data module `S`, drawn `scale` times as big as the
 * model was cut (a ship built to her model's lines larger than it).
 *
 * `scale` may instead be `[across, up, along]`: her hull -- her plating, her
 * superstructure and her rigging -- drawn longer, wider or deeper than her
 * model, each way by its own measure (the Satsuma's, the Shikishima's lines
 * stretched). Her mountings are then drawn alike every way at `mounts` (by
 * default as long as she is grown), each on its seat where her stretched
 * hull carries it: a turret is not squashed with the hull under it.
 */
export function skinOf(S, { scale: given = 1, mounts = null, shininess = 18, specular = 0x262a2e } = {}) {
  const AX = Array.isArray(given) ? given.slice() : [given, given, given];
  const scale = mounts ?? (Array.isArray(given) ? given[2] : given);
  const byKey = new Map();
  S.GROUPS.forEach((g, i) => byKey.set(g.key, i));
  const chunksOf = S.GROUPS.map(() => []);
  S.CHUNKS.forEach((c) => chunksOf[c.g].push(c));

  // ------------------------------------------------------- decoding ----
  const raw = new Map();
  const HULLISH = new Set(['hull', 'wire']);
  function decode(c) {
    if (raw.has(c)) return raw.get(c);
    // Her hull stretched each way by its own measure; a mounting alike every way.
    const sc = HULLISH.has(S.GROUPS[c.g].key) ? AX : [scale, scale, scale];
    const bytes = b64bytes(c.b64);
    const buf = bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength);
    const nv = c.nv;
    const q = new Uint16Array(buf, 0, nv * 3);
    const n8 = new Int8Array(buf, nv * 6, nv * 4);
    const u16 = new Uint16Array(buf, nv * 10, nv * 2);
    const wide = nv > 65535;
    const idx = wide ? new Uint32Array(buf, nv * 14, c.ni) : new Uint16Array(buf, nv * 14, c.ni);
    const pos = new Float32Array(nv * 3);
    const nor = new Float32Array(nv * 3);
    const uv = new Float32Array(nv * 2);
    for (let i = 0; i < nv * 3; i++) {
      const k = i % 3;
      pos[i] = (c.lo[k] + (q[i] / 65535) * (c.hi[k] - c.lo[k])) * sc[k];
    }
    for (let i = 0; i < nv; i++) {
      // A normal goes the other way to a stretch: over each measure, not times it.
      const x = n8[i * 4] / 127 / sc[0], y = n8[i * 4 + 1] / 127 / sc[1], z = n8[i * 4 + 2] / 127 / sc[2];
      const l = Math.hypot(x, y, z) || 1;
      nor[i * 3] = x / l; nor[i * 3 + 1] = y / l; nor[i * 3 + 2] = z / l;
    }
    for (let i = 0; i < nv * 2; i++) {
      const k = i % 2;
      uv[i] = c.ulo[k] + (u16[i] / 65535) * (c.uhi[k] - c.ulo[k]);
    }
    const r = { pos, nor, uv, idx: wide ? new Uint32Array(idx) : new Uint16Array(idx) };
    raw.set(c, r);
    return r;
  }
  const geoOf = (pos, nor, uv, idx) => {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
    geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    geo.setIndex(new THREE.BufferAttribute(idx, 1));
    geo.computeBoundingBox();
    geo.computeBoundingSphere();
    return geo;
  };
  const whole = new Map();
  function geometry(c) {
    if (!whole.has(c)) {
      const r = decode(c);
      whole.set(c, geoOf(r.pos, r.nor, r.uv, r.idx));
    }
    return whole.get(c);
  }

  // ------------------------------------------------------ materials ----
  // Each picture is put on its materials once it has come in: until then
  // they are plain grey, never black for want of it.
  const textures = new Map();
  const waiting = [];
  function texture(i, onto, relief = false) {
    const key = relief ? `n${i}` : i;
    let t = textures.get(key);
    if (!t) {
      t = { tex: null, mats: [], done: false };
      textures.set(key, t);
      if (typeof document !== 'undefined' && typeof Image !== 'undefined') {
        const img = new Image();
        const tex = new THREE.Texture(img);
        tex.flipY = false;
        tex.colorSpace = relief ? THREE.NoColorSpace : THREE.SRGBColorSpace;
        tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
        tex.anisotropy = 8;
        t.tex = tex;
        waiting.push(new Promise((res) => {
          img.onload = () => {
            tex.needsUpdate = true;
            t.done = true;
            for (const [m, c] of t.mats) {
              if (relief) m.normalMap = tex; else { m.map = tex; m.color.copy(c); }
              m.needsUpdate = true;
            }
            res();
          };
          img.onerror = () => res();
        }));
        img.src = S.IMAGES[i];
      }
    }
    if (!t.done) t.mats.push(onto);
    else if (relief) onto[0].normalMap = t.tex;
    else { onto[0].map = t.tex; onto[0].color.copy(onto[1]); }
  }
  const mats = new Map();
  function material(i) {
    if (mats.has(i)) return mats.get(i);
    const d = S.MATS[i] || { tex: -1, color: [0.5, 0.5, 0.5, 1], alpha: 'OPAQUE', double: true };
    const color = new THREE.Color().setRGB(d.color[0], d.color[1], d.color[2], THREE.LinearSRGBColorSpace);
    const m = new THREE.MeshPhongMaterial({
      color: d.tex >= 0 ? new THREE.Color(0x7a7e83) : color, specular, shininess,
      // The model's faces are drawn from either side, as it was made to be.
      side: d.double ? THREE.DoubleSide : THREE.FrontSide,
      transparent: d.alpha === 'BLEND', alphaTest: d.alpha === 'MASK' ? d.cutoff : 0,
    });
    if (d.tex >= 0) texture(d.tex, [m, color]);
    // Its relief, where the model has one: a glTF normal map, its green
    // the other way up from three's without tangents of its own -- unless it
    // was baked for three's frame already (`normalY` 1, see gun-finish.mjs).
    if (d.normal >= 0) { m.normalScale.set(1, d.normalY ?? -1); texture(d.normal, [m, color], true); }
    m.name = d.name;
    m.userData.skin = true;
    // Its own paint: not to be swapped for a painted surface (see dressShip).
    m.userData.painted = true;
    mats.set(i, m);
    return m;
  }

  // --------------------------------------------------------- pieces ----
  const has = (key) => byKey.has(key);
  /** The frame a group was cut in: its seat, and its trunnion and pitch for barrels. */
  const frame = (key) => (byKey.has(key) ? S.GROUPS[byKey.get(key)] : null);
  /** The meshes of one group of her, in its own frame. */
  function meshes(key) {
    const g = byKey.get(key);
    if (g === undefined) return [];
    return chunksOf[g].map((c) => {
      const m = new THREE.Mesh(geometry(c), material(c.mat));
      m.name = `skin:${key}`;
      return m;
    });
  }
  /**
   * Her hull, split by compartment, onto `group` (after its weld): each
   * compartment's plating a mesh of its own per picture, keyed as the weld
   * keys a painted one, so the damage model finds it and takes it off her.
   */
  const sections = new Map();
  function hull(group, loa) {
    const half = (loa * AX[2]) / 2;
    const g = byKey.get('hull');
    for (const c of chunksOf[g] || []) {
      if (!sections.has(c)) {
        const r = decode(c);
        const lists = new Map();
        for (let t = 0; t < r.idx.length; t += 3) {
          const a = r.idx[t], b = r.idx[t + 1], d = r.idx[t + 2];
          const cz = (r.pos[a * 3 + 2] + r.pos[b * 3 + 2] + r.pos[d * 3 + 2]) / 3;
          const key = `out:${sectionAt(cz / half)}`;
          if (!lists.has(key)) lists.set(key, []);
          lists.get(key).push(a, b, d);
        }
        const parts = [];
        for (const [key, list] of lists) {
          const map = new Map();
          const pos = [], nor = [], uv = [], idx = [];
          for (const v of list) {
            let w = map.get(v);
            if (w === undefined) {
              w = pos.length / 3; map.set(v, w);
              pos.push(r.pos[v * 3], r.pos[v * 3 + 1], r.pos[v * 3 + 2]);
              nor.push(r.nor[v * 3], r.nor[v * 3 + 1], r.nor[v * 3 + 2]);
              uv.push(r.uv[v * 2], r.uv[v * 2 + 1]);
            }
            idx.push(w);
          }
          const n = pos.length / 3;
          parts.push({ key, pos: Float32Array.from(pos), nor: Float32Array.from(nor), uv: Float32Array.from(uv),
            idx: n > 65535 ? Uint32Array.from(idx) : Uint16Array.from(idx) });
        }
        sections.set(c, parts);
      }
      for (const p of sections.get(c)) {
        // Each ship gets her own copy: the damage model cuts into it.
        const m = new THREE.Mesh(geoOf(p.pos.slice(), p.nor.slice(), p.uv.slice(), p.idx.slice()), material(c.mat));
        m.name = 'skin:hull';
        m.userData.mergeKey = p.key;
        group.add(m);
      }
    }
    // Her rigging, which no shell takes off her plating with.
    for (const m of meshes('wire')) group.add(m);
  }
  /**
   * How low her hull goes under each point of her plan, off her model's own
   * faces: (x, z) => the height of her bottom there, or null clear of her.
   * Her lines take in her skeg and her shaft bossings at the breadth of them;
   * this is what is actually under any one place in her.
   */
  let bottom = null;
  function bottomAt() {
    if (bottom) return bottom;
    const CELL = 0.5;
    const g = byKey.get('hull');
    let x0 = Infinity, x1 = -Infinity, z0 = Infinity, z1 = -Infinity;
    for (const c of chunksOf[g] || []) {
      x0 = Math.min(x0, c.lo[0] * AX[0]); x1 = Math.max(x1, c.hi[0] * AX[0]);
      z0 = Math.min(z0, c.lo[2] * AX[2]); z1 = Math.max(z1, c.hi[2] * AX[2]);
    }
    const nx = Math.ceil((x1 - x0) / CELL) + 1, nz = Math.ceil((z1 - z0) / CELL) + 1;
    const low = new Float32Array(nx * nz).fill(Infinity);
    for (const c of chunksOf[g] || []) {
      const r = decode(c);
      for (let t = 0; t < r.idx.length; t += 3) {
        const p = [r.idx[t], r.idx[t + 1], r.idx[t + 2]].map((v) => [r.pos[v * 3], r.pos[v * 3 + 1], r.pos[v * 3 + 2]]);
        const ax = Math.floor((Math.min(p[0][0], p[1][0], p[2][0]) - x0) / CELL), bx = Math.ceil((Math.max(p[0][0], p[1][0], p[2][0]) - x0) / CELL);
        const az = Math.floor((Math.min(p[0][2], p[1][2], p[2][2]) - z0) / CELL), bz = Math.ceil((Math.max(p[0][2], p[1][2], p[2][2]) - z0) / CELL);
        const ex1 = p[1][0] - p[0][0], ez1 = p[1][2] - p[0][2], ex2 = p[2][0] - p[0][0], ez2 = p[2][2] - p[0][2];
        const det = ex1 * ez2 - ex2 * ez1;
        for (let i = ax; i <= bx; i++) {
          for (let k = az; k <= bz; k++) {
            if (i < 0 || k < 0 || i >= nx || k >= nz) continue;
            let y;
            if (Math.abs(det) < 1e-9) y = Math.min(p[0][1], p[1][1], p[2][1]);
            else {
              const px = x0 + i * CELL - p[0][0], pz = z0 + k * CELL - p[0][2];
              const u = (px * ez2 - ex2 * pz) / det, w = (ex1 * pz - px * ez1) / det;
              const sl = 0.5 * CELL / Math.max(1e-3, Math.sqrt(Math.abs(det)));
              if (u < -sl || w < -sl || u + w > 1 + sl) continue;
              y = p[0][1] + u * (p[1][1] - p[0][1]) + w * (p[2][1] - p[0][1]);
            }
            const q = k * nx + i;
            if (y < low[q]) low[q] = y;
          }
        }
      }
    }
    bottom = (x, z) => {
      const i = Math.round((x - x0) / CELL), k = Math.round((z - z0) / CELL);
      if (i < 0 || k < 0 || i >= nx || k >= nz) return null;
      const y = low[k * nx + i];
      return y === Infinity ? null : y;
    };
    return bottom;
  }
  /**
   * Her half-breadth off her model's own faces, at each station and height
   * and on each side: (z, y, side) => how far out from her centreline her
   * outermost face on that side (+1 or -1) is there, or 0 where there is
   * nothing of her. A model is not always drawn quite alike both sides. Her lines are a metre apart along
   * her; this is what she is between them, where her bow hollows.
   */
  let breadth = null;
  function breadthAt() {
    if (breadth) return breadth;
    const CZ = 0.4, CY = 0.2;
    const g = byKey.get('hull');
    let y0 = Infinity, y1 = -Infinity, z0 = Infinity, z1 = -Infinity;
    for (const c of chunksOf[g] || []) {
      y0 = Math.min(y0, c.lo[1] * AX[1]); y1 = Math.max(y1, c.hi[1] * AX[1]);
      z0 = Math.min(z0, c.lo[2] * AX[2]); z1 = Math.max(z1, c.hi[2] * AX[2]);
    }
    const nz = Math.ceil((z1 - z0) / CZ) + 1, ny = Math.ceil((y1 - y0) / CY) + 1;
    const far = [new Float32Array(nz * ny), new Float32Array(nz * ny)];
    for (const c of chunksOf[g] || []) {
      const r = decode(c);
      for (let t = 0; t < r.idx.length; t += 3) {
        const p = [r.idx[t], r.idx[t + 1], r.idx[t + 2]].map((v) => [r.pos[v * 3], r.pos[v * 3 + 1], r.pos[v * 3 + 2]]);
        const az = Math.floor((Math.min(p[0][2], p[1][2], p[2][2]) - z0) / CZ), bz = Math.ceil((Math.max(p[0][2], p[1][2], p[2][2]) - z0) / CZ);
        const ay = Math.floor((Math.min(p[0][1], p[1][1], p[2][1]) - y0) / CY), by = Math.ceil((Math.max(p[0][1], p[1][1], p[2][1]) - y0) / CY);
        const ez1 = p[1][2] - p[0][2], ey1 = p[1][1] - p[0][1], ez2 = p[2][2] - p[0][2], ey2 = p[2][1] - p[0][1];
        const det = ez1 * ey2 - ez2 * ey1;
        const sl = 0.5 * Math.max(CZ, CY) / Math.max(1e-3, Math.sqrt(Math.abs(det)));
        for (let i = az; i <= bz; i++) {
          for (let k = ay; k <= by; k++) {
            if (i < 0 || k < 0 || i >= nz || k >= ny) continue;
            let x;
            if (Math.abs(det) < 1e-9) x = null;
            else {
              const pz = z0 + i * CZ - p[0][2], py = y0 + k * CY - p[0][1];
              const u = (pz * ey2 - ez2 * py) / det, w = (ez1 * py - pz * ey1) / det;
              if (u < -sl || w < -sl || u + w > 1 + sl) continue;
              x = p[0][0] + u * (p[1][0] - p[0][0]) + w * (p[2][0] - p[0][0]);
            }
            const q = i * ny + k;
            const xs = x === null ? [p[0][0], p[1][0], p[2][0]] : [x];
            for (const xx of xs) { const f = far[xx < 0 ? 1 : 0], a = Math.abs(xx); if (a > f[q]) f[q] = a; }
          }
        }
      }
    }
    breadth = (z, y, side = 1) => {
      const i = Math.round((z - z0) / CZ), k = Math.round((y - y0) / CY);
      if (i < 0 || k < 0 || i >= nz || k >= ny) return 0;
      return far[side < 0 ? 1 : 0][i * ny + k];
    };
    return breadth;
  }
  /** Once every picture of hers asked for so far has come in. */
  const ready = () => Promise.all(waiting);
  return { has, frame, meshes, hull, material, scale, axes: AX, ready, bottomAt, breadthAt, groups: S.GROUPS };
}

// Shell holes, cut in her plating where they are and as big as they are.
//
// Her plating can be taken away triangle by triangle (see plating.js), and
// that is what a torpedo or a collision does to her. But a shell hole is a
// metre or two across, and the plating of a long hull is cut into tall thin
// strips: taking out the strips a hole of that size touches leaves a slit,
// not a hole. So a shell hole is cut in the shader instead. Each ship keeps a
// short list of holes -- a point in her own frame and a radius -- and her
// plating is simply not drawn inside any of them: round, a little ragged at
// the edge, any size at all, with her frames and her machinery showing through
// (see interior.js). It costs no geometry and no extra draw calls.
//
// The materials are her own copies, so one ship's holes are not cut in
// another ship of the same class.

import * as THREE from '../../../vendor/three.module.js';
import { cloneMaterial } from './sever.js';
import { showWhenReady } from './warmgate.js';

/** How many holes a ship carries in her shaders before the oldest are made the old way. */
export const HOLE_SLOTS = 24;

// Kept to the shape of the first version of this shader, which an iPad was
// seen to run: one position a fragment, one loop that stops at the count,
// branches inside it, and nothing else -- no helper functions, no `out`
// parameters, no arctangents, no reading which face is being drawn. A later
// one did more (it worked out the wall of the hole from the line of sight)
// and an iPad's graphics went down the first time it was needed, at the
// first hole of a battle, taking the page with them. It also holds no more
// uniforms than that first version did: two arrays of HOLE_SLOTS.
const VERT_HEAD = 'varying vec3 vHolePos;';
const VERT_BODY = 'vHolePos = position;';
const FRAG_HEAD = `
varying vec3 vHolePos;
uniform vec4 uHoles[${HOLE_SLOTS}];
uniform vec4 uHoleNorm[${HOLE_SLOTS}];
uniform int uHoleN;
`;
// Only the plate that was struck: a slab as thick as the hole is wide, square
// to that plate, so the far side of her is still there. Ragged, not a disc --
// lobes of its own for every hole, seeded off where it is -- and drawn out
// along a direction of its own in the plate, so none is a circle and no two
// are alike. What is behind it is the inside of a steel box (see holeNear).
const FRAG_CUT = `
  for (int i = 0; i < ${HOLE_SLOTS}; i++) {
    if (i >= uHoleN) break;
    vec4 h = uHoles[i];
    vec3 hn = uHoleNorm[i].xyz;
    vec3 d = vHolePos - h.xyz;
    float r = abs(h.w);
    float off = dot(d, hn);
    vec3 p = d - hn * off;
    float d2 = dot(p, p);
    if (h.w > 0.0 && d2 < r * r * 6.0 && abs(off) < max(0.9, r * 0.6) + uHoleNorm[i].w) {
      vec3 u = p / max(sqrt(d2), 1e-3);
      float s = fract(h.x * 0.137 + h.z * 0.071 + h.y * 0.29) * 6.2832;
      float lobe = sin(u.x * 5.0 + s) * sin(u.y * 4.0 + s * 1.7) * sin(u.z * 6.0 + s * 2.3)
        + 0.45 * sin(u.x * 11.0 + u.z * 9.0 + s * 3.1) * sin(u.y * 7.0 + s * 0.6);
      vec3 ax = normalize(cross(hn, vec3(sin(s), 0.37, cos(s))) + vec3(1e-4));
      float along = dot(u, ax);
      // Out past the hole by its lip: the plate round it is drawn torn and
      // bent in by Plating.ring, in place of the flat plate cut away here.
      // (1.2 is LIP in plating.js.)
      float rr = r * (1.0 + 0.24 * lobe) * (1.0 + 0.5 * along * along) * 1.2;
      if (d2 < rr * rr) discard;
    }
  }
`;

// The inside of her plating, darkened only where it is seen through a hole:
// a cone opening inward from each hole, square to the plate that was struck,
// so the far side of her and the frames fore and aft of it are in shadow and
// everything else on her is exactly the paint it was. Same shape as FRAG_CUT
// (see the note on the iPad above): one loop, branches, nothing else.
const FRAG_SHADE = `
  float holeShade = 1.0;
  for (int i = 0; i < ${HOLE_SLOTS}; i++) {
    if (i >= uHoleN) break;
    vec4 h = uHoles[i];
    vec3 hn = uHoleNorm[i].xyz;
    vec3 d = vHolePos - h.xyz;
    float r = abs(h.w);
    float off = dot(d, hn);
    if (off < 0.5) {
      vec3 p = d - hn * off;
      float reach = r * 2.2 + 1.0 - off * 0.45;
      float lat = sqrt(dot(p, p));
      if (lat < reach) holeShade = min(holeShade, mix(0.17, 1.0, smoothstep(reach * 0.55, reach, lat)));
    }
  }
  gl_FragColor.rgb *= holeShade;
`;

/** The lining of each of her materials, per set of holes it is shaded by. */
const LININGS = new WeakMap();
const NO_HOLES = {};

/**
 * The inside face of a plate: the same paint as its outside, drawn on its
 * back face. It used to be one flat near-black for every plate on her, put on
 * the whole ship at her first hole -- and every face of a model whose
 * triangles were wound the wrong way, or that was only ever drawn from one
 * side, turned black with it: patches of her deck, her turrets and her
 * superstructure went out like lights the moment she was first holed. In her
 * own paint such a face looks as it did before; only the inside of her seen
 * through a hole is put in shadow (see FRAG_SHADE).
 */
function liningOf(mat, U) {
  if (!mat) return mat;
  const base = (mat.userData && mat.userData.paint) || mat;
  if (base.isShaderMaterial || base.isRawShaderMaterial) return base;
  const key = U || NO_HOLES;
  let per = LININGS.get(base);
  if (!per) { per = new WeakMap(); LININGS.set(base, per); }
  if (per.has(key)) return per.get(key);
  const m = cloneMaterial(base);
  m.side = THREE.BackSide;
  // Pushed back a little in depth, so where a plate is drawn from both sides
  // the paint seen from outside wins the tie and the lining shows only where
  // that paint has been cut away.
  m.polygonOffset = true;
  m.polygonOffsetFactor = 2;
  m.polygonOffsetUnits = 6;
  m.userData = { ...(m.userData || {}), inside: true, lining: true };
  if (U) {
    const prev = base.onBeforeCompile;
    const prevKey = base.customProgramCacheKey ? base.customProgramCacheKey() : '';
    m.onBeforeCompile = (shader, renderer) => {
      if (prev && prev !== THREE.Material.prototype.onBeforeCompile) prev.call(m, shader, renderer);
      Object.assign(shader.uniforms, U);
      shader.vertexShader = shader.vertexShader
        .replace('#include <common>', `#include <common>\n${VERT_HEAD}`)
        .replace('#include <begin_vertex>', `#include <begin_vertex>\n${VERT_BODY}`);
      shader.fragmentShader = shader.fragmentShader
        .replace('#include <common>', `#include <common>\n${FRAG_HEAD}`)
        .replace('#include <tonemapping_fragment>', `${FRAG_SHADE}\n#include <tonemapping_fragment>`);
    };
    m.customProgramCacheKey = () => `lining1|${prevKey}`;
  }
  per.set(key, m);
  return m;
}

/**
 * What is inside her (her bulkheads, decks and machinery), in the same shadow
 * her lining is in where it is looked at through a hole: no light gets in there
 * but what comes by the hole. Her own copies, put on once, at her first.
 */
const DARK = new WeakMap();
export function darkInside(meshes, U) {
  if (!U) return;
  for (const q of meshes) {
    const mesh = q.mesh || q;
    if (!mesh || !mesh.material || mesh.userData.darkened) continue;
    mesh.userData.darkened = true;
    const wrap = (src) => {
      if (!src || src.isShaderMaterial || src.isRawShaderMaterial) return src;
      let per = DARK.get(src);
      if (!per) DARK.set(src, (per = new WeakMap()));
      if (per.has(U)) return per.get(U);
      const m = cloneMaterial(src);
      const prev = src.onBeforeCompile;
      const prevKey = src.customProgramCacheKey ? src.customProgramCacheKey() : '';
      m.onBeforeCompile = (shader, renderer) => {
        if (prev && prev !== THREE.Material.prototype.onBeforeCompile) prev.call(m, shader, renderer);
        Object.assign(shader.uniforms, U);
        shader.vertexShader = shader.vertexShader
          .replace('#include <common>', `#include <common>\n${VERT_HEAD}`)
          .replace('#include <begin_vertex>', `#include <begin_vertex>\n${VERT_BODY}`);
        shader.fragmentShader = shader.fragmentShader
          .replace('#include <common>', `#include <common>\n${FRAG_HEAD}`)
          .replace('#include <tonemapping_fragment>', `${FRAG_SHADE}\n#include <tonemapping_fragment>`);
      };
      m.customProgramCacheKey = () => `dark1|${prevKey}`;
      m.userData = { ...(m.userData || {}), perShip: true };
      per.set(U, m);
      return m;
    };
    mesh.material = Array.isArray(mesh.material) ? mesh.material.map(wrap) : wrap(mesh.material);
  }
}

/**
 * A ray meets her plating from outside only, as it did before the insides of
 * her plates were drawn: what a layer sees down his sight, or what a click
 * lands on, is her side and not the back of the plate he is standing behind.
 */
function rayOutside(rc, out) {
  const ms = Array.isArray(this.material) ? this.material : [this.material];
  const was = ms.map((m) => m && m.side);
  for (const m of ms) if (m && m.userData && m.userData.raySide != null) m.side = m.userData.raySide;
  try { THREE.Mesh.prototype.raycast.call(this, rc, out); } finally { ms.forEach((m, i) => { if (m) m.side = was[i]; }); }
}

/**
 * The inside face of every piece of her plating, in her own paint.
 *
 * Put on the whole of her the first time she is opened, not only on the
 * plates near the hole. Looked into at an angle, a hole shows the far side of
 * her and the plates fore and aft of it -- and wherever those had no inside
 * drawn, the eye went straight out through her into the sea beyond. It is one
 * plain, unlit mesh of back faces per piece, sharing her geometry, so a plate
 * taken out of her plating is taken out of its lining too.
 */
export function lineInside(meshes, U = null) {
  for (const m of meshes) {
    const mesh = m.mesh || m;
    if (!mesh || !mesh.geometry || mesh.userData.lined) continue;
    mesh.userData.lined = true;
    const mm = mesh.material;
    const inner = new THREE.Mesh(mesh.geometry,
      Array.isArray(mm) ? mm.map((q) => liningOf(q, U)) : liningOf(mm, U));
    inner.userData.inside = true;
    inner.raycast = () => {};
    inner.renderOrder = mesh.renderOrder;
    inner.castShadow = false;
    inner.receiveShadow = false;
    mesh.add(inner);
    showWhenReady(inner);
  }
}

/**
 * Give every piece of her plating its own copy of its material with the
 * holes cut in, and hand back the list they are cut from.
 */
export function holePlating(parts) {
  const U = {
    uHoles: { value: Array.from({ length: HOLE_SLOTS }, () => new THREE.Vector4()) },
    uHoleNorm: { value: Array.from({ length: HOLE_SLOTS }, () => new THREE.Vector4()) },
    uHoleN: { value: 0 },
  };
  const made = new Map();
  const wrap = (src) => {
    if (!src || src.isShaderMaterial || src.isRawShaderMaterial) return src;
    if (made.has(src)) return made.get(src);
    const m = cloneMaterial(src);
    const prev = src.onBeforeCompile;
    const prevKey = src.customProgramCacheKey ? src.customProgramCacheKey() : '';
    m.onBeforeCompile = (shader, renderer) => {
      if (prev && prev !== THREE.Material.prototype.onBeforeCompile) prev.call(m, shader, renderer);
      Object.assign(shader.uniforms, U);
      shader.vertexShader = shader.vertexShader
        .replace('#include <common>', `#include <common>\n${VERT_HEAD}`)
        .replace('#include <begin_vertex>', `#include <begin_vertex>\n${VERT_BODY}`);
      shader.fragmentShader = shader.fragmentShader
        .replace('#include <common>', `#include <common>\n${FRAG_HEAD}`)
        .replace(/void main\(\) \{/, `void main() {\n${FRAG_CUT}`);
    };
    m.customProgramCacheKey = () => `holes6|${prevKey}`;
    // Hers alone already, so nothing that wants a ship's own copy of her
    // paint (see markable in pieces.js) copies it again and loses the holes.
    m.userData = { ...(m.userData || {}), holed: true, perShip: true, paint: src };
    made.set(src, m);
    return m;
  };
  // Ready, but not put on her: a plate with no hole near it is drawn with
  // her own paint as it always was. A shader that can throw a fragment away
  // turns off the trick a phone or tablet's graphics chip uses to skip
  // everything hidden behind something nearer -- on every plate it is on --
  // and drawing both faces of a plate doubles what is left. Across the whole
  // of every hull in a battle that was more than an iPad would carry, and it
  // took the picture away. So the holes go on the pieces of her plating
  // within reach of a hole, and only when there is one.
  const pieces = parts.map((p) => ({
    mesh: p.mesh || p,
    lo: Number.isFinite(p.minZ) ? p.minZ : -Infinity,
    hi: Number.isFinite(p.maxZ) ? p.maxZ : Infinity,
    holed: false,
  }));
  for (const q of pieces) {
    const mm = q.mesh.material;
    for (const m of Array.isArray(mm) ? mm : [mm]) wrap(m);
  }
  const holeNear = (z, r) => {
    const reach = r * 2.7 + 1;
    for (const q of pieces) {
      if (q.holed || z + reach < q.lo || z - reach > q.hi) continue;
      q.holed = true;
      const mesh = q.mesh;
      mesh.material = Array.isArray(mesh.material) ? mesh.material.map(wrap) : wrap(mesh.material);
      mesh.raycast = rayOutside;
    }
    // And the inside of all of her, seen through it, in shadow there
    // rather than the sea beyond her. See lineInside.
    lineInside(pieces, U);
  };
  return {
    U,
    list: [],
    /** Her plating's holed materials, each with a geometry it is drawn on, for compiling ahead. */
    // And each as it is once she has been scorched (markable in pieces.js
    // gives a plate her own copy of its paint, coloured per vertex) and
    // holed after; and the lining of her seen through a hole, both ways --
    // each its own shader, and each compiled the first time a hole or a
    // blast needed it, which after an atomic burst was every ship at once.
    warm: pieces.flatMap((q) => {
      const mm = q.mesh.material;
      const geo = q.mesh.geometry;
      return (Array.isArray(mm) ? mm : [mm]).flatMap((m) => {
        const holed = made.get(m) || m;
        const out = [[geo, holed], [geo, liningOf(holed, U)]];
        if (m && !m.vertexColors && !m.isShaderMaterial && !m.isRawShaderMaterial && !m.userData?.perShip) {
          const vc = cloneMaterial(m);
          vc.userData.perShip = true;
          vc.vertexColors = true;
          const vh = wrap(vc);
          out.push([geo, vh], [geo, liningOf(vh, U)]);
        }
        return out.filter(([, x]) => x);
      });
    }),
    /**
     * Where her plate has been driven in and torn open (platefit.js): nothing
     * is cut there, since it is her own plate that is open, but what is seen
     * through it is in shadow, and nothing stands on it. The list marks it by
     * a ninth number, and the shaders by a radius under nought.
     */
    open(x, y, z, r, nx, ny, nz, thick = 0.02) {
      const list = this.list;
      list.push([x, y, z, r, nx, ny, nz, thick, 1]);
      while (list.length > 96) list.shift();
      lineInside(pieces, U);
      this.show();
    },
    show() {
      const list = this.list;
      const n = Math.min(list.length, HOLE_SLOTS);
      // The biggest and the newest: a machine gun's dents never put the light
      // on in a torpedo's hole.
      let use = list.map((h, i) => [h, h[3] + (i / list.length) * 1.5, i]);
      if (list.length > n) use = use.sort((a, b) => b[1] - a[1]).slice(0, n).sort((a, b) => a[2] - b[2]);
      use.forEach(([h], i) => {
        U.uHoles.value[i].set(h[0], h[1], h[2], h[8] ? -h[3] : h[3]);
        U.uHoleNorm.value[i].set(h[4], h[5], h[6], h[7]);
      });
      U.uHoleN.value = n;
    },
    /**
     * A hole at (x, y, z) in her plating's own frame, `r` across the middle,
     * in a plate facing (nx, ny, nz) that is `thick` metres of steel.
     */
    add(x, y, z, r, nx = 0, ny = 1, nz = 0, thick = 0.02) {
      const list = this.list;
      const l = Math.hypot(nx, ny, nz) || 1;
      list.push([x, y, z, r, nx / l, ny / l, nz / l, thick]);
      holeNear(z, r);
      const n = Math.min(list.length, HOLE_SLOTS);
      const from = list.length - n;
      for (let i = 0; i < n; i++) {
        const h = list[from + i];
        U.uHoles.value[i].set(h[0], h[1], h[2], h[3]);
        U.uHoleNorm.value[i].set(h[4], h[5], h[6], h[7]);
      }
      U.uHoleN.value = n;
      // Past what the shaders hold, the oldest hole is handed back for the
      // caller to take out of her the old way, so it does not close up.
      return list.length > HOLE_SLOTS ? list[from - 1] : null;
    },
  };
}

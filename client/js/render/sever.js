// A ship cut in two.
//
// The simulation says where she parted and which side of it is still her (see
// cutHer in sim.js). What is drawn is the same ship twice: her own model,
// with everything on the far side of the tear not drawn, and a copy of it with
// everything on the near side not drawn -- which is the piece that went. The
// copy is let go into the sea where she was, with the way she had on her, and
// it settles and goes down on its own while she carries on without it.
//
// Not cut along a plane. Steel does not part along a line somebody ruled: the
// tear wanders a few metres either way of where the stem went in, round the
// frames and along the seams, so each fragment of her is kept or dropped by a
// noise laid over her section -- and the copy keeps exactly what she drops, so
// the two pieces fit one another tooth for tooth until they drift apart.
//
// She is a closed shell with her insides built into her (see interior.js),
// so a hull cut open shows her decks, her bulkheads and her machinery in
// section. The inside face of her plating is drawn too, dark -- it is the
// unpainted, unlit inside of a steel box -- and the metal along the tear is
// burnt and torn, which is what makes it read as a break and not a cutaway.

import * as THREE from '../../../vendor/three.module.js';

const TMP = new THREE.Vector3();

const VERT_HEAD = /* glsl */`
uniform mat4 uCutInv;
varying vec3 vCutP;
`;

// Her own frame, whatever this piece of her is parented to: the tear is laid
// on the ship, not on the mounting a fragment happens to belong to.
const VERT_BODY = /* glsl */`
{
  vec4 cutP = vec4( transformed, 1.0 );
  #ifdef USE_INSTANCING
    cutP = instanceMatrix * cutP;
  #endif
  vCutP = ( uCutInv * modelMatrix * cutP ).xyz;
}
`;

const FRAG_HEAD = /* glsl */`
uniform float uCutZ;
uniform float uCutSide;
uniform float uCutJag;
uniform float uCutSeed;
uniform float uCutZ2;
uniform float uCutSeed2;
uniform float uCutBand;
uniform float uCutDeck;
varying vec3 vCutP;
float cutTear;
`;

// The noise the tear is drawn with, once a shader however many times the
// material has been torn: a piece of a ship that had already parted, blown
// apart again by her magazine, is cut twice, and each cut has its own
// uniforms but shares these.
const FRAG_FUNCS = /* glsl */`
#ifndef CUT_FUNCS
#define CUT_FUNCS
float cutHash( vec2 p ) { return fract( sin( dot( p, vec2( 127.1, 311.7 ) ) ) * 43758.5453 ); }
// Value noise, blended linearly rather than smoothly: torn steel has corners.
float cutNoise( vec2 p ) {
  vec2 i = floor( p );
  vec2 f = fract( p );
  float a = cutHash( i );
  float b = cutHash( i + vec2( 1.0, 0.0 ) );
  float c = cutHash( i + vec2( 0.0, 1.0 ) );
  float d = cutHash( i + vec2( 1.0, 1.0 ) );
  return mix( mix( a, b, f.x ), mix( c, d, f.x ), f.y );
}
// Where along her the tear is, at this point of her section: a long wander
// round the frames, and short teeth on top of it.
// \`seed\` picks a different tear, so two of them across the same ship do not
// run parallel to one another.
// Over her deck it goes straight up from where it is at the deck, but for
// small teeth: wandering there as well, it left lengths of her mast and her
// tower on the piece their own feet were not on, hanging in the air.
float cutLine( vec3 p, float z, float seed, float jag, float deck ) {
  float y = min( p.y, deck );
  vec2 q = vec2( p.x + y * 0.31, y - p.x * 0.17 ) + seed;
  float n = cutNoise( q * 0.32 ) * 0.62 + cutNoise( q * 1.35 + 7.1 ) * 0.38;
  float up = p.y > deck ? cutNoise( p.xy * 1.7 + seed ) - 0.5 : 0.0;
  return z + jag * ( n * 2.0 - 1.0 ) + min( 0.8, jag * 0.12 ) * up;
}
#endif
`;

const FRAG_CLIP = /* glsl */`
  cutTear = vCutP.z - cutLine( vCutP, uCutZ, uCutSeed, uCutJag, uCutDeck );
  if ( uCutBand > 0.5 ) {
    // A length of her torn out at both ends: only what lies between the two.
    float hiTear = cutLine( vCutP, uCutZ2, uCutSeed2, uCutJag, uCutDeck ) - vCutP.z;
    if ( cutTear < 0.0 || hiTear < 0.0 ) discard;
    cutTear = min( cutTear, hiTear );
  } else if ( uCutSide * cutTear < 0.0 ) discard;
`;

const FRAG_TINT = /* glsl */`
  // The inside of her plating: bare, unlit steel. Only on a material that
  // was drawn one-sided, whose back faces nobody had seen -- those are the
  // inside of her. A material she was already drawn double-sided with shows
  // both faces as her paint, and darkening its backs turned whole stretches
  // of a broken ship brown.
  #ifdef CUT_INSIDE
  if ( !gl_FrontFacing ) diffuseColor.rgb *= vec3( 0.34, 0.31, 0.29 );
  #endif
  // And the metal along the tear, burnt and rusted where it parted.
  {
    float edge = 1.0 - smoothstep( 0.0, 1.8, abs( cutTear ) );
    diffuseColor.rgb = mix( diffuseColor.rgb, diffuseColor.rgb * vec3( 0.36, 0.25, 0.18 ), edge * 0.85 );
  }
`;

/**
 * The uniforms one piece of her shares across every material it is drawn with.
 *
 * One tear at `z` keeping the `side` of it, or -- with `band` -- the length of
 * her between a tear at `z` and another at `z2`. `seed` and `seed2` choose
 * which way each tear wanders; a piece either side of a tear has to be given
 * the same seed for that tear, so the two fit tooth for tooth. `deck` is the
 * height of her weather deck, over which the tear goes straight up.
 */
export function cutUniforms(z, side, jag, { seed = 0, z2 = 0, seed2 = 0, band = false, deck = 1e4 } = {}) {
  return {
    uCutInv: { value: new THREE.Matrix4() },
    uCutZ: { value: z },
    uCutSide: { value: side },
    uCutJag: { value: jag },
    uCutSeed: { value: seed },
    uCutZ2: { value: z2 },
    uCutSeed2: { value: seed2 },
    uCutBand: { value: band ? 1 : 0 },
    uCutDeck: { value: deck },
  };
}

/**
 * A copy of `src` that draws only the piece of her on its side of the tear.
 * Returns null for a material the tear cannot be put into -- a hand-written
 * shader -- and the caller keeps or drops the whole object instead.
 */
/**
 * A copy of a material whose userData is copied plainly, not through JSON:
 * see cutMaterial for what the JSON round trip cost.
 */
export function cloneMaterial(src) {
  const ud = src.userData;
  src.userData = {};
  let m;
  try { m = src.clone(); } finally { src.userData = ud; }
  m.userData = { ...(ud || {}) };
  return m;
}

/** The material each cut material was made from. */
const CUT_FROM = new WeakMap();

/** How many tears a cut material already has in it. */
const CUT_DEPTH = new WeakMap();

/**
 * One tear's code and uniforms, named for the tear it is: the first keeps the
 * plain names, and every tear after it has its own, so a material torn twice
 * declares each of them once.
 */
const CUT_NAMES = /\b(uCut\w+|vCutP|cutTear)\b/g;
function nth(code, n) {
  return n ? code.replace(CUT_NAMES, (w) => `${w}_${n}`) : code;
}
function nthUniforms(U, n) {
  if (!n) return U;
  const out = {};
  for (const k of Object.keys(U)) out[`${k}_${n}`] = U[k];
  return out;
}

export function cutMaterial(src, U) {
  if (!src || src.isShaderMaterial || src.isRawShaderMaterial) return null;
  // Three copies a material's userData by writing it out as JSON and reading
  // it back, and anything in it that is itself a material or a texture gets
  // serialised whole on the way -- its pictures turned into data URLs. A cut
  // used to keep the material it was cut from in there, so cutting a ship
  // that had been cut before, or blowing one apart into a dozen pieces, spent
  // seconds encoding images nobody read: the magazine went up and the battle
  // stopped. The userData goes across as a plain shallow copy instead, and
  // where a cut came from is kept beside it.
  const ud = src.userData;
  const m = cloneMaterial(src);
  const prev = src.onBeforeCompile;
  const prevKey = src.customProgramCacheKey ? src.customProgramCacheKey() : '';
  // Which of its faces are her inside: the back of a one-sided material.
  // A tear in a material that already has one: the first was the inside of
  // her, so the second leaves that alone.
  const n = CUT_DEPTH.get(src) || 0;
  const inside = n ? false : src.side === THREE.FrontSide;
  m.side = THREE.DoubleSide;
  m.onBeforeCompile = (shader, renderer) => {
    if (prev && prev !== THREE.Material.prototype.onBeforeCompile) prev.call(m, shader, renderer);
    Object.assign(shader.uniforms, nthUniforms(U, n));
    if (inside) shader.fragmentShader = `#define CUT_INSIDE\n${shader.fragmentShader}`;
    shader.vertexShader = shader.vertexShader
      .replace('#include <common>', `#include <common>\n${nth(VERT_HEAD, n)}`)
      .replace('#include <project_vertex>', `#include <project_vertex>\n${nth(VERT_BODY, n)}`);
    shader.fragmentShader = shader.fragmentShader
      .replace('#include <common>', `#include <common>\n${FRAG_FUNCS}${nth(FRAG_HEAD, n)}`)
      .replace(/void main\(\) \{/, `void main() {\n${nth(FRAG_CLIP, n)}`)
      .replace('#include <color_fragment>', `#include <color_fragment>\n${nth(FRAG_TINT, n)}`);
  };
  CUT_DEPTH.set(m, n + 1);
  m.customProgramCacheKey = () => `sever${n}${inside ? 'i' : ''}|${prevKey}`;
  m.userData = { ...(ud || {}) };
  delete m.userData.cutFrom;
  CUT_FROM.set(m, CUT_FROM.get(src) || src);
  return m;
}

/** Every mesh under `root` back in the materials it had before any tear was put in them. */
export function uncut(root) {
  const was = (q) => CUT_FROM.get(q) || q;
  root.traverse((o) => {
    if (!o.userData.cutMat || !o.material) return;
    o.material = Array.isArray(o.material) ? o.material.map(was) : was(o.material);
    o.userData.cutMat = false;
  });
}

/**
 * A second copy of a piece already torn, torn by `U` instead: the materials it
 * was cut from, cut afresh, so no program is built that is not built already.
 */
export function recopy(piece, U) {
  const twin = cloneTree(piece);
  twin.traverse((o) => {
    if (!o.userData.cutMat || !o.material) return;
    const cut = (q) => cutMaterial(CUT_FROM.get(q) || q, U) || q;
    o.material = Array.isArray(o.material) ? o.material.map(cut) : cut(o.material);
    // (Its cut-down list of triangles, if it has one, is the first piece's to give back.)
    o.userData.trimGeo = false;
  });
  return twin;
}

/** A mesh with fewer triangles than this is drawn whole: see trimToCut. */
const TRIM_MIN = 400;

/**
 * Only the triangles of `o` that can be on the kept side of the tear, as a
 * geometry of its own sharing her vertices -- so a piece of her is not her
 * whole model drawn with all but a slice of it thrown away pixel by pixel.
 *
 * A ship blown into seven pieces by an atomic burst was seven of her, every
 * piece drawing her whole hull and casting all but its own length of it
 * aside in the fragment shader: six or seven times her triangles and her
 * pixels, for every ship near enough to the burst to be taken apart, for as
 * long as the pieces were afloat. The tear wanders at most `jag` either way
 * of where it is laid (see cutLine), so a triangle wholly further than that
 * from what is kept cannot have a pixel of it drawn: those are left out, and
 * what is drawn is what was drawn.
 *
 * `rel` is the mesh's own frame in the piece's (her own frame, where the
 * tear is laid); `cache` keeps each geometry's triangles' reach along her for
 * the other pieces of the same ship. Only a piece of her that is let go
 * should have this done: it is never moved about on itself again, which a
 * ship still afloat with her guns training and her radars turning would be.
 *
 * Not done in the frame she is blown apart, which has enough in it: the
 * meshes are put on a list (see cutTree) and worked a little a frame by
 * trimSome, each piece drawn whole until its turn comes.
 */
function trimToCut(o, rel, U, cache) {
  // Gone before its turn came: nothing to give it.
  let top = o;
  while (top.parent) top = top.parent;
  if (!top.isScene) return;
  if (!o.isMesh || o.isInstancedMesh || o.isSkinnedMesh || o.userData.trimGeo) return;
  const g = o.geometry;
  const pos = g && g.attributes.position;
  if (!pos || g.groups.length || Object.keys(g.morphAttributes).length) return;
  if (g.drawRange.start !== 0 || g.drawRange.count !== Infinity) return;
  const idx = g.index;
  const nTri = Math.floor((idx ? idx.count : pos.count) / 3);
  if (nTri < TRIM_MIN) return;
  // What is kept, along her: the tear laid at z, give or take its jag, and a
  // little over for her upperworks' small teeth and for rounding.
  const jag = U.uCutJag.value + 0.5;
  let lo = -Infinity, hi = Infinity;
  if (U.uCutBand.value > 0.5) { lo = U.uCutZ.value - jag; hi = U.uCutZ2.value + jag; }
  else if (U.uCutSide.value > 0) lo = U.uCutZ.value - jag;
  else hi = U.uCutZ.value + jag;
  const e = rel.elements;
  const key = `${e[2].toFixed(5)},${e[6].toFixed(5)},${e[10].toFixed(5)},${e[14].toFixed(3)}`;
  let per = cache.get(g);
  if (!per) cache.set(g, per = new Map());
  let zr = per.get(key);
  // Straight off the arrays where they are plain ones, which is nearly
  // always: through the accessors it was a tenth of a second a ship.
  const ia = idx && !idx.isInterleavedBufferAttribute ? idx.array : null;
  const corner = ia ? (k) => ia[k] : idx ? (k) => idx.getX(k) : (k) => k;
  if (!zr) {
    const zv = new Float32Array(pos.count);
    const r2 = e[2], r6 = e[6], r10 = e[10], r14 = e[14];
    if (!pos.isInterleavedBufferAttribute && !pos.normalized && pos.itemSize === 3) {
      const pa = pos.array;
      for (let i = 0, q = 0; i < pos.count; i++, q += 3) zv[i] = r2 * pa[q] + r6 * pa[q + 1] + r10 * pa[q + 2] + r14;
    } else {
      for (let i = 0; i < pos.count; i++) zv[i] = r2 * pos.getX(i) + r6 * pos.getY(i) + r10 * pos.getZ(i) + r14;
    }
    zr = new Float32Array(nTri * 2);
    for (let t = 0, k = 0; t < nTri; t++, k += 3) {
      const za = zv[corner(k)], zb = zv[corner(k + 1)], zc = zv[corner(k + 2)];
      zr[t * 2] = za < zb ? (za < zc ? za : zc) : (zb < zc ? zb : zc);
      zr[t * 2 + 1] = za > zb ? (za > zc ? za : zc) : (zb > zc ? zb : zc);
    }
    per.set(key, zr);
  }
  let n = 0;
  for (let t = 0; t < nTri; t++) if (zr[t * 2 + 1] >= lo && zr[t * 2] <= hi) n++;
  // Nearly all of it: not worth a geometry of its own.
  if (n > nTri * 0.85) return;
  const out = new (pos.count > 65535 ? Uint32Array : Uint16Array)(n * 3);
  let j = 0;
  for (let t = 0, k = 0; t < nTri; t++, k += 3) {
    if (!(zr[t * 2 + 1] >= lo && zr[t * 2] <= hi)) continue;
    out[j++] = corner(k);
    out[j++] = corner(k + 1);
    out[j++] = corner(k + 2);
  }
  const t2 = new THREE.BufferGeometry();
  for (const k of Object.keys(g.attributes)) t2.setAttribute(k, g.attributes[k]);
  t2.setIndex(new THREE.BufferAttribute(out, 1));
  if (!g.boundingSphere) g.computeBoundingSphere();
  t2.boundingSphere = g.boundingSphere.clone();
  if (g.boundingBox) t2.boundingBox = g.boundingBox.clone();
  t2.name = g.name;
  o.geometry = t2;
  o.userData.trimGeo = true;
}

/** A list of meshes to be cut down to their piece (see trimToCut), for one ship. */
export function trimQueue() {
  return { cache: new Map(), queue: [] };
}

/** Work a ship's list for `budget` milliseconds; true while there is more. */
export function trimSome(trim, budget) {
  if (!trim || !trim.queue.length) return false;
  const t0 = performance.now();
  do {
    const { o, rel, U } = trim.queue.shift();
    trimToCut(o, rel, U, trim.cache);
  } while (trim.queue.length && performance.now() - t0 < budget);
  if (!trim.queue.length) trim.cache.clear();
  return trim.queue.length > 0;
}

function queueTrim(root, o, U, trim) {
  // Its frame in the piece's, from its own and its parents' matrices
  // rather than their world ones, which a copy just made has not got.
  const rel = o.matrix.clone();
  for (let p = o.parent; p && p !== root; p = p.parent) rel.premultiply(p.matrix);
  trim.queue.push({ o, rel, U });
}

/** Put a piece's meshes on the list to be cut down to it (see cutTree), for one made off another. */
export function trimLater(root, U, trim) {
  root.traverse((o) => {
    if (o.userData.cutMat && o.isMesh && !o.isInstancedMesh && !Array.isArray(o.material)) queueTrim(root, o, U, trim);
  });
}

/**
 * Put every material under `root` behind the tear. Anything that cannot be
 * cut is kept whole if it stands on this side of the tear and hidden if it
 * does not -- a searchlight's beam, mostly.
 *
 * With `trim` (see trimQueue: one for every piece of the one ship), each
 * piece's meshes are put on its list to be cut down to the triangles that
 * can show on it: see trimToCut, and only for a piece let go.
 */
export function cutTree(root, U, inside, skip, trim = null) {
  const inv = new THREE.Matrix4().copy(root.matrixWorld).invert();
  const at = new THREE.Vector3();
  root.traverse((o) => {
    if (skip && skip(o)) return;
    if (!o.material) return;
    const list = Array.isArray(o.material) ? o.material : [o.material];
    const cut = list.map((q) => cutMaterial(q, U));
    // A rail or a run of rigging is a line the length of her, and is torn
    // like her plating rather than kept or dropped whole.
    if (cut.every(Boolean) && (o.isMesh || o.isInstancedMesh || o.isLine)) {
      // A burnt-out turret has its own copy already; it is not shared, so it
      // can go, and the cut one keeps the burn.
      o.material = Array.isArray(o.material) ? cut : cut[0];
      o.userData.ownMat = true;
      o.userData.cutMat = true;
      if (trim && o.isMesh && !o.isInstancedMesh && !Array.isArray(o.material)) {
        queueTrim(root, o, U, trim);
      }
      return;
    }
    for (const q of cut) q && q.dispose();
    o.updateWorldMatrix(true, false);
    at.setFromMatrixPosition(o.matrixWorld).applyMatrix4(inv);
    if (!inside(at.z)) o.visible = false;
  });
}

/**
 * A copy of her, object for object, sharing her geometry and her materials.
 *
 * Not three's own clone: that copies every object's notes on itself through
 * JSON, and a mounting's notes point at its own gun cradle, which points back
 * at the mounting. The copy's notes are the original's, shared -- nothing
 * reads them off the piece that went.
 */
export function cloneTree(o) {
  const ud = o.userData;
  o.userData = {};
  let c;
  try { c = o.clone(false); } finally { o.userData = ud; }
  c.userData = { ...ud };
  for (const ch of o.children) c.add(cloneTree(ch));
  return c;
}

/** Every material under `root` that this file made. */
export function disposeCut(root) {
  root.traverse((o) => {
    // A piece's own cut-down copy of a geometry (see trimToCut): only its
    // list of triangles is its own; the vertices are still the ship's, and
    // three gives back every buffer a geometry lists when it is disposed.
    if (o.userData.trimGeo && o.geometry) {
      const g = o.geometry, attrs = g.attributes;
      g.attributes = {};
      try { g.dispose(); } finally { g.attributes = attrs; }
      o.userData.trimGeo = false;
    }
    if (!o.userData.cutMat || !o.material) return;
    for (const q of Array.isArray(o.material) ? o.material : [o.material]) q.dispose();
  });
}

/**
 * A copy of a ship's model with nothing on it that belongs to her as a ship
 * rather than as steel: her marker ring, her lights, anything drawn glowing.
 */
export function copyOf(view) {
  const group = view.group;
  const piece = cloneTree(group);
  const mi = group.children.indexOf(view.marker);
  if (mi >= 0 && piece.children[mi]) piece.remove(piece.children[mi]);
  const drop = [];
  piece.traverse((o) => {
    if (o.isLight) drop.push(o);
    else if (o.material && (o.material.isShaderMaterial
      || o.material.blending === THREE.AdditiveBlending)) drop.push(o);
  });
  for (const o of drop) if (o.parent) o.parent.remove(o);
  return piece;
}

/**
 * One cut: her own model torn at `z` (metres along her, her frame), keeping
 * the `keep` side (+1 forward of it, -1 abaft it), and the piece that went
 * adrift, if it is still to be seen.
 *
 * `motion` is how she was moving when it happened -- { v, h } -- or null when
 * the cut is being put on a ship that parted before we were watching, in
 * which case the piece is long gone and only she is drawn.
 */
/** A box in plan: centre, the way it points, and its half length and half beam. */
function box(x, z, h, hl, hb) {
  const ux = Math.sin(h), uz = Math.cos(h);
  return { x, z, ux, uz, vx: uz, vz: -ux, hl, hb };
}

/**
 * Whether two boxes in plan overlap, and if so the least way to part them:
 * `nx`, `nz` points from A toward B and `depth` is how far A has to go back
 * along it. Separating axes.
 */
function overlap(A, B) {
  const dx = B.x - A.x, dz = B.z - A.z;
  let best = Infinity, nx = 0, nz = 0;
  for (const [lx, lz] of [[A.ux, A.uz], [A.vx, A.vz], [B.ux, B.uz], [B.vx, B.vz]]) {
    const ra = A.hl * Math.abs(A.ux * lx + A.uz * lz) + A.hb * Math.abs(A.vx * lx + A.vz * lz);
    const rb = B.hl * Math.abs(B.ux * lx + B.uz * lz) + B.hb * Math.abs(B.vx * lx + B.vz * lz);
    const d = dx * lx + dz * lz;
    const over = ra + rb - Math.abs(d);
    if (over <= 0) return null;
    if (over < best) { best = over; const sg = d >= 0 ? 1 : -1; nx = lx * sg; nz = lz * sg; }
  }
  return { depth: best, nx, nz };
}

export class Severance {
  constructor(view, z, keep, motion = null) {
    this.view = view;
    this.z = z;
    this.keep = keep;
    const cls = view.cls;
    this.len = cls.hull.length;
    // How far either way of the line the tear wanders: a few metres on a
    // destroyer, ten on a battleship.
    this.jag = Math.min(9, 1.5 + cls.hull.beam * 0.16);
    const group = view.group;
    group.updateMatrixWorld(true);
    this.U = cutUniforms(z, keep, this.jag, { deck: view.deckY });
    this.U.uCutInv.value.copy(group.matrixWorld).invert();
    // The piece that went, while it is still worth drawing.
    this.piece = null;
    if (motion && group.parent) {
      const piece = copyOf(view);
      group.parent.add(piece);
      piece.position.copy(group.position);
      piece.quaternion.copy(group.quaternion);
      piece.updateMatrixWorld(true);
      this.PU = cutUniforms(z, -keep, this.jag, { deck: view.deckY });
      this.PU.uCutInv.value.copy(piece.matrixWorld).invert();
      cutTree(piece, this.PU, (q) => -keep * (q - z) >= 0, null);
      // Which end of it is the broken one, in its own frame: the end that
      // was joined to her.
      const far = keep > 0 ? -this.len / 2 : this.len / 2;
      const mid = (far + z) / 2;
      // It turns about its own middle, not about hers: a bow pitched about a
      // point a hundred metres abaft it would be thrown into the air.
      const pivot = new THREE.Vector3(0, 0, mid);
      piece.localToWorld(pivot);
      // How big a piece of her it is, which decides how long it floats.
      const share = Math.abs(far - z) / this.len;
      this.drift = {
        t: 0,
        // Her way, carried on and lost to the water; and the push of the two
        // pieces parting, along her length.
        vx: Math.sin(motion.h) * motion.v * 0.6,
        vz: Math.cos(motion.h) * motion.v * 0.6,
        apart: -keep * (1.5 + this.len * 0.006),
        yaw: (Math.random() - 0.5) * 0.05,
        // Down by its broken end, which is open to the sea (a positive trim
        // puts her +z down); and over to one side.
        trimTo: Math.sign(z - mid) * (0.06 + 0.16 * (1 - share)),
        rollTo: (Math.random() < 0.5 ? -1 : 1) * (0.06 + Math.random() * 0.22),
        // Seconds to go under: a bow takes a minute or two, half a battleship
        // takes four or five.
        T: 50 + 260 * share * Math.min(1.4, this.len / 200),
        depth: 30 + this.len * 0.25,
        mid,
        pivot,
        y0: pivot.y,
        pitch0: piece.rotation.x,
        roll0: piece.rotation.z,
      };
      this.piece = piece;
    }
    // And her, from now on only her side of the tear.
    cutTree(group, this.U, (q) => keep * (q - z) >= 0, (o) => o === view.marker);
  }

  /**
   * Once a frame, after she has been posed: the tear follows her, and the
   * piece that went goes on drifting and settling.
   *
   * Returns the piece's broken end in the world, when there is one to make
   * water and smoke at, or null.
   */
  step(dt, others = null) {
    const group = this.view.group;
    group.updateMatrixWorld(true);
    this.U.uCutInv.value.copy(group.matrixWorld).invert();
    const p = this.piece;
    if (!p) return null;
    const D = this.drift;
    D.t += dt;
    const u = Math.min(1, D.t / D.T);
    // Her way comes off it, and it parts from her and keeps parting.
    const keepWay = Math.exp(-dt / 9);
    D.vx *= keepWay;
    D.vz *= keepWay;
    const h = p.rotation.y;
    const apart = D.apart * Math.exp(-D.t / 14);
    D.pivot.x += (D.vx + Math.sin(h) * apart) * dt;
    D.pivot.z += (D.vz + Math.cos(h) * apart) * dt;
    // And it is a solid thing: it is shoved aside by any hull it drifts into,
    // or that comes on into it, rather than passing through her.
    if (others) this.fend(others, h);
    // Settling: slowly while the air is in it, and then all at once.
    const ease = (x) => x * x * (3 - 2 * x);
    const lean = ease(Math.min(1, D.t / 40));
    D.pivot.y = D.y0 - D.depth * (u * 0.35 + u * u * u * 0.65) - lean * 1.5;
    p.rotation.order = 'YXZ';
    p.rotation.y += D.yaw * dt;
    // And at the end it stands on its broken end and goes.
    // (Never past what snaps a hull in two: see SNAP in rupture.js.)
    const plunge = u * u * 3.2;
    p.rotation.x = THREE.MathUtils.clamp(D.pitch0 + D.trimTo * (lean + plunge), -0.58, 0.58);
    p.rotation.z = D.roll0 + D.rollTo * lean * (1 + u);
    // Put back so that its middle is where the pivot is.
    const off = TMP.set(0, 0, D.mid).applyEuler(p.rotation);
    p.position.copy(D.pivot).sub(off);
    p.updateMatrixWorld(true);
    this.PU.uCutInv.value.copy(p.matrixWorld).invert();
    if (u >= 1) {
      this.dropPiece();
      return null;
    }
    return { piece: p, z: this.z, u };
  }

  /**
   * Keep the piece out of every hull afloat, her own included: each is a box
   * in plan, length by beam, and the piece is pushed out of any it overlaps
   * along the way it overlaps least, losing its way into her.
   */
  fend(others, h) {
    const D = this.drift;
    const half = Math.abs((this.keep > 0 ? -this.len / 2 : this.len / 2) - this.z) / 2;
    const P = box(D.pivot.x, D.pivot.z, h, half, this.view.cls.hull.beam * 0.45);
    for (const v of others) {
      if (!v || !v.group || !v.group.visible || !v.cls || v.going) continue;
      const g = v.group;
      const L = v.cls.hull.length / 2;
      // Only what is left of her, if she has lost a piece herself.
      let lo = -L, hi = L;
      if (v.severed) { if (v.severed.keep > 0) lo = v.severed.z; else hi = v.severed.z; }
      const mid = (lo + hi) / 2;
      const hv = g.rotation.y;
      const Q = box(g.position.x + Math.sin(hv) * mid, g.position.z + Math.cos(hv) * mid, hv,
        (hi - lo) / 2, v.cls.hull.beam * 0.45);
      const hit = overlap(P, Q);
      if (!hit) continue;
      // Out of her, all of the way: it is wreckage and she is a ship.
      D.pivot.x -= hit.nx * hit.depth;
      D.pivot.z -= hit.nz * hit.depth;
      P.x -= hit.nx * hit.depth;
      P.z -= hit.nz * hit.depth;
      const into = D.vx * hit.nx + D.vz * hit.nz;
      if (into > 0) { D.vx -= hit.nx * into * 1.3; D.vz -= hit.nz * into * 1.3; }
      // And it stops parting along its length into her.
      D.apart *= 0.9;
    }
  }

  /** The piece is under. Nothing of it is left to draw. */
  dropPiece() {
    if (!this.piece) return;
    if (this.piece.parent) this.piece.parent.remove(this.piece);
    disposeCut(this.piece);
    this.piece = null;
  }

  dispose() {
    this.dropPiece();
  }
}

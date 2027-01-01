// What stands over the sea, in the sea.
//
// The water mirrors the sky and its cloud by itself (ocean.js), but a ship or an
// island was never in it: she stood on the sea like a cut-out on a table. Here
// the few nearest ships and the land are drawn once more, from where the eye
// would be if it were as far under the surface as it is over it, into a small
// picture of their own, and the sea lays that over the sky it mirrors. How it is
// broken up is the sea's doing: every wave looks the picture up along the way it
// throws the light, so a calm holds the whole ship and a chop only streaks of her.
//
// What keeps it cheap: half the frame's size or less and no antialiasing (it is
// only ever seen through waves); the coarse copies lod.js has made, chosen for that
// size, and nothing under a pixel of it; only ships big enough in it to be told;
// no sea, sky, smoke or effects; and last frame's shadows. It is drawn only under
// the finishing chain (High and the Ultras), where what is drawn into a target
// uses the very shaders the frame does, so nothing is compiled for it.
import * as THREE from '../../../vendor/three.module.js';
import { renderCulled } from './pixelcull.js';

/** By preset: its size against the frame's, the most ships in it, and one frame in how many it is drawn. */
export const MIRROR_GRADES = {
  ultra: { scale: 0.45, ships: 5, every: 1 },
  high: { scale: 0.36, ships: 3, every: 2 },
  lite: { scale: 0.3, ships: 3, every: 4 },
};
/** How far below the still water the picture is cut off: the sea is a wave's height out, and must not show a gap. */
const UNDER = 0.6;
/** Smaller than this in it (pixels of masthead) and she is left out. */
const LEAST = 5;

const V = new THREE.Vector3(), V2 = new THREE.Vector2(), F = new THREE.Vector3(), U = new THREE.Vector3();
const PLANE = new THREE.Plane(), CLIP = new THREE.Vector4(), Q = new THREE.Vector4(), WAS = new THREE.Color();

/** Put `cam` where `eye` is seen in a flat sea, cutting off what is under it. */
export function mirrorCamera(cam, eye, under = UNDER) {
  eye.updateMatrixWorld();
  const m = eye.matrixWorld.elements;
  V.set(m[12], -m[13], m[14]);
  F.set(-m[8], m[9], -m[10]);
  U.set(m[4], -m[5], m[6]);
  cam.position.copy(V);
  cam.up.copy(U);
  cam.lookAt(V.x + F.x, V.y + F.y, V.z + F.z);
  cam.near = eye.near; cam.far = eye.far; cam.fov = eye.fov; cam.aspect = eye.aspect; cam.zoom = eye.zoom;
  cam.updateMatrixWorld();
  cam.projectionMatrix.copy(eye.projectionMatrix);
  // The near plane laid along the water (Lengyel): only the depth is changed by it.
  PLANE.setComponents(0, 1, 0, under).applyMatrix4(cam.matrixWorldInverse);
  CLIP.set(PLANE.normal.x, PLANE.normal.y, PLANE.normal.z, PLANE.constant);
  const p = cam.projectionMatrix.elements;
  Q.set((Math.sign(CLIP.x) + p[8]) / p[0], (Math.sign(CLIP.y) + p[9]) / p[5], -1, (1 + p[10]) / p[14]);
  CLIP.multiplyScalar(2 / CLIP.dot(Q));
  p[2] = CLIP.x; p[6] = CLIP.y; p[10] = CLIP.z + 1; p[14] = CLIP.w;
  cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
  return cam;
}

export class SeaMirror {
  constructor(renderer, scene, ocean, grade = MIRROR_GRADES.high) {
    this.renderer = renderer;
    this.scene = scene;
    this.ocean = ocean;
    this.grade = grade;
    this.camera = new THREE.PerspectiveCamera();
    this.camera.matrixAutoUpdate = true;
    this.rt = new THREE.WebGLRenderTarget(4, 4, {
      type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter,
    });
    this.hidden = [];
    this.turn = 0;
    const m = ocean.material;
    m.uniforms.uMirror.value = this.rt.texture;
    m.defines.MIRROR = '';
    m.needsUpdate = true;
    this.sizes = new WeakMap();
  }

  /** How long she is, half: read once. */
  reachOf(g) {
    let r = this.sizes.get(g);
    if (r === undefined) {
      const s = new THREE.Box3().setFromObject(g).getSize(V);
      r = Math.min(200, Math.max(s.x, s.z) / 2) || 0;
      if (r > 0) this.sizes.set(g, r);
    }
    return r;
  }

  /** The nearest few that can be told in it. `k`: pixels of it a metre covers at a metre. */
  choose(roots, eye, k) {
    const out = [];
    for (const g of roots) {
      if (!g || !g.visible) continue;
      const r = this.reachOf(g), d = Math.max(1, Math.hypot(g.position.x - eye.x, g.position.y - eye.y, g.position.z - eye.z) - r);
      if (r > 0 && r * 0.35 * k / d > LEAST) out.push({ g, d });
    }
    out.sort((a, b) => a.d - b.d);
    return out.slice(0, this.grade.ships).map((o) => o.g);
  }

  /** Everything but `keep`, its forebears and the lights, put out of sight. */
  hide(node, keep, above) {
    for (const c of node.children) {
      if (!c.visible || c.isLight || keep.has(c)) continue;
      if (above.has(c)) this.hide(c, keep, above);
      else { c.visible = false; this.hidden.push(c); }
    }
  }

  /**
   * Draw it. Last thing before the frame, once everything stands where it will.
   * @param roots the ships and guns
   * @param land  the ground, always in it
   * @param o.off    nothing to be seen in it (the eye is under the sea)
   * @param o.shadow the sun's (sunshadow.js): until its map is on the card nothing that reads it may be drawn
   * @returns whether there was anything to draw; the scene's matrices are up to date if so
   */
  render(eye, roots, land = [], { off = false, shadow = null } = {}) {
    const u = this.ocean.material.uniforms, r = this.renderer;
    const size = r.getDrawingBufferSize(V2), w = Math.max(4, Math.round(size.x * this.grade.scale)), h = Math.max(4, Math.round(size.y * this.grade.scale));
    const k = h / 2 * eye.projectionMatrix.elements[5];
    const at = eye.position;
    const cast = shadow?.sun.shadow.map?.depthTexture;
    if (shadow && !(cast && r.properties.get(cast).__webglTexture)) off = true;
    const keep = new Set(off || at.y < 0.3 ? [] : [...this.choose(roots, at, k), ...land.filter((g) => g && g.visible)]);
    u.uMirrorK.value = keep.size ? k : 0;
    if (!keep.size) { this.turn = 0; return false; }
    // Between times the last one does: it is looked up by the way it was seen from, so it stays where
    // it was on the sea however he has moved since.
    if (this.turn++ % this.grade.every && this.rt.width === w && this.rt.height === h) { u.uMirrorK.value = k; return false; }
    if (this.rt.width !== w || this.rt.height !== h) this.rt.setSize(w, h);
    const cam = mirrorCamera(this.camera, eye);
    u.uMirrorVP.value.multiplyMatrices(eye.projectionMatrix, cam.matrixWorldInverse);

    const above = new Set();
    for (const g of keep) for (let p = g.parent; p && p !== this.scene; p = p.parent) above.add(p);
    this.hide(this.scene, keep, above);
    for (const g of keep) for (const c of g.children) if (c.visible && c.material?.isMeshBasicMaterial && c.material.transparent) { c.visible = false; this.hidden.push(c); }
    const sh = r.shadowMap, due = sh.needsUpdate, was = r.getRenderTarget(), back = this.scene.background, alpha = r.getClearAlpha(), clear = r.autoClear;
    r.getClearColor(WAS);
    try {
      sh.needsUpdate = false;
      this.scene.background = null;
      r.autoClear = true;
      r.setClearColor(0x000000, 0);
      r.setRenderTarget(this.rt);
      renderCulled(r, this.scene, cam, null, h);
    } finally {
      r.setRenderTarget(was);
      r.setClearColor(WAS, alpha);
      r.autoClear = clear;
      this.scene.background = back;
      sh.needsUpdate = due;
      for (const c of this.hidden) c.visible = true;
      this.hidden.length = 0;
    }
    return true;
  }

  dispose() {
    const m = this.ocean.material;
    delete m.defines.MIRROR;
    m.uniforms.uMirror.value = null;
    m.uniforms.uMirrorK.value = 0;
    m.needsUpdate = true;
    this.rt.dispose();
  }
}

/** For the sea's fragment shader. */
export const MIRROR_GLSL = /* glsl */`
#ifdef MIRROR
uniform sampler2D uMirror;
uniform mat4 uMirrorVP;
uniform float uMirrorK;   // pixels of it a metre covers at a metre off; nought when there is nothing in it
vec4 mirrorLook(vec3 at, float lod) {
  vec4 p = uMirrorVP * vec4(at, 1.0);
  vec2 t = p.xy / p.w * 0.5 + 0.5;
  // Off the edge of the picture there is only sky to go on.
  vec2 e = smoothstep(vec2(-0.02), vec2(0.03), t) * smoothstep(vec2(1.02), vec2(0.97), t);
  return p.w > 0.0 ? textureLod(uMirror, t, lod) * (e.x * e.y) : vec4(0.0);
}
// What stands in the way of the sky thrown back along r from here: its colour, and how much of the sky it hides.
vec4 mirrored(vec3 at, vec3 r, float sig, float far) {
  if (uMirrorK <= 0.0) return vec4(0.0);
  // How far off it stands is not known. A ship's side is a few metres away, her
  // masts some tens, and what is seen from far away is far from the water too.
  float D = 16.0 + 0.05 * far;
  r.y = max(abs(r.y), 0.012);
  float lod = clamp(log2(1.0 + sig * D * uMirrorK / far * 1.2), 0.0, 6.0);
  // The waves inside the pixel throw it up and down a good deal further than
  // from side to side: a light on rough water is a road, not a round patch.
  vec3 up = vec3(0.0, sig * D * 1.3, 0.0);
  vec3 p = at + r * D;
  return mirrorLook(p + up * 0.2, lod + 0.2) * 0.55 + mirrorLook(p + up * 1.7, lod + 0.6) * 0.45;
}
#endif
`;

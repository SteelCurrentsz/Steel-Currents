// The sun's shadows: a turret's on her deck, a bridge's on her funnel, one
// ship's upperworks on the next.
//
// One map for all of it, laid tight round the ship the camera is on and what
// stands beside her, so its texels are a hand or two across even at a thousand
// a side. Whatever is further off has none; it would be too small to see.
//
// What keeps it cheap:
//  - A piece that would cover less than a couple of texels throws no shadow, and
//    a big one is drawn with the coarsest copy of itself (lod.js) nobody could
//    tell by its shadow: `castFrustum` in pixelcull.js.
//  - The map is drawn every other frame, or every third. In between it is carried along with the
//    ship it was drawn round, heave, roll and all, so her shadows never slide on
//    her.
//  - Sixteen bits of depth over only as deep as the box is, and one byte of the
//    colour nobody reads: 3 MB at 1024 and 12 at 2048, where three.js's own
//    would be 8 and 32.
import * as THREE from '../../../vendor/three.module.js';
import { castFrustum } from './pixelcull.js';
import { GPU } from './gpusafe.js';
import { getSettings } from '../settings.js';

// Where the box ends the shadow goes out softly, not along a line.
{
  const K = THREE.ShaderChunk, was = 'return mix( 1.0, shadow, shadowIntensity );', at = K.shadowmap_pars_fragment.indexOf(was);
  if (at > 0 && !K.shadowmap_pars_fragment.includes('shadowRim')) {
    K.shadowmap_pars_fragment = `${K.shadowmap_pars_fragment.slice(0, at)}vec2 shadowRim = smoothstep( vec2( 0.0 ), vec2( 0.05 ), shadowCoord.xy ) * smoothstep( vec2( 0.0 ), vec2( 0.05 ), 1.0 - shadowCoord.xy );
			return mix( 1.0, shadow, shadowIntensity * shadowRim.x * shadowRim.y );${K.shadowmap_pars_fragment.slice(at + was.length)}`;
  }
}

/** How big a map each preset has, how far it may reach, every how many frames it is drawn, and how many texels in radius a thing must be to throw one, and how true its copy (0.4 is a texel out). */
export const SHADOW_GRADES = {
  1024: { size: 1024, most: 170, every: 3, least: 3, truth: 0.5 },
  2048: { size: 2048, most: 260, every: 2, least: 2.2, truth: 0.7 },
  ultra: { size: 2048, most: 300, every: 1, least: 1.6, truth: 0.9 },
};
/** The one a preset asks for, or null: none if he has turned shadows off, or on a card that has let go of the page twice. */
export function shadowGrade(q, s = getSettings()) {
  if (!q.shadows || s.shadows === false || GPU.level > 1) return null;
  return SHADOW_GRADES[q.shadows] || null;
}
const TALL = 75;          // how high the highest mast stands over the sea
const A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3();
const M = new THREE.Matrix4();

export class SunShadow {
  /**
   * @param renderer the game's renderer
   * @param scene    the scene
   * @param camera   the one it is seen through
   * @param sun      its DirectionalLight, already standing where the sun is
   * @param grade    one of SHADOW_GRADES
   */
  constructor(renderer, scene, camera, sun, grade) {
    this.renderer = renderer;
    this.scene = scene;
    this.camera = camera;
    this.sun = sun;
    this.grade = grade;
    this.dir = sun.position.clone().normalize();
    // The box's own two ways across, as three.js will turn it.
    this.right = new THREE.Vector3().crossVectors(new THREE.Vector3(0, 1, 0), this.dir).normalize();
    this.up = new THREE.Vector3().crossVectors(this.dir, this.right);
    this.tagged = new WeakSet();
    this.clock = 0;
    this.frame = 0;
    this.half = 0;
    this.lead = null;                  // the ship it is laid round
    this.drawn = new THREE.Matrix4();  // where she was when it was drawn
    this.sent = new THREE.Matrix4();   // the shadow's own matrix then

    const n = grade.size, s = sun.shadow;
    s.mapSize.set(n, n);
    s.map = new THREE.WebGLRenderTarget(n, n, { format: THREE.RedFormat, type: THREE.UnsignedByteType, generateMipmaps: false });
    const d = s.map.depthTexture = new THREE.DepthTexture(n, n, THREE.UnsignedShortType);
    d.format = THREE.DepthFormat;
    d.compareFunction = THREE.LessEqualCompare;
    d.minFilter = d.magFilter = THREE.LinearFilter;
    s.radius = 1.4;
    castFrustum(s.getFrustum(), this);
    sun.castShadow = true;
    scene.add(sun.target);
    this.wake();
  }

  /** The renderer told of it (and told again if it has been built anew). */
  wake() {
    const sh = this.renderer.shadowMap;
    if (!sh.enabled || sh.autoUpdate) {
      sh.enabled = true;
      sh.type = THREE.PCFShadowMap;
      sh.autoUpdate = false;
    }
  }

  /**
   * What is solid casts one and what the sun lights takes them. Decals, glass,
   * smoke and anything drawn without bounds are left alone: they would only
   * shadow the plate they lie on.
   */
  tag(root, casts = true) {
    root?.traverse((o) => {
      if (!o.isMesh || this.tagged.has(o)) return;
      this.tagged.add(o);
      const m = Array.isArray(o.material) ? o.material[0] : o.material;
      if (!m || m.transparent || (m.polygonOffset && casts) || o.isSprite) return;
      if (o.frustumCulled === false && !o.isInstancedMesh && casts) return;
      if (casts) o.castShadow = true;
      if (m.isMeshStandardMaterial || m.isMeshLambertMaterial || m.isMeshPhongMaterial) o.receiveShadow = true;
    });
  }

  /**
   * Each frame, before drawing.
   * @param roots  the groups that throw shadows, each a ship or a gun
   * @param ground what only takes them
   */
  update(dt, roots, ground = []) {
    this.wake();
    if ((this.clock -= dt) <= 0) {
      this.clock = 0.5;
      for (const r of roots) this.tag(r);
      for (const g of ground) this.tag(g, false);
    }
    const s = this.sun.shadow;
    if (this.frame++ % this.grade.every) {
      // Carried along with her since it was drawn.
      if (this.lead) {
        this.lead.updateWorldMatrix(true, false);
        M.copy(this.lead.matrixWorld).invert().premultiply(this.drawn);
        s.matrix.multiplyMatrices(this.sent, M);
      }
      return;
    }
    this.aim(roots);
    this.renderer.shadowMap.needsUpdate = true;
  }

  /** Lay the box round what is looked at. */
  aim(roots) {
    const cam = this.camera, eye = cam.position, fwd = cam.getWorldDirection(A);
    const near = [];
    for (const g of roots) {
      if (!g || !g.visible) continue;
      const r = this.reachOf(g);
      if (!(r > 0)) continue;
      const to = B.copy(g.position).sub(eye), d = Math.max(0, to.length() - r);
      if (d > 1600) continue;
      const along = to.dot(fwd);
      // How far off the middle of the view she is, less her own size.
      const off = Math.max(0, Math.sqrt(Math.max(0, to.lengthSq() - along * along)) - r);
      if (along < -r) continue;
      near.push({ g, r, score: d + off * 1.5 - (g === this.lead ? 40 : 0) });
    }
    near.sort((a, b) => a.score - b.score);
    const most = this.grade.most;
    let half;
    const at = C;
    if (near.length && near[0].score < 1200) {
      const l = near[0];
      this.lead = l.g;
      at.copy(l.g.position);
      half = Math.min(l.r, most);
      // And as many of those beside her as there is room for, but never so many that her own go coarse.
      const cap = Math.min(most, Math.max(130, half * 1.3));
      for (let i = 1; i < near.length && i < 8; i++) {
        const o = near[i];
        if (o.score > 900) break;
        const d = Math.hypot(o.g.position.x - at.x, o.g.position.z - at.z);
        if (d + o.r <= half) continue;
        const grown = Math.max(half, (d + half + o.r) / 2);
        if (grown > cap) continue;
        const k = d > 0 ? (grown - half) / d : 0;
        at.x += (o.g.position.x - at.x) * k; at.z += (o.g.position.z - at.z) * k;
        half = grown;
      }
    } else {
      // Nothing afloat by: the ground before him.
      this.lead = null;
      half = 90;
      at.copy(eye).addScaledVector(fwd, 60);
    }
    // In steps, so it is not a new size every frame.
    half = Math.min(most, Math.ceil(half / 12) * 12);
    const cx = s2(this, half), texel = (half * 2) / this.grade.size;
    this.texel = texel;
    // Held to whole texels, so nothing crawls as she goes.
    const x = Math.round(at.dot(this.right) / texel) * texel, y = Math.round(at.dot(this.up) / texel) * texel, z = at.dot(this.dir);
    at.copy(this.right).multiplyScalar(x).addScaledVector(this.up, y).addScaledVector(this.dir, z);
    const sun = this.sun;
    sun.target.position.copy(at);
    sun.position.copy(at).addScaledVector(this.dir, cx);
    sun.target.updateMatrixWorld();
    sun.updateMatrixWorld();
    if (this.lead) { this.lead.updateWorldMatrix(true, false); this.drawn.copy(this.lead.matrixWorld); }
    sun.shadow.updateMatrices(sun);
    this.sent.copy(sun.shadow.matrix);
  }

  /** How far a ship or gun reaches from her middle, found once. */
  reachOf(g) {
    const u = g.userData;
    if (u.shadowReach) return u.shadowReach;
    const box = new THREE.Box3(), one = new THREE.Box3();
    g.updateWorldMatrix(true, true);
    g.traverse((o) => {
      if (!o.castShadow || !o.visible || !o.geometry || o.isInstancedMesh) return;
      if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
      if (o.geometry.boundingBox.isEmpty()) return;
      box.union(one.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld));
    });
    if (box.isEmpty()) return 0;
    const x = Math.max(box.max.x - g.position.x, g.position.x - box.min.x), z = Math.max(box.max.z - g.position.z, g.position.z - box.min.z);
    u.shadowReach = Math.min(400, Math.hypot(x, z) + 6);
    return u.shadowReach;
  }

  dispose() {
    const s = this.sun.shadow;
    castFrustum(null, this);
    try { s.map?.depthTexture?.dispose(); s.map?.dispose(); } catch { /* gone */ }
    s.map = null;
    this.sun.castShadow = false;
    this.sun.position.copy(this.dir).multiplyScalar(3000);
    this.sun.target.position.set(0, 0, 0);
    this.sun.target.updateMatrixWorld();
    const sh = this.renderer.shadowMap;
    sh.enabled = false;
    sh.autoUpdate = true;
    // Whatever was given one gives it up, so nothing asks for a map no longer drawn.
    this.scene.traverse((o) => {
      if (!o.isMesh || !this.tagged.has(o) || !(o.castShadow || o.receiveShadow)) return;
      o.castShadow = o.receiveShadow = false;
      for (const m of Array.isArray(o.material) ? o.material : [o.material]) if (m) m.needsUpdate = true;
    });
    this.lead = null;
  }
}

/** The light's camera made `half` either side and just deep enough; how far off it stands. */
function s2(o, half) {
  // Deep enough for the tallest mast at the near edge and the sea at the far one, however low the sun is.
  const deep = half + TALL + 20;
  if (o.half !== half) {
    o.half = half;
    const s = o.sun.shadow, c = s.camera, texel = (half * 2) / o.grade.size;
    c.left = c.bottom = -half;
    c.right = c.top = half;
    c.near = 1; c.far = deep * 2;
    c.updateProjectionMatrix();
    s.bias = -0.12 / (deep * 2);
    s.normalBias = Math.max(0.05, texel * 1.25);
  }
  return deep;
}

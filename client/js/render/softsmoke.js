// What every kind of smoke shares when it is drawn: how it meets something
// solid, and the holes that have been driven through it.
//
// Soft   A puff is drawn on a flat card but it is as deep as it is wide. Where
//        the finishing chain is on (High and the Ultras) the depth of all that is solid
//        is copied out of the frame just before the first smoke is drawn, and a
//        puff is only as thick at each pixel as the part of it that is in front of
//        what stands there: it wraps round a mast and lies along a deck, with
//        no line where the card goes through the steel. Elsewhere a card is
//        brought toward the eye, as it always was.
//
// Voids  A shell or an aeroplane going through smoke leaves a tunnel in it, and a
//        burst or a gun's blast a hole. Each is a length of pipe that widens and
//        closes up; a pixel loses what of its puff the pipe takes out of the line
//        of sight, so a bank is seen through along the pipe and hardly
//        marked from the side. (Who makes them: smokeair.js.)
//
// One set of uniforms, shared by reference by every smoke shader.

import * as THREE from '../../../vendor/three.module.js';

export const VOIDS = 12;

const none = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1);
none.needsUpdate = true;

export const SMOKE_U = {
  uSceneZ: { value: none },
  // On or off, the camera's near and far.
  uSoft: { value: new THREE.Vector3(0, 1, 1000) },
  uVoidN: { value: 0 },
  uVoidA: { value: Array.from({ length: VOIDS }, () => new THREE.Vector4()) },   // one end of it, how wide
  uVoidB: { value: Array.from({ length: VOIDS }, () => new THREE.Vector4()) },   // the other, how much it takes
  uVoidT: { value: new Float32Array(VOIDS) },                                    // how long ago
};

/** For the vertex shader. `voidsOf` picks the two that matter most to a card. */
export const SMOKE_VERT = /* glsl */`
uniform vec3 uSoft;
uniform int uVoidN;
uniform vec4 uVoidA[${VOIDS}];
uniform vec4 uVoidB[${VOIDS}];
uniform float uVoidT[${VOIDS}];
flat varying vec3 vPuff;   // how far off its middle is, how big it is, how deep
flat varying vec2 vVoid;   // which two holes go through it, or -1
varying vec3 vRay;         // from the eye to here, in the world
vec2 voidsOf(vec3 c, float r, float age) {
  vec2 best = vec2(-1.0), at = vec2(1.0);
  for (int i = 0; i < ${VOIDS}; i++) {
    if (i >= uVoidN) break;
    // What was let go after it was made was never there to be cut.
    if (age < uVoidT[i] + 0.3) continue;
    vec3 a = uVoidA[i].xyz, d = uVoidB[i].xyz - a;
    float u = clamp(dot(c - a, d) / max(dot(d, d), 1e-4), 0.0, 1.0);
    float q = length(c - a - d * u) / (r + uVoidA[i].w);
    if (q < at.x) { at = vec2(q, at.x); best = vec2(float(i), best.x); }
    else if (q < at.y) { at.y = q; best.y = float(i); }
  }
  return best;
}
`;

/** For the fragment shader: what is left of a puff's thickness, 0 to 1. `n` is some of its own noise. */
export const SMOKE_FRAG = /* glsl */`
uniform highp sampler2D uSceneZ;
uniform vec3 uSoft;
uniform vec4 uVoidA[${VOIDS}];
uniform vec4 uVoidB[${VOIDS}];
flat varying vec3 vPuff;
flat varying vec2 vVoid;
varying vec3 vRay;
// How much of it is in front of what is solid there. r2: how far out on it, squared.
float softOf(float r2) {
  if (uSoft.x < 0.5) return 1.0;
  float z = texelFetch(uSceneZ, ivec2(gl_FragCoord.xy), 0).r;
  z = uSoft.y * uSoft.z / (uSoft.z - z * (uSoft.z - uSoft.y));
  float h = vPuff.z * sqrt(max(0.0, 1.0 - r2)) + 0.12;
  float k = clamp((z - vPuff.x + h) / (2.0 * h), 0.0, 1.0);
  return k * k * (3.0 - 2.0 * k);
}
float voidOf(int i, float n) {
  vec3 d = normalize(vRay), o = cameraPosition - uVoidA[i].xyz, s = uVoidB[i].xyz - uVoidA[i].xyz;
  float r = uVoidA[i].w * (0.55 + 1.1 * n), l = length(s), from, to, near;
  // How much of the line of sight is in it: from where to where.
  if (l < 1.0) {
    float m = -dot(o, d), h = r * r - dot(o, o) + m * m;
    if (h <= 0.0) return 1.0;
    near = 1.0 - h / (r * r);
    h = sqrt(h); from = m - h; to = m + h;
  } else {
    s /= l;
    float c = dot(d, s), at = dot(o, s);
    vec3 q = d - s * c, w = o - s * at;
    float a = max(dot(q, q), 1e-5), b = dot(q, w), h = b * b - a * (dot(w, w) - r * r);
    if (h <= 0.0) return 1.0;
    near = 1.0 - h / (a * r * r);
    h = sqrt(h); from = (-b - h) / a; to = (-b + h) / a;
    if (abs(c) > 1e-3) {
      float e = (-r - at) / c, f = (l + r - at) / c;
      from = max(from, min(e, f)); to = min(to, max(e, f));
    }
  }
  // Its sides are smoke, not a wall: they thin out toward the middle of it.
  // And of what is in the hole, what is in this puff.
  float deep = max(vPuff.y * 0.55, 0.5);
  float in0 = min(to, vPuff.x + deep) - max(from, vPuff.x - deep);
  return 1.0 - uVoidB[i].w * clamp(2.2 * max(0.0, in0) / (2.0 * deep), 0.0, 1.0) * (1.0 - smoothstep(0.15, 1.0, near));
}
float smokeLeft(float r2, float n) {
  float k = softOf(r2);
  if (vVoid.x > -0.5) k *= voidOf(int(vVoid.x + 0.5), n);
  if (vVoid.y > -0.5) k *= voidOf(int(vVoid.y + 0.5), n);
  return k;
}
`;

/**
 * The depth of what is solid, copied out of the frame it is being drawn into.
 *
 * Nothing of ours to draw: an empty thing that comes first of all that is
 * see-through, after the ships, the land and the sea. The frame's
 * depth is in a multisampled buffer; what it is copied into is that target's own
 * depth texture, which nothing else uses, and which is not what is being
 * drawn into, so it may be read at once.
 */
export class SceneDepth {
  constructor(scene, target) {
    this.target = target;
    this.scene = scene;
    this.dead = false;
    target.depthTexture = new THREE.DepthTexture(target.width, target.height, THREE.UnsignedIntType);
    // Copied by hand, at the moment it is wanted, and not again at the end.
    target.resolveDepthBuffer = false;
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(9), 3));
    this.mark = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, depthTest: false, colorWrite: false, fog: false }));
    this.mark.frustumCulled = false;
    this.mark.matrixAutoUpdate = false;
    this.mark.renderOrder = 2.5;
    this.mark.userData.alwaysDraw = true;
    this.mark.raycast = () => {};
    this.mark.onBeforeRender = (renderer, _s, camera) => this.copy(renderer, camera);
    scene.add(this.mark);
  }

  copy(renderer, camera) {
    if (this.dead || renderer.getRenderTarget() !== this.target || !camera.isPerspectiveCamera) return;
    const gl = renderer.getContext(), P = renderer.properties.get(this.target), T = this.target;
    const from = P.__webglMultisampledFramebuffer, to = P.__webglFramebuffer;
    if (!from || !to || Array.isArray(to)) { this.dead = true; return; }
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, from);
    gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, to);
    gl.blitFramebuffer(0, 0, T.width, T.height, 0, 0, T.width, T.height, gl.DEPTH_BUFFER_BIT, gl.NEAREST);
    // As three.js left them.
    gl.bindFramebuffer(gl.FRAMEBUFFER, from);
    // A card that will not do it: once, and never asked again.
    if (!this.asked) { this.asked = true; if (gl.getError() !== gl.NO_ERROR) { this.dead = true; return; } }
    SMOKE_U.uSceneZ.value = T.depthTexture;
    SMOKE_U.uSoft.value.set(1, camera.near, camera.far);
  }

  /** The frame is drawn: whatever is drawn next has a depth of its own. */
  end() { SMOKE_U.uSoft.value.x = 0; SMOKE_U.uSceneZ.value = none; }

  dispose() {
    this.end();
    this.mark.removeFromParent();
    this.mark.geometry.dispose();
    this.mark.material.dispose();
    this.target.depthTexture?.dispose();
    this.target.depthTexture = null;
  }
}

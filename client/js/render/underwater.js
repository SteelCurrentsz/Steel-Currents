// The sea from inside it.
//
// Three things make water look like water once the eye is in it, and all three
// are worked out here the way they come about:
//
//  - It is cloudy. Light going through it is scattered and swallowed, so what
//    is seen fades with every metre (Beer and Lambert's exp(-cs)), the red
//    first, and the water's own light comes in to take its place. The water is
//    lit from above and goes dark downward, so the veil is bright toward the
//    surface and deep toward the bottom, and never a black void. That sum has
//    an answer in closed form (seaGlow), so it costs a pixel next to nothing.
//    It goes into three.js's own fog, so whatever takes the fog takes this.
//
//  - The waves are lenses. They gather the sun into a net of light, which
//    plays over the tops of whatever is under them (seaNet in the fog)...
//
//  - ...and reaches down through the cloudy water as shafts, leaning the way
//    the sun leans once the surface has bent it: a stack of see-through sheets
//    across the view, each adding the shafts' light in its own slab of water.
//    They are tested against depth, so a hull stands in front of the shafts
//    beyond her, and a ship overhead puts out the ones that would come through
//    her. No sun, no shafts.
//
// The visibility gives way to the subject: the clearest sea there is shows
// eighty metres and a battleship is two hundred and fifty long, so stood off
// far enough to see all of her the water is thinned until she is a shape in
// it, and brought in close it is as thick as it really is.
import * as THREE from '../../../vendor/three.module.js';

/** Plain objects, so three.js hands every material this very one (it copies its own kinds). */
const A = { x: 0, y: 0, z: 0, w: 0 };   // the water's light, and how thick it is; w 0 is out of the water
const B = { x: 0, y: 1, z: 0, w: 0 };   // which way the sun is, seen from in the water, and how strong
const C = { x: 0, y: 0, z: 0.8, w: 0 }; // the clock, the surface over the eye, the net's fineness

export const SEA_UNIFORMS = { uSeaA: { value: A }, uSeaB: { value: B }, uSeaC: { value: C } };

export const SEA_VEIL = /* glsl */`
uniform vec4 uSeaA, uSeaB, uSeaC;
// What a metre takes off a beam, and what a metre down takes off the daylight.
vec3 seaBeam() { return uSeaA.w * vec3(1.9, 1.06, 1.0); }
vec3 seaDim() { return uSeaA.w * vec3(1.1, 0.30, 0.25); }
float seaDepth() { return max(uSeaC.y - cameraPosition.y, 0.0); }
// How much of the light in the water comes from this way: most from above, and
// a glow about the sun.
float seaFrom(vec3 d) {
  float s = max(dot(d, uSeaB.xyz), 0.0);
  return exp(1.6 * d.y - 0.15) + uSeaB.w * (0.75 * pow(s, 5.0) + 0.9 * pow(s, 28.0));
}
// The water's own light along s metres of it this way, the eye h down.
vec3 seaGlow(vec3 d, float h, float s) {
  vec3 c = seaBeam(), k = seaDim();
  vec3 a = c - k * d.y;
  return uSeaA.rgb * seaFrom(d) * exp(-k * h) * c / a * (1.0 - exp(-a * s));
}
// The net of light the waves throw, about 0.35 on the whole and past 1 on its threads.
float seaNet(vec2 p, float t) {
  float v = 0.0;
  for (int i = 0; i < 3; i++) {
    p = mat2(-0.74, 0.92, -0.92, -0.74) * p + 0.85 * sin(p.yx * 1.31 + vec2(t, -t * 0.83)) + 2.7;
    v += 1.0 - 0.5 * abs(sin(p.x + t * 0.4) + sin(p.y - t * 0.31));
  }
  v *= 0.3333;
  v *= v; v *= v;
  return v * v * 5.0 + v * 0.25;
}
// The page is drawn in screen values, Ultra's frame in light.
bool seaScreen() { return linearToOutputTexel(vec4(0.5)).r > 0.6; }
vec3 seaRead(vec3 c) { return seaScreen() ? pow(max(c, 0.0), vec3(2.2)) : c; }
vec3 seaWrite(vec3 c) { return linearToOutputTexel(vec4(max(c, 0.0), 1.0)).rgb; }
// A finished pixel, r off the eye (world axes), as it is seen through the water.
vec3 seaVeil(vec3 col, vec3 r, float light) {
  float s = max(length(r), 1e-3), h = seaDepth();
  vec3 d = r / s;
  float w = d.y > 0.0 ? min(s, h / max(d.y, 1e-4)) : s;
  float down = max(h - r.y, 0.0);
  return seaWrite(seaRead(col) * light * exp(-seaDim() * down - seaBeam() * w) + seaGlow(d, h, w));
}
`;

// Into three.js's fog, before anything is compiled with it.
{
  const S = THREE.ShaderChunk;
  S.fog_pars_vertex += '\n#ifdef USE_FOG\n\tvarying vec3 vSeaPos;\n#endif';
  S.fog_vertex += '\n#ifdef USE_FOG\n\tvSeaPos = mvPosition.xyz;\n#endif';
  S.fog_pars_fragment += `\n#ifdef USE_FOG\n\tvarying vec3 vSeaPos;\n${SEA_VEIL}\n#endif`;
  S.fog_fragment = `#ifdef USE_FOG
  if (uSeaA.w > 0.0) {
    vec3 seaR = (vec4(vSeaPos, 0.0) * viewMatrix).xyz;
    float seaLit = 1.0;
    float seaDown = seaDepth() - seaR.y;
    if (uSeaB.w > 0.0 && seaDown > 0.0) {
      // The net, on what faces up into it, going soft as it goes deep.
      vec3 seaN = normalize(cross(dFdx(seaR), dFdy(seaR)));
      float seaUp = max(dot(seaN, uSeaB.xyz), 0.0);
      vec2 seaQ = seaR.xz + cameraPosition.xz + uSeaB.xz / uSeaB.y * seaDown;
      seaLit += (seaNet(seaQ * 0.8, uSeaC.x) - 0.35) * 1.5 * uSeaB.w * seaUp
        * exp(-seaDown * 0.06) * smoothstep(0.0, 0.6, seaDown) * exp(-length(seaR) * 0.012);
    }
    gl_FragColor.rgb = seaVeil(gl_FragColor.rgb, seaR, seaLit);
  } else {
${S.fog_fragment.replace(/^#ifdef USE_FOG/, '').replace(/#endif\s*$/, '')}
  }
#endif`;
  Object.assign(THREE.UniformsLib.fog, SEA_UNIFORMS);
  for (const lib of Object.values(THREE.ShaderLib)) {
    if (lib.uniforms && lib.uniforms.fogColor) Object.assign(lib.uniforms, { uSeaA: { value: A }, uSeaB: { value: B }, uSeaC: { value: C } });
  }
}

const MAX_SHADES = 4;

const SHEET_VERT = /* glsl */`
attribute float slab;      // which sheet, 0 nearest to 1 furthest
uniform vec2 uReach;       // the nearest and the furthest, metres
varying vec3 vRay;         // off the eye, one metre ahead of it
varying float vAhead;
void main() {
  vec3 ray = vec3(position.xy / vec2(projectionMatrix[0][0], projectionMatrix[1][1]), -1.0);
  vRay = (vec4(ray, 0.0) * viewMatrix).xyz;
  vAhead = uReach.x * pow(uReach.y / uReach.x, slab);
#ifdef BACK
  gl_Position = vec4(position.xy, 1.0, 1.0);
#else
  gl_Position = projectionMatrix * vec4(ray * vAhead, 1.0);
#endif
}`;

const BACK_FRAG = /* glsl */`
uniform vec3 uSky;
varying vec3 vRay;
${SEA_VEIL}
void main() {
  // Water without end; or, looking up, as much as there is, and the day over it.
  vec3 d = normalize(vRay);
  float h = seaDepth();
  float s = d.y > 0.0 ? min(h / max(d.y, 1e-5), 1e6) : 1e6;
  vec3 col = seaGlow(d, h, s) + uSky * smoothstep(0.60, 0.72, d.y) * exp(-seaBeam() * s);
  // A grain finer than the eye sees, or so slow a gradient shows its steps.
  float g = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715)))) - 0.5;
  gl_FragColor = vec4(seaWrite(col) + g / 255.0, 1.0);
}`;

const SHEET_FRAG = /* glsl */`
uniform vec2 uReach;
uniform float uStep;       // how much further each sheet is than the last
uniform vec4 uShade[${MAX_SHADES}];   // ships overhead: x, z, sine and cosine of her heading
uniform vec2 uShadeBy[${MAX_SHADES}]; // half her length and breadth; 0 for none
varying vec3 vRay;
varying float vAhead;
${SEA_VEIL}
void main() {
  // Each pixel looks a little nearer or further in the slab, so the sheets
  // do not show as sheets.
  float j = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))));
  float ahead = vAhead * pow(uStep, (j - 0.5) * 0.7);
  vec3 r = vRay * ahead;
  float s = length(r);
  float down = seaDepth() - r.y;
  if (down <= 0.0) discard;
  // Back up the sunbeam to where it came through the surface.
  vec2 q = cameraPosition.xz + r.xz + uSeaB.xz / uSeaB.y * down;
  float beam = seaNet(q * uSeaC.z, uSeaC.x * 0.5);
  // And the broad light and dark of the bigger seas over it.
  beam *= 0.35 + 1.3 * seaNet(q * uSeaC.z * 0.23 + 5.0, uSeaC.x * 0.22);
  for (int i = 0; i < ${MAX_SHADES}; i++) {
    if (uShadeBy[i].x <= 0.0) continue;
    vec2 o = q - uShade[i].xy;
    vec2 e = vec2(dot(o, uShade[i].zw), dot(o, vec2(uShade[i].w, -uShade[i].z))) / uShadeBy[i];
    beam *= smoothstep(0.75, 1.25, dot(e, e));
  }
  float toSun = max(dot(r / s, uSeaB.xyz), 0.0);
  float to2 = toSun * toSun;
  vec3 c = seaBeam();
  vec3 light = uSeaA.rgb * uSeaB.w * (0.55 + 2.4 * to2 * to2) * beam
    * exp(-seaDim() * down / uSeaB.y - c * s) * c * s * (uStep - 1.0) * 1.35
    * smoothstep(0.0, 1.5, down);
  gl_FragColor = vec4(seaScreen() ? light * 1.9 : light, 1.0);
}`;

/** Where the sun stands seen from under a flat sea: bent toward straight up. */
export function sunInWater(dir, out = new THREE.Vector3()) {
  const k = 1 / 1.34;
  out.copy(dir).normalize();
  out.x *= k; out.z *= k;
  out.y = Math.sqrt(Math.max(0, 1 - out.x * out.x - out.z * out.z));
  return out;
}

/**
 * How thick the water is, per metre: what this sea is, thinned for a subject
 * that far off so that something of her is left (see the top of the file).
 */
export function murk(clear, off, show = 1.5, least = 0.0065) {
  return Math.min(clear, Math.max(least, show / Math.max(1, off)));
}

export class Underwater {
  /**
   * @param scene what it is drawn in
   * @param sheets how many sheets the shafts are cut into
   */
  constructor(scene, { sheets = 24 } = {}) {
    this.scene = scene;
    this.on = false;
    this.light = new THREE.Color(0.013, 0.068, 0.092);
    this.sun = new THREE.Vector3(0, 1, 0);
    this.shine = 0;
    this.clear = 0.036;
    this.show = 1.5;
    this.least = 0.0065;
    this.thick = 0;
    this.fog = new THREE.FogExp2(0x0a2531, 0.02);

    const quad = new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]);
    const plain = { depthWrite: false, fog: false, toneMapped: false, side: THREE.DoubleSide };
    const back = new THREE.BufferGeometry();
    back.setAttribute('position', new THREE.BufferAttribute(quad, 3));
    back.setIndex([0, 1, 2, 0, 2, 3]);
    this.back = new THREE.Mesh(back, new THREE.ShaderMaterial({
      ...plain, defines: { BACK: '' }, vertexShader: SHEET_VERT.replace('attribute float slab;', '#define slab 0.0\n'),
      fragmentShader: BACK_FRAG,
      uniforms: { ...SEA_UNIFORMS, uReach: { value: new THREE.Vector2(1, 2) }, uSky: { value: new THREE.Color(0.3, 0.4, 0.45) } },
    }));
    this.back.renderOrder = -100;

    const geo = new THREE.InstancedBufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(quad, 3));
    geo.setIndex([0, 1, 2, 0, 2, 3]);
    geo.instanceCount = sheets;
    geo.setAttribute('slab', new THREE.InstancedBufferAttribute(
      Float32Array.from({ length: sheets }, (_, i) => i / (sheets - 1)), 1));
    this.sheets = sheets;
    this.shafts = new THREE.Mesh(geo, new THREE.ShaderMaterial({
      ...plain, transparent: true, blending: THREE.AdditiveBlending,
      vertexShader: SHEET_VERT, fragmentShader: SHEET_FRAG,
      uniforms: {
        ...SEA_UNIFORMS, uReach: { value: new THREE.Vector2(3, 90) }, uStep: { value: 1.2 },
        uShade: { value: Array.from({ length: MAX_SHADES }, () => new THREE.Vector4()) },
        uShadeBy: { value: Array.from({ length: MAX_SHADES }, () => new THREE.Vector2()) },
      },
    }));
    // After the surface, which is drawn see-through from below.
    this.shafts.renderOrder = 4;
    // Never past white for Ultra's bloom: they are faint things (see boostAdditive).
    this.shafts.material.userData.hdr = true;
    for (const m of [this.back, this.shafts]) {
      m.frustumCulled = false;
      m.visible = false;
      m.raycast = () => {};
      scene.add(m);
    }
  }

  /**
   * What light there is over this sea.
   * @param o.sun    which way the sun (or the moon) is
   * @param o.shine  how much of it gets through the weather, 0 to 1
   * @param o.day    how light it is, 1 at a clear noon
   * @param o.grey   how much of the sky is cloud, 0 to 1
   * @param o.rough  how much the sea is stirred up: 1 a calm one
   * @param o.sky    the sky's colour, for what is seen of it through the surface
   */
  setLight({ sun, shine = 1, day = 1, grey = 0, rough = 1, sky = null }) {
    sunInWater(sun, this.sun);
    this.shine = shine;
    this.light.setRGB(0.013, 0.068, 0.092).lerp(new THREE.Color(0.020, 0.052, 0.060), grey).multiplyScalar(day);
    this.clear = 0.036 * rough;
    if (sky) this.back.material.uniforms.uSky.value.copy(sky);
  }

  set(on) {
    this.on = on;
    this.back.visible = on;
    this.shafts.visible = on && this.shine > 0.01;
    if (on) this.thick = 0;
  }

  /**
   * Bring it to this frame. `off` is how far away what is being looked at is,
   * `ships` whatever floats over it: { x, z, heading, length, beam }.
   */
  update(camera, surface, time, off, ships = []) {
    if (!this.on) return;
    const want = murk(this.clear, off, this.show, this.least);
    // Eased, so zooming does not snap the water from thick to thin.
    this.thick = this.thick ? this.thick + (want - this.thick) * 0.12 : want;
    this.surface = surface;
    this.time = time % 5000;
    const u = this.shafts.material.uniforms;
    const near = Math.max(camera.near * 1.3, 0.09 / this.thick);
    u.uReach.value.set(near, Math.max(near * 4, 2.6 / this.thick));
    u.uStep.value = Math.pow(u.uReach.value.y / u.uReach.value.x, 1 / (this.sheets - 1));
    const by = ships.map((s) => ({ s, d: Math.hypot(s.x - camera.position.x, s.z - camera.position.z) - s.length / 2 }))
      .sort((a, b) => a.d - b.d);
    for (let i = 0; i < MAX_SHADES; i++) {
      const s = by[i] && by[i].s;
      if (!s) { u.uShadeBy.value[i].set(0, 0); continue; }
      u.uShade.value[i].set(s.x, s.z, Math.sin(s.heading), Math.cos(s.heading));
      u.uShadeBy.value[i].set(s.length / 2, s.beam / 2);
    }
    // For whatever is fogged by a shader of its own.
    const h = Math.max(0, surface - camera.position.y) * this.thick;
    this.fog.density = this.thick;
    this.fog.color.setRGB(this.light.r * Math.exp(-1.1 * h), this.light.g * Math.exp(-0.3 * h), this.light.b * Math.exp(-0.25 * h));
  }

  /** Just before the frame is drawn, and just after: the numbers are every scene's. */
  begin() {
    if (!this.on) { A.w = 0; return; }
    A.x = this.light.r; A.y = this.light.g; A.z = this.light.b; A.w = this.thick;
    B.x = this.sun.x; B.y = this.sun.y; B.z = this.sun.z; B.w = this.shine;
    C.x = this.time; C.y = this.surface;
    // Shafts a few metres across, broader where the view is of a whole ship.
    C.z = Math.min(0.55, Math.max(0.14, this.thick * 15));
  }

  end() { A.w = 0; }

  dispose() {
    for (const m of [this.back, this.shafts]) {
      this.scene.remove(m);
      m.geometry.dispose();
      m.material.dispose();
    }
  }
}

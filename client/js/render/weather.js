// What is coming down.
//
// Rain and snow are drawn as a box of particles carried under the camera, but
// the particles themselves are world-fixed: each one is wrapped about the
// camera's position rather than parented to it, so a ship at twenty knots
// steams through the squall instead of towing it along. That difference is the
// whole effect — rain that moves with you is a screen filter, and rain that
// streams past you is weather.
//
// Everything moves in the vertex stage. A hundred thousand drops updated on the
// CPU would cost more than the rest of the frame put together; updated from the
// clock and a seed they cost one uniform.

import * as THREE from '../../../vendor/three.module.js';

// How big a box of falling weather is carried about, in metres. Rain is drawn
// far out because a squall is a thing you see across the sea; snow is kept
// close, because a flake a quarter mile off is nothing at all and the ones that
// read are the ones going past your face.
const BOX_RAIN = 420;
const BOX_SNOW = 190;

const FALL_VERT = /* glsl */`
uniform float uTime;
uniform vec3 uCam;
uniform float uBox;
uniform float uFall;      // metres a second, downward
uniform vec2 uWind;       // metres a second, across
uniform float uSize;      // how big a flake is drawn, in pixels at a metre
uniform float uSway;      // how far it wanders as it comes down, in metres
attribute vec3 seed;      // three randoms, 0..1
varying float vFade;

void main() {
  // Packed closer to the eye, as the rain is: three boxes one in another.
  float box = uBox * (seed.x < 0.34 ? 1.0 : seed.x < 0.67 ? 0.45 : 0.18);
  float ch = fract(seed.z * 7.3);
  float fall = uFall * (0.7 + ch * 0.6);
  vec3 p;
  p.x = fract(seed.x * 3.0) * box + uWind.x * uTime;
  p.z = seed.y * box + uWind.y * uTime;
  p.y = seed.z * box - uTime * fall;
  // Sway, so snow does not come down on rails, and a flutter on that.
  p.x += (sin(uTime * (0.5 + ch) + seed.x * 43.0) + 0.25 * sin(uTime * (2.1 + ch * 2.0) + seed.y * 57.0)) * uSway;
  p.z += (cos(uTime * (0.4 + seed.x) + seed.y * 31.0) + 0.25 * cos(uTime * (1.8 + ch * 2.0) + seed.x * 71.0)) * uSway * 0.7;
  // Wrapped about the camera rather than carried with it: the flake stays in
  // the world and the box slides over it.
  p = uCam + mod(p - uCam + box * 0.5, box) - box * 0.5;

  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  float d = max(0.5, -mv.z);
  // A clump of flakes, broader and fainter close by where the eye is looking
  // past it, and never less than a pixel: fainter instead.
  float real = uSize * (0.55 + 0.9 * ch * ch) / d + 16.0 * exp(-d * 0.55);
  float px = max(real, 1.6);
  float soft = min(1.0, uSize * 1.1 / d / px);
  vFade = mix(soft, 1.0, 0.18) * pow(min(real / px, 1.0), 0.6) * smoothstep(1.0, 4.0, d) * (1.0 - smoothstep(box * 0.32, box * 0.5, d));
  gl_PointSize = px;
  gl_Position = projectionMatrix * mv;
}
`;

// Rain is drawn as streaks with a breadth: a hair's at any distance, never less
// than the pixel (fainter instead, so far rain is a veil and does not sparkle),
// and the few drops that go by an arm's length off are broad, soft and out of
// focus, as they are to an eye looking past them.
const RAIN_VERT = /* glsl */`
uniform float uTime;
uniform vec3 uCam;
uniform float uBox;
uniform float uFall;
uniform vec2 uWind;
uniform float uLen;
uniform float uPx;        // a pixel, at one metre off
attribute vec3 seed;
attribute vec2 corner;    // -1..1 across, 0 at the head of the streak and 1 at its tail
varying vec3 vRain;       // across, along, how much of it there is

void main() {
  // The drops are packed closer to the eye, in three boxes one in another.
  float box = uBox * (seed.x < 0.34 ? 1.0 : seed.x < 0.67 ? 0.42 : 0.16);
  float spread = 0.8 + fract(seed.z * 7.3) * 0.4;
  float fall = uFall * spread;
  vec2 gust = uWind * (0.85 + 0.3 * fract(seed.y * 9.1));
  vec3 p;
  p.x = fract(seed.x * 3.0) * box + gust.x * uTime;
  p.z = seed.y * box + gust.y * uTime;
  p.y = seed.z * box - uTime * fall;
  p = uCam + mod(p - uCam + box * 0.5, box) - box * 0.5;

  vec3 way = vec3(gust.x, -fall, gust.y);
  vec3 to = p - uCam;
  float d = max(length(to), 0.3);
  vec3 side = normalize(cross(way, to) + vec3(1e-4, 0.0, 0.0));
  // Three millimetres of water, and what being out of focus adds to it close by.
  float real = 0.0055 + 0.010 * exp(-d * 0.28);
  float wide = max(real, uPx * d * 0.85);
  p += side * corner.x * wide - way * corner.y * uLen * (0.8 + 0.5 * seed.y);

  // In squalls: thicker and thinner as they drive across.
  float sheet = 0.62 + 0.38 * sin(dot(p.xz, vec2(0.021, 0.013)) + uTime * 0.9) * sin(p.x * 0.009 - p.z * 0.017 - uTime * 0.6);
  vRain = vec3(corner, pow(real / wide, 0.40) * sheet * smoothstep(1.5, 6.0, d) * (1.0 - smoothstep(box * 0.34, box * 0.5, d)));
  gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.0);
}
`;

const RAIN_FRAG = /* glsl */`
uniform vec3 uColor;
uniform float uOpacity;
varying vec3 vRain;
void main() {
  float a = (1.0 - vRain.x * vRain.x) * smoothstep(0.0, 0.12, vRain.y) * (1.0 - vRain.y) * vRain.z * uOpacity;
  if (a < 0.004) discard;
  // Lit from behind a drop is brighter than what is behind it, and it hides little.
  gl_FragColor = vec4(uColor * a, a * 0.62);
}
`;

const SNOW_FRAG = /* glsl */`
uniform vec3 uColor;
uniform float uOpacity;
varying float vFade;
void main() {
  vec2 d = gl_PointCoord - 0.5;
  float r = dot(d, d);
  if (r > 0.25) discard;
  float a = (exp(-r * 11.0) - 0.064) * vFade * uOpacity;
  if (a < 0.004) discard;
  gl_FragColor = vec4(uColor * a, a);
}
`;

/**
 * The weather over a battle: what falls out of the sky, and what the sky does
 * when it is a thunderstorm.
 *
 * `wx` is the entry out of shared/world.js, so the look and the gunnery are
 * reading the same weather.
 */
export class Weather {
  constructor(scene, wx, { count = 9000, wind = null } = {}) {
    // A gale's own wind, mean speed and bearing, when it is blowing hard
    // enough to drive the rain sideways. See shared/sea.js.
    this.wind = wind;
    this.scene = scene;
    this.wx = wx;
    this.time = 0;
    this.mesh = null;
    this.mat = null;
    this.flash = null;
    this.nextBolt = 0;
    this.bolt = 0;

    if (wx.fall) this.build(scene, wx, count);

    if (wx.lightning > 0) {
      // The flash itself: a moment of daylight over the whole sea, gone before
      // the eye has settled on it, and then the sky goes back to being black.
      this.flash = new THREE.HemisphereLight(0xdfe9ff, 0x8fa6c8, 0);
      scene.add(this.flash);
      this.nextBolt = 2 + Math.random() * wx.lightning;
    }
  }

  build(scene, wx, count) {
    const rain = wx.fall === 'rain';
    if (rain) return this.buildRain(scene, wx, count);
    const n = Math.max(400, Math.round(count * wx.drop * 2.4));
    const pos = new Float32Array(n * 3);
    const seed = new Float32Array(n * 3);
    for (let i = 0; i < seed.length; i++) seed[i] = Math.random();
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('seed', new THREE.BufferAttribute(seed, 3));
    const box = BOX_SNOW;
    // It is always round the camera, so it is never off-screen.
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), box * 2);

    this.mat = new THREE.ShaderMaterial({
      vertexShader: FALL_VERT,
      fragmentShader: SNOW_FRAG,
      uniforms: {
        uTime: { value: 0 },
        uCam: { value: new THREE.Vector3() },
        uBox: { value: box },
        uFall: { value: 2.4 },
        uWind: { value: this.across(-2.6, 1.1) },
        // A flake is five millimetres across and would be a fraction of a pixel
        // at any range worth drawing it at. What is actually seen in falling
        // snow is not the flake's size but that there is one there, so it is
        // drawn at a size an eye can register and the count is what carries the
        // weight of the fall.
        uSize: { value: 44.0 },
        uSway: { value: 1.8 },
        uColor: { value: new THREE.Color(0xeef4fa) },
        uOpacity: { value: 0.85 },
      },
      transparent: true,
      depthWrite: false,
      // Premultiplied, so a drop lit against a dark sea does not wash the sea
      // out behind it the way straight additive would.
      blending: THREE.CustomBlending,
      blendSrc: THREE.OneFactor,
      blendDst: THREE.OneMinusSrcAlphaFactor,
    });

    this.mesh = new THREE.Points(geo, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 20;
    scene.add(this.mesh);
  }

  /**
   * How the air carries it, metres a second. In a typhoon the rain is going
   * sideways nearly as fast as it is coming down -- driven, not falling. The
   * mean wind and not the gust: the drops are placed off the clock times this,
   * so it cannot change under them.
   */
  across(x, z) {
    return this.wind
      ? new THREE.Vector2(this.wind.x / this.wind.gust * 0.8, this.wind.z / this.wind.gust * 0.8)
      : new THREE.Vector2(x, z);
  }

  buildRain(scene, wx, count) {
    const n = Math.max(500, Math.round(count * wx.drop * 1.5));
    const seed = new Float32Array(n * 3);
    for (let i = 0; i < seed.length; i++) seed[i] = Math.random();
    const geo = new THREE.InstancedBufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(12), 3));
    geo.setAttribute('corner', new THREE.BufferAttribute(new Float32Array([-1, 0, 1, 0, 1, 1, -1, 1]), 2));
    geo.setAttribute('seed', new THREE.InstancedBufferAttribute(seed, 3));
    geo.setIndex([0, 1, 2, 0, 2, 3]);
    geo.instanceCount = n;
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), BOX_RAIN * 2);
    this.mat = new THREE.ShaderMaterial({
      vertexShader: RAIN_VERT,
      fragmentShader: RAIN_FRAG,
      uniforms: {
        uTime: { value: 0 },
        uCam: { value: new THREE.Vector3() },
        uBox: { value: BOX_RAIN },
        uFall: { value: 22 * (this.wind ? 1.25 : 1) },
        uWind: { value: this.across(-5.5, 2.2) },
        uLen: { value: this.wind ? 0.045 : 0.034 },
        uPx: { value: 0.001 },
        // A mid tone on purpose. Rain seen against a bright overcast is darker
        // than the sky and rain seen against a dark sea is lighter than the
        // water, and one colour blended over both does both.
        uColor: { value: new THREE.Color(0xa9b9c6) },
        uOpacity: { value: this.wind ? 1.25 : 1.1 },
      },
      transparent: true,
      depthWrite: false,
      side: THREE.DoubleSide,
      blending: THREE.CustomBlending,
      blendSrc: THREE.OneFactor,
      blendDst: THREE.OneMinusSrcAlphaFactor,
    });
    this.mesh = new THREE.Mesh(geo, this.mat);
    const size = new THREE.Vector2();
    this.mesh.onBeforeRender = (renderer, sc, camera) => {
      renderer.getDrawingBufferSize(size);
      this.mat.uniforms.uPx.value = 2 / (camera.projectionMatrix.elements[5] * Math.max(1, size.y));
      this.mat.uniformsNeedUpdate = true;
    };
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 20;
    scene.add(this.mesh);
  }

  update(dt, cameraPos) {
    this.time += dt;
    if (this.mat) {
      this.mat.uniforms.uTime.value = this.time;
      this.mat.uniforms.uCam.value.copy(cameraPos);
    }
    if (!this.flash) return;

    // Lightning. A strike is a hard flash and a softer second one a beat later
    // — a single pulse reads as somebody switching a lamp on and off.
    this.nextBolt -= dt;
    if (this.nextBolt <= 0) {
      this.bolt = 1;
      this.nextBolt = this.wx.lightning * (0.45 + Math.random());
    }
    if (this.bolt > 0) {
      this.bolt = Math.max(0, this.bolt - dt * 3.4);
      const t = this.bolt;
      const pulse = Math.exp(-(1 - t) * 9.0) + 0.45 * Math.exp(-Math.abs(t - 0.72) * 26.0);
      this.flash.intensity = pulse * 2.6;
    } else {
      this.flash.intensity = 0;
    }
  }

  dispose() {
    if (this.mesh) {
      this.mesh.removeFromParent();
      this.mesh.geometry.dispose();
      this.mat.dispose();
    }
    if (this.flash) this.flash.removeFromParent();
  }
}

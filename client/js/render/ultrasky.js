// Ultra Graphics: the sky, and the lightning in it.
//
// The ordinary sky (skyDome in scene.js) is a gradient: right for a game that
// has to run on a telephone, flat for one that does not. This one is the same
// gradient, from the same two colours (so everything that darkens or greys
// the ordinary sky -- a typhoon, a fog bank -- does the same to this), with
// what a camera at sea actually sees on top of it:
//
//  - the sun, or at night the moon, as a disc far brighter than anything else
//    in the picture, with the glow round it that the air makes, warmest and
//    widest when it is low;
//  - two decks of cloud drifting on the wind: heaped cumulus low down, lit on
//    the side towards the sun and dark underneath, with a bright rim where the
//    sun is behind one; and thin cirrus high above. How much of the sky they
//    cover is the weather's: a few fair-weather clouds on a clear day, a
//    broken deck in a squall, a lid in a storm;
//  - the clouds lit from inside when lightning goes.
//
// And the lightning itself: a forked bolt from the cloud base to the sea a few
// miles off, far past white for the instant it is there (see Bolts).
import * as THREE from '../../../vendor/three.module.js';

const SKY_VERT = /* glsl */`
varying vec3 vDir;
void main() {
  vDir = position;
  gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
}`;

const SKY_FRAG = /* glsl */`
uniform vec3 top;
uniform vec3 bottom;
uniform vec3 haze;          // what the sea fades to, lying along the horizon
uniform float hazeK;
uniform vec3 uSunDir;
uniform vec3 uSunCol;
uniform float uSunDisc;     // the disc's angular radius, in cos terms (1 - cos r)
uniform float uSunPower;    // how bright the disc is
uniform float uGlow;        // how much glow the air puts round it
uniform float uCover;       // how much of the sky the low cloud covers, 0..1
uniform float uCirrus;
uniform vec3 uCloudLit;
uniform vec3 uCloudDark;
uniform float uTime;
uniform float uFlash;       // lightning, lighting the cloud from inside
uniform float uHide;        // a fog bank: no sun, no cloud, only the grey
varying vec3 vDir;

float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float vnoise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), u.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), u.x), u.y);
}
float fbm(vec2 p) {
  float a = 0.5, s = 0.0;
  mat2 m = mat2(1.6, 1.2, -1.2, 1.6);
  for (int i = 0; i < 6; i++) { s += a * vnoise(p); p = m * p; a *= 0.5; }
  return s;
}

void main() {
  vec3 d = normalize(vDir);
  vec3 l = normalize(uSunDir);
  float h = clamp(d.y * 0.5 + 0.5, 0.0, 1.0);
  vec3 c = mix(bottom, top, pow(h, 0.65));
  float mu = max(dot(d, l), 0.0);

  // The air round the sun: a wide warm glow and a tight bright one. Lower
  // sun, longer path through the air, more of both along the horizon.
  float low = 1.0 - clamp(l.y * 2.0, 0.0, 1.0);
  float horizon = exp(-max(d.y, 0.0) * 9.0);
  vec3 glow = uSunCol * (pow(mu, 6.0) * (0.10 + 0.35 * low) * (0.4 + 0.6 * horizon)
                       + pow(mu, 90.0) * 0.6 + pow(mu, 900.0) * 2.5);
  c += glow * uGlow;

  // ---- cloud -------------------------------------------------------------
  float cloudA = 0.0;
  if (d.y > 0.0) {
    // Where this line of sight meets the cloud deck, laid flat over the sea.
    vec2 p = d.xz / (d.y + 0.06);
    vec2 wind = vec2(uTime * 0.0035, uTime * 0.0012);
    vec2 q = p * 1.35 + wind;
    float base = fbm(q);
    // Coverage: how much of the noise counts as cloud.
    float cov = mix(0.72, 0.30, uCover);
    float dens = smoothstep(cov, cov + 0.20 + 0.25 * uCover, base);
    // Light: how much cloud is between this point and the sun.
    vec2 toSun = normalize(l.xz + vec2(1e-4)) * 0.06;
    float shade = fbm(q + toSun);
    float lit = clamp(1.0 - (shade - base) * 6.0 - dens * 0.35, 0.0, 1.0);
    // Thick cloud is dark underneath; a storm's is nearly black.
    vec3 cc = mix(uCloudDark, uCloudLit, lit * (1.0 - 0.55 * uCover * dens));
    // The bright rim where the sun is behind a cloud.
    float rim = pow(mu, 12.0) * (1.0 - dens) * 3.5 + pow(mu, 3.0) * 0.25;
    cc += uSunCol * rim * dens * uGlow;
    // Lightning, inside the cloud: brightest where it is thickest.
    cc += vec3(0.75, 0.82, 1.0) * uFlash * (0.4 + 0.8 * dens) * (0.5 + 0.5 * fbm(q * 0.5 + 7.0));
    // Fading into the haze towards the horizon.
    float far = smoothstep(0.0, 0.18, d.y);
    cloudA = dens * far;
    // High cirrus: long, thin, combed out by the wind.
    float ci = fbm(vec2(p.x * 0.35, p.y * 1.4) + wind * 2.5 + 31.0);
    float ciA = smoothstep(0.55, 0.85, ci) * uCirrus * far * (1.0 - cloudA) * 0.5;
    c = mix(c, uCloudLit * 1.1 + uSunCol * pow(mu, 8.0) * 0.6, ciA);
    c = mix(c, cc, cloudA);
  }

  // The disc, unless cloud is in front of it.
  float disc = smoothstep(1.0 - uSunDisc, 1.0 - uSunDisc * 0.75, dot(d, l));
  c += uSunCol * disc * uSunPower * (1.0 - cloudA) * (1.0 - uHide);
  // A fog bank swallows all of it.
  c = mix(c, mix(bottom, top, pow(h, 0.65)), uHide);
  // The haze over the horizon, cloud and all: the sea goes into the same.
  float up = max(d.y, 0.0);
  c = mix(c, haze + glow * uGlow * (1.0 - uHide), hazeK * exp(-up * (14.0 + up * 40.0)));
  gl_FragColor = vec4(c, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

/**
 * Turn an ordinary sky dome into the Ultra one, keeping its `top` and
 * `bottom` uniforms (the very same objects, so whatever changes them before
 * or after still does).
 *
 * @param sky      the dome skyDome made
 * @param preset   'day', 'dawn', 'dusk' or 'night'
 * @param lightDir the direction to the sun (or moon)
 * @param lightCol its colour
 * @param overcast 0 clear .. 1 a lid of cloud
 * @param dark     how much of the light a typhoon has left (1 for none)
 * @param fog      whether a fog bank is down
 */
export function ultraSky(sky, { preset, lightDir, lightCol, overcast = 0, dark = 1, fog = false }) {
  const old = sky.material;
  const night = preset === 'night';
  const day = preset === 'day';
  const sun = new THREE.Color(lightCol);
  // The cloud's two colours: what the sun lights, and the shadowed underside.
  const lit = night ? new THREE.Color(0x2a3646) : day ? new THREE.Color(0xe4e9ee) : new THREE.Color(0xd8b8a0);
  const under = night ? new THREE.Color(0x0b1119) : day ? new THREE.Color(0x737f8b) : new THREE.Color(0x4a4650);
  // Grey and heavy under an overcast, and dark in a typhoon.
  lit.lerp(new THREE.Color(night ? 0x1a2028 : 0x8a939b), overcast * 0.75).multiplyScalar(dark);
  under.lerp(new THREE.Color(night ? 0x07090c : 0x3a4148), overcast * 0.8).multiplyScalar(dark);
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide,
    depthWrite: false,
    uniforms: {
      top: old.uniforms.top,
      bottom: old.uniforms.bottom,
      haze: old.uniforms.haze,
      hazeK: old.uniforms.hazeK,
      uSunDir: { value: lightDir.clone().normalize() },
      uSunCol: { value: sun },
      // The moon is the sun's size in the sky, and far dimmer.
      uSunDisc: { value: night ? 0.00012 : 0.00010 },
      uSunPower: { value: (night ? 4 : day ? 60 : 40) * (1 - overcast * 0.85) * dark },
      uGlow: { value: (night ? 0.25 : 1) * (1 - overcast * 0.7) * dark },
      uCover: { value: Math.min(1, 0.18 + overcast * 0.95) },
      uCirrus: { value: night ? 0.3 : 1 - overcast },
      uCloudLit: { value: lit },
      uCloudDark: { value: under },
      uTime: { value: Math.random() * 1000 },
      uFlash: { value: 0 },
      uHide: { value: fog ? 1 : 0 },
    },
    vertexShader: SKY_VERT,
    fragmentShader: SKY_FRAG,
  });
  sky.material = mat;
  old.dispose();
  return mat;
}

/**
 * Lightning you can see: a forked bolt from the cloud base to the sea, a few
 * miles off, on a bearing of its own each strike. Drawn as ribbons turned to
 * the eye, far past white, so the bloom flares round them. Lives as long as
 * the flash the weather already lights the battle with (weather.js).
 */
export class Bolts {
  constructor(scene) {
    this.scene = scene;
    this.mat = new THREE.MeshBasicMaterial({
      color: new THREE.Color(14, 16, 22), transparent: true, opacity: 0,
      depthWrite: false, fog: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    });
    this.mesh = null;
    this.last = 0;
  }

  /** A new bolt, seen from `eye`, somewhere in front of it if `look` is given. */
  strike(eye, look = null) {
    if (this.mesh) { this.scene.remove(this.mesh); this.mesh.geometry.dispose(); }
    // Mostly where the captain is looking: lightning behind him is only the
    // flash, which the weather already gives.
    const ahead = look ? Math.atan2(look.x, look.z) : Math.random() * Math.PI * 2;
    const bearing = ahead + (Math.random() - 0.5) * (look && Math.random() < 0.75 ? 1.1 : Math.PI * 2);
    const range = 2500 + Math.random() * 5000;
    const x0 = eye.x + Math.sin(bearing) * range;
    const z0 = eye.z + Math.cos(bearing) * range;
    // Turned square to the eye, so a ribbon has width from here.
    const side = new THREE.Vector3(Math.cos(bearing), 0, -Math.sin(bearing));
    const pos = [];
    const ribbon = (pts, w) => {
      for (let i = 0; i + 1 < pts.length; i++) {
        const a = pts[i], b = pts[i + 1];
        const wa = w * (1 - (i / pts.length) * 0.4), wb = w * (1 - ((i + 1) / pts.length) * 0.4);
        const a0 = a.clone().addScaledVector(side, -wa), a1 = a.clone().addScaledVector(side, wa);
        const b0 = b.clone().addScaledVector(side, -wb), b1 = b.clone().addScaledVector(side, wb);
        pos.push(...a0.toArray(), ...a1.toArray(), ...b1.toArray(), ...a0.toArray(), ...b1.toArray(), ...b0.toArray());
      }
    };
    // The main channel: down from the cloud in jagged steps.
    const top = 1400 + Math.random() * 500;
    const main = [];
    let p = new THREE.Vector3(x0, top, z0);
    main.push(p.clone());
    const steps = 22;
    for (let i = 1; i <= steps; i++) {
      p = p.clone();
      p.y = top * (1 - i / steps);
      p.addScaledVector(side, (Math.random() - 0.5) * 140);
      main.push(p.clone());
    }
    const width = 2.2 + range / 1800;
    ribbon(main, width);
    // And a few forks off it that die out in the air.
    for (let f = 0; f < 3; f++) {
      const from = 3 + Math.floor(Math.random() * 10);
      let q = main[from].clone();
      const dir = Math.random() < 0.5 ? -1 : 1;
      const fork = [q.clone()];
      for (let i = 0; i < 6 + Math.random() * 5; i++) {
        q = q.clone();
        q.y -= 40 + Math.random() * 60;
        q.addScaledVector(side, dir * (30 + Math.random() * 70));
        fork.push(q.clone());
      }
      ribbon(fork, width * 0.45);
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 19;
    this.scene.add(this.mesh);
  }

  /** `bolt` is the weather's strike clock: 1 when it goes, running down to 0. */
  update(bolt, eye, look = null) {
    if (bolt > this.last + 0.5) this.strike(eye, look);
    this.last = bolt;
    // On for the first hard flash and the softer second one, as the light is.
    const t = bolt;
    const on = t > 0 ? Math.exp(-(1 - t) * 7.0) + 0.6 * Math.exp(-Math.abs(t - 0.72) * 22.0) : 0;
    this.mat.opacity = Math.min(1, on);
    if (this.mesh) this.mesh.visible = on > 0.01;
  }

  dispose() {
    if (this.mesh) { this.scene.remove(this.mesh); this.mesh.geometry.dispose(); }
    this.mat.dispose();
  }
}

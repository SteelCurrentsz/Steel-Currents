// The light a sky gives, on everything under it.
//
// A ship in the open is lit twice: by the sun, and by the whole of the sky and
// sea round her. The second used to be a hemisphere light -- one colour from
// above and one from below -- at about half of what the sky drawn over her
// would have given, so whatever was turned from the sun went black. Here the
// sky that is drawn is what lights her: the dome (cloudsky.js), cloud, haze and
// the glow round the sun, over the sea she floats on, is photographed once into
// a small environment map and three.js lights every material with it
// (`scene.environment`), each surface by the part of the sky it faces.
//
// It is made when the scene is, so every shader is compiled with it from the
// start, and once more when the sky's cloud has all been worked out. After that
// it costs a pixel one look; nothing is done a frame. 336 x 256, 0.7 MB.
import * as THREE from '../../../vendor/three.module.js';
import { away } from './seafft.js';

/** A face of the cube it is made from. A sky has nothing in it finer than its light shows. */
const SIZE = 64;

/**
 * The light of each hour: the sun's strength and colour, how much of the sky's
 * own light is let on to things (`env`), and the even fill under both.
 */
export const HOURS = {
  day: { sun: 4.4, sunCol: 0xffeccf, env: 1.9, fill: 0.8, sky: 0x9db0c0, ground: 0x2b3c48 },
  dawn: { sun: 3.9, sunCol: 0xffc394, env: 1.5, fill: 0.6, sky: 0x7c8aa2, ground: 0x2a2a33 },
  dusk: { sun: 4.2, sunCol: 0xffb27c, env: 1.65, fill: 0.6, sky: 0x76829c, ground: 0x2a2a33 },
  night: { sun: 1.7, sunCol: 0x9fb4d8, env: 4.3, fill: 1.2, sky: 0x44597a, ground: 0x111a26 },
};

/**
 * Smoke, blasts and splashes are pictures already lit, and are weighed for a sun and an even sky of
 * these strengths, with nothing off the environment: the brighter sun the steel has burnt them flat
 * white. Hung on the lamps for whoever lights a film (litBy in explosion.js, nuke.js).
 */
const FILM = { day: [2.5, 1.25], dawn: [2.2, 1.2], dusk: [2.3, 1.25], night: [0.95, 0.62] };
export function filmLight(sun, hemi, hour = 'day') {
  const H = HOURS[hour] || HOURS.night, F = FILM[hour] || FILM.night;
  sun.userData.film = F[0] / H.sun;
  hemi.userData.film = F[1] / H.fill;
}

const SEA_VERT = /* glsl */`
varying vec3 vDir;
void main() { vDir = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`;
// The sea as a light: dark looked down into, the sky's own haze looked along.
const SEA_FRAG = /* glsl */`
uniform vec3 uNear, uFar;
varying vec3 vDir;
void main() {
  float down = clamp(-normalize(vDir).y, 0.0, 1.0);
  gl_FragColor = vec4(mix(uNear, uFar, pow(1.0 - down, 5.0)), 1.0);
}`;

export class SkyLight {
  /**
   * @param renderer the game's renderer
   * @param scene    what it lights
   */
  constructor(renderer, scene) {
    this.renderer = renderer;
    this.scene = scene;
    this.rt = null;
    this.clouds = null;
    this.waiting = false;
    this.strength = 1;
  }

  /**
   * What the light comes from.
   * @param o.sky      the dome's material (dressSky)
   * @param o.clouds   its cloud: made again when that is all there
   * @param o.sea      the colour looked down into the water
   * @param o.haze     the colour where sea and sky meet
   * @param o.strength how much of it is let on to things
   */
  set({ sky, clouds = null, sea, haze, strength = 1 }) {
    this.clouds = clouds;
    this.strength = strength;
    this.free();
    try {
      const room = this.room = new THREE.Scene();
      const dome = new THREE.Mesh(new THREE.SphereGeometry(10, 32, 24), sky);
      const water = new THREE.Mesh(
        new THREE.SphereGeometry(9, 32, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2),
        new THREE.ShaderMaterial({ vertexShader: SEA_VERT, fragmentShader: SEA_FRAG, side: THREE.BackSide, toneMapped: false,
          uniforms: { uNear: { value: new THREE.Color(sea) }, uFar: { value: new THREE.Color(haze) } } }),
      );
      dome.frustumCulled = water.frustumCulled = false;
      room.add(dome, water);
      this.water = water;
      this.dome = dome;
      this.bake();
      this.waiting = !!clouds && !clouds.done;
    } catch (e) {
      // No environment, then: the hemisphere light alone, brought up to do for both.
      console.warn('Steel Currents: no sky light', e);
      this.free();
    }
    return this;
  }

  /** Photograph it. */
  bake() {
    const r = this.renderer, sh = r.shadowMap, was = sh && [sh.autoUpdate, sh.needsUpdate];
    if (sh) { sh.autoUpdate = false; sh.needsUpdate = false; }
    const k = this.clouds?.uniforms.uCloudK.value, seen = k ? k.x : 0;
    // The cloud fades in on the screen; the light has all of it at once.
    if (k && this.clouds.done && !this.clouds.dead) k.x = 1;
    const make = new THREE.PMREMGenerator(r);
    let rt = null;
    try { rt = make.fromScene(this.room, 0, 0.1, 50, { size: SIZE }); } finally {
      make.dispose();
      if (k) k.x = seen;
      if (sh) { sh.autoUpdate = was[0]; sh.needsUpdate = was[1]; }
    }
    const old = this.rt;
    this.rt = rt;
    this.scene.environment = rt.texture;
    this.scene.environmentIntensity = this.strength;
    this.card = this.onCard();
    old?.dispose();
  }

  onCard() { try { return this.renderer.properties.get(this.rt.texture).__webglTexture || null; } catch { return null; } }

  /** Each frame, before drawing. Nothing, but when the cloud comes in or the card has let go of it all. */
  update() {
    if (!this.rt || away(this.renderer)) return;
    // (None at all, if it was taken while the card was away.)
    const lost = !this.card || this.onCard() !== this.card;
    if (lost || (this.waiting && this.clouds.done)) {
      // Let go of by the card, there is nothing left of the old one to give back.
      if (lost) this.rt = null; else this.waiting = false;
      try { this.bake(); } catch (e) { console.warn('Steel Currents: no sky light', e); }
    }
  }

  /** How much of it there is just now: none under the sea, which has light of its own. */
  dim(k) { this.scene.environmentIntensity = this.strength * k; }

  free() {
    if (this.scene.environment && this.rt && this.scene.environment === this.rt.texture) this.scene.environment = null;
    this.rt?.dispose();
    this.dome?.geometry.dispose();
    this.water?.geometry.dispose();
    this.water?.material.dispose();
    this.rt = this.room = this.dome = this.water = null;
    this.waiting = false;
  }

  dispose() { this.free(); this.clouds = null; }
}

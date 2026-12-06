// Ultra Graphics: what a battle is drawn with when the captain has asked for
// the best picture the machine can give, over and above the High preset.
//
// Two things the other presets do not have:
//
//  - The sun casts shadows. A box of shadow map follows wherever the camera is
//    looking, so the ships in view -- her turrets on her deck, her bridge on
//    her funnel, one ship's upperworks on the next -- throw real shadows, at a
//    texel of about a fifth of a metre. Further off there is no shadow; it
//    would be too small to see.
//
//  - The frame is drawn in high dynamic range and finished afterwards: a
//    multisampled half-float target (so nothing loses its antialiasing), a
//    bloom that lets muzzle flashes, fires, searchlights and the sun on the
//    water spill light the way a camera lens does, and a light colour grade
//    (a little contrast and a soft vignette) before the tone mapping.
//
// The post-processing passes are three.js's own, bundled against the game's
// copy of three.js in vendor/postfx.module.js. To rebuild that file after an
// update of three: node build/vendor-postfx.mjs build/vendor-postfx-entry.js vendor/postfx.module.js
import * as THREE from '../../../vendor/three.module.js';
import { EffectComposer, RenderPass, UnrealBloomPass, OutputPass, ShaderPass } from '../../../vendor/postfx.module.js';

/** How far the shadow box reaches either side of where the camera looks, in metres. */
const SHADOW_HALF = 420;
const SHADOW_MAP = 4096;

// A little contrast and saturation, and a soft darkening of the corners. In
// linear light, before the tone mapping, so it never clips.
const GRADE = {
  name: 'UltraGrade',
  uniforms: {
    tDiffuse: { value: null },
    uContrast: { value: 1.03 },
    uSaturation: { value: 1.06 },
    uVignette: { value: 0.22 },
  },
  vertexShader: /* glsl */`
    varying vec2 vUv;
    void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: /* glsl */`
    uniform sampler2D tDiffuse;
    uniform float uContrast, uSaturation, uVignette;
    varying vec2 vUv;
    void main() {
      vec4 c = texture2D(tDiffuse, vUv);
      vec3 col = max(c.rgb, 0.0);
      float l = dot(col, vec3(0.2126, 0.7152, 0.0722));
      col = mix(vec3(l), col, uSaturation);
      // Contrast about a mid grey, in a log-ish space so the highlights keep.
      col = pow(col / 0.18, vec3(uContrast)) * 0.18;
      vec2 d = vUv - 0.5;
      col *= 1.0 - uVignette * smoothstep(0.25, 0.85, dot(d, d) * 2.0);
      gl_FragColor = vec4(col, c.a);
    }`,
};

export class UltraFX {
  /**
   * @param renderer the game's renderer
   * @param scene    the battle's THREE.Scene
   * @param camera   the battle's camera
   * @param sun      the battle's sun (a DirectionalLight in the scene)
   * @param opts.night  whether it is night: less bloom threshold, so lamps and fires glow
   */
  constructor(renderer, scene, camera, sun, { night = false } = {}) {
    this.renderer = renderer;
    this.scene = scene;
    this.camera = camera;
    this.sun = sun;
    this.lightDir = sun.position.clone().normalize();

    // Shadows.
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFShadowMap;
    sun.castShadow = true;
    const s = sun.shadow;
    s.mapSize.set(SHADOW_MAP, SHADOW_MAP);
    s.camera.left = -SHADOW_HALF; s.camera.right = SHADOW_HALF;
    s.camera.top = SHADOW_HALF; s.camera.bottom = -SHADOW_HALF;
    s.camera.near = 10; s.camera.far = 6000;
    s.camera.updateProjectionMatrix();
    s.bias = -0.00025;
    s.normalBias = 0.35;
    s.radius = 2;
    scene.add(sun.target);
    this.focus = new THREE.Vector3();
    this.tagged = new WeakSet();
    this.tagClock = 0;

    // The finishing chain.
    const size = renderer.getDrawingBufferSize(new THREE.Vector2());
    const target = new THREE.WebGLRenderTarget(Math.max(1, size.x), Math.max(1, size.y), {
      type: THREE.HalfFloatType,
      samples: renderer.capabilities.isWebGL2 === false ? 0 : 4,
    });
    this.composer = new EffectComposer(renderer, target);
    this.composer.setPixelRatio(1);
    this.composer.setSize(size.x, size.y);
    this.composer.addPass(new RenderPass(scene, camera));
    this.bloom = new UnrealBloomPass(new THREE.Vector2(size.x, size.y),
      night ? 0.55 : 0.32, 0.45, night ? 0.75 : 1.05);
    this.composer.addPass(this.bloom);
    this.grade = new ShaderPass(GRADE);
    this.composer.addPass(this.grade);
    this.composer.addPass(new OutputPass());
    this.size = size.clone();
  }

  /**
   * Give the ships' meshes their shadows: whatever is solid casts one, and
   * whatever is lit by the sun takes them. Run over the scene now and then, so
   * a ship that has just come into the battle, or a piece blown off one, is
   * caught too. Decals, glass, smoke and anything drawn without bounds are
   * left alone: they would only shadow the plate they lie on.
   */
  tag(roots) {
    for (const root of roots) {
      if (!root) continue;
      root.traverse((o) => {
        if (!o.isMesh || this.tagged.has(o)) return;
        this.tagged.add(o);
        const m = Array.isArray(o.material) ? o.material[0] : o.material;
        if (!m || m.transparent || m.polygonOffset || o.isPoints || o.isLine || o.isSprite) return;
        if (o.frustumCulled === false && !o.isInstancedMesh) return;
        o.castShadow = true;
        if (m.isMeshStandardMaterial || m.isMeshLambertMaterial || m.isMeshPhongMaterial) o.receiveShadow = true;
      });
    }
  }

  /** Each frame, before drawing: put the shadow box where the camera is looking. */
  update(dt, roots) {
    this.tagClock -= dt;
    if (this.tagClock <= 0) { this.tag(roots); this.tagClock = 1; }

    const cam = this.camera;
    const fwd = cam.getWorldDirection(TMP);
    let reach = 300;
    // Where the line of sight meets the sea, if it does within a sensible
    // distance; otherwise a little way ahead of the eye.
    if (fwd.y < -0.02) reach = Math.min(900, cam.position.y / -fwd.y);
    this.focus.copy(cam.position).addScaledVector(fwd, Math.min(reach, 900) * 0.6);
    this.focus.y = 0;
    // Snapped to the shadow map's texels, so the shadows do not crawl as the
    // camera moves.
    const texel = (SHADOW_HALF * 2) / SHADOW_MAP;
    this.focus.x = Math.round(this.focus.x / texel) * texel;
    this.focus.z = Math.round(this.focus.z / texel) * texel;
    this.sun.target.position.copy(this.focus);
    this.sun.position.copy(this.focus).addScaledVector(this.lightDir, 3000);
    this.sun.target.updateMatrixWorld();
    this.sun.updateMatrixWorld();
  }

  resize() {
    const size = this.renderer.getDrawingBufferSize(TMP2);
    if (size.equals(this.size)) return;
    this.size.copy(size);
    this.composer.setSize(size.x, size.y);
    this.bloom.setSize(size.x, size.y);
  }

  /** Draw the frame through the finishing chain. */
  render() {
    this.resize();
    this.composer.render();
  }

  dispose() {
    try {
      for (const p of this.composer.passes) p.dispose?.();
      this.composer.dispose();
      this.sun.shadow.map?.dispose();
    } catch { /* half built */ }
    this.sun.castShadow = false;
    this.renderer.shadowMap.enabled = false;
  }
}

const TMP = new THREE.Vector3();
const TMP2 = new THREE.Vector2();

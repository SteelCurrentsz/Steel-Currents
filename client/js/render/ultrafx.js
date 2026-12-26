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
    uGrain: { value: 0.035 },
    uFringe: { value: 0.004 },
    uTime: { value: 0 },
    uRes: { value: new THREE.Vector2(1, 1) },
  },
  vertexShader: /* glsl */`
    varying vec2 vUv;
    void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: /* glsl */`
    uniform sampler2D tDiffuse;
    uniform float uContrast, uSaturation, uVignette, uGrain, uFringe, uTime;
    uniform vec2 uRes;
    varying vec2 vUv;
    float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
    void main() {
      // A lens's colour fringe: red and blue a hair apart towards the edges.
      vec2 d0 = vUv - 0.5;
      vec2 off = d0 * dot(d0, d0) * uFringe;
      vec4 c = texture2D(tDiffuse, vUv);
      c.r = texture2D(tDiffuse, vUv + off).r;
      c.b = texture2D(tDiffuse, vUv - off).b;
      vec3 col = max(c.rgb, 0.0);
      float l = dot(col, vec3(0.2126, 0.7152, 0.0722));
      col = mix(vec3(l), col, uSaturation);
      // Contrast about a mid grey, in a log-ish space so the highlights keep.
      col = pow(col / 0.18, vec3(uContrast)) * 0.18;
      vec2 d = vUv - 0.5;
      col *= 1.0 - uVignette * smoothstep(0.25, 0.85, dot(d, d) * 2.0);
      // Film grain: finer than a pixel's worth of noise, moving every frame,
      // strongest in the mid tones the way a film stock's is.
      float g = hash(floor(vUv * uRes) + fract(uTime * 7.31) * 517.0) - 0.5;
      float lum = dot(col, vec3(0.2126, 0.7152, 0.0722));
      col *= 1.0 + g * uGrain * (1.0 - smoothstep(0.4, 4.0, lum)) * 2.0;
      gl_FragColor = vec4(col, c.a);
    }`,
};

// Light through the air from the sun: shafts streaming out past whatever
// stands in front of it (a ship's upperworks, a column of smoke, the gaps in
// the cloud), a horizontal streak and a few faint ghosts of the lens -- all
// of it only as strong as the sun is actually showing, so a ship's funnel
// across the sun puts the flare out.
const RAYS = {
  name: 'UltraRays',
  uniforms: {
    tDiffuse: { value: null },
    uSun: { value: new THREE.Vector2(0.5, 0.5) },
    uVis: { value: 0 },
    uStrength: { value: 0.6 },
    uThresh: { value: 1.6 },
    uAspect: { value: 1.6 },
    uTint: { value: new THREE.Color(1, 0.92, 0.8) },
  },
  vertexShader: GRADE.vertexShader,
  fragmentShader: /* glsl */`
    uniform sampler2D tDiffuse;
    uniform vec2 uSun;
    uniform float uVis, uStrength, uThresh, uAspect;
    uniform vec3 uTint;
    varying vec2 vUv;
    const int N = RAY_STEPS;
    vec3 bright(vec2 uv) {
      if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) return vec3(0.0);
      vec3 s = texture2D(tDiffuse, uv).rgb;
      float l = dot(s, vec3(0.2126, 0.7152, 0.0722));
      return min(s, vec3(30.0)) * smoothstep(uThresh, uThresh * 2.5, l);
    }
    // Only light near the sun throws shafts: the glitter on the water under
    // it is bright too, but it is not where the light is coming from.
    vec3 source(vec2 uv) {
      float r = length((uv - uSun) * vec2(uAspect, 1.0));
      return bright(uv) * smoothstep(0.32, 0.02, r);
    }
    void main() {
      vec4 base = texture2D(tDiffuse, vUv);
      if (uVis <= 0.001) { gl_FragColor = base; return; }
      // Shafts: a march from this pixel towards the sun, gathering the light
      // that is getting through on the way.
      vec2 step = (vUv - uSun) / float(N) * 0.9;
      vec2 uv = vUv;
      float decay = 1.0;
      vec3 acc = vec3(0.0);
      float jitter = fract(sin(dot(vUv, vec2(12.9898, 78.233))) * 43758.5453);
      uv -= step * jitter;
      for (int i = 0; i < N; i++) {
        uv -= step;
        acc += source(uv) * decay;
        decay *= 0.955;
      }
      acc *= uStrength / float(N);
      // How much of the sun is showing, from a few taps round it.
      vec2 px = vec2(0.004 / uAspect, 0.004);
      float shown = 0.0;
      shown += dot(bright(uSun), vec3(0.33));
      shown += dot(bright(uSun + vec2(px.x, 0.0)), vec3(0.33));
      shown += dot(bright(uSun - vec2(px.x, 0.0)), vec3(0.33));
      shown += dot(bright(uSun + vec2(0.0, px.y)), vec3(0.33));
      shown += dot(bright(uSun - vec2(0.0, px.y)), vec3(0.33));
      shown = clamp(shown / 40.0, 0.0, 1.0);
      // The streak, and the ghosts strung along the line through the middle.
      vec2 dv = (vUv - uSun) * vec2(uAspect, 1.0);
      vec3 flare = uTint * exp(-abs(dv.y) * 260.0) * exp(-abs(dv.x) * 3.0) * 0.5;
      vec2 axis = vec2(0.5) - uSun;
      for (int k = 0; k < 4; k++) {
        float f = k == 0 ? 0.55 : k == 1 ? 1.25 : k == 2 ? 1.65 : 2.1;
        float r = k == 0 ? 0.05 : k == 1 ? 0.025 : k == 2 ? 0.09 : 0.04;
        vec3 tint = k == 0 ? vec3(0.4, 0.6, 1.0) : k == 1 ? vec3(1.0, 0.7, 0.4) : k == 2 ? vec3(0.5, 1.0, 0.7) : vec3(0.9, 0.5, 1.0);
        vec2 gc = uSun + axis * f;
        float gd = length((vUv - gc) * vec2(uAspect, 1.0));
        flare += tint * smoothstep(r, r * 0.6, gd) * 0.035;
      }
      gl_FragColor = vec4(base.rgb + (acc * uTint + flare * shown) * uVis, base.a);
    }`,
};

export class UltraFX {
  /**
   * @param renderer the game's renderer
   * @param scene    the battle's THREE.Scene
   * @param camera   the battle's camera
   * @param sun      the battle's sun (a DirectionalLight in the scene)
   * @param opts.night  whether it is night: less bloom threshold, so lamps and fires glow
   * @param opts.lite   Ultra Graphics Lite: every effect, cheaper -- a 2048
   *                    shadow map over a smaller box, redrawn every other
   *                    frame; two samples, not four; a shorter march for the
   *                    shafts; the bloom at half size
   */
  constructor(renderer, scene, camera, sun, { night = false, lite = false } = {}) {
    this.lite = lite;
    const shadowMap = lite ? 2048 : SHADOW_MAP;
    const shadowHalf = lite ? 300 : SHADOW_HALF;
    this.shadowMap = shadowMap;
    this.shadowHalf = shadowHalf;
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
    s.mapSize.set(shadowMap, shadowMap);
    s.camera.left = -shadowHalf; s.camera.right = shadowHalf;
    s.camera.top = shadowHalf; s.camera.bottom = -shadowHalf;
    s.camera.near = 10; s.camera.far = 6000;
    s.camera.updateProjectionMatrix();
    s.bias = -0.00025;
    s.normalBias = 0.35;
    s.radius = 2;
    // Lite: the shadow map is drawn every other frame. Ships move a few
    // centimetres a frame; nobody sees their shadow a frame behind.
    renderer.shadowMap.autoUpdate = !lite;
    renderer.shadowMap.needsUpdate = true;
    this.frame = 0;
    scene.add(sun.target);
    this.focus = new THREE.Vector3();
    this.tagged = new WeakSet();
    this.tagClock = 0;

    // The finishing chain.
    const size = renderer.getDrawingBufferSize(new THREE.Vector2());
    const target = new THREE.WebGLRenderTarget(Math.max(1, size.x), Math.max(1, size.y), {
      type: THREE.HalfFloatType,
      samples: renderer.capabilities.isWebGL2 === false ? 0 : lite ? 2 : 4,
    });
    this.composer = new EffectComposer(renderer, target);
    this.composer.setPixelRatio(1);
    this.composer.setSize(size.x, size.y);
    this.composer.addPass(new RenderPass(scene, camera));
    this.rays = new ShaderPass({ ...RAYS, defines: { RAY_STEPS: lite ? 20 : 48 } });
    this.rays.uniforms.uStrength.value = night ? 0.12 : 0.6;
    this.rays.uniforms.uThresh.value = night ? 2.0 : 1.6;
    this.composer.addPass(this.rays);
    this.bloomScale = lite ? 0.5 : 1;
    this.bloom = new UnrealBloomPass(new THREE.Vector2(size.x * this.bloomScale, size.y * this.bloomScale),
      night ? 0.5 : 0.24, 0.45, night ? 0.85 : 1.1);
    this.composer.addPass(this.bloom);
    this.grade = new ShaderPass(GRADE);
    this.composer.addPass(this.grade);
    this.composer.addPass(new OutputPass());
    this.size = size.clone();
    this.grade.uniforms.uRes.value.copy(size);
    this.clock = 0;
    // How much the sun shows through the weather: set by the scene.
    this.sunShow = 1;
    this.night = night;
    // The sun on the smoke (see smokelight.js): one set, shared by every
    // smoke shader that takes it, set each frame.
    this.smokeU = {
      uSunView: { value: new THREE.Vector3(0, 1, 0) },
      uSmokeSun: { value: new THREE.Color(1.5, 1.4, 1.25) },
      uSmokeShadow: { value: new THREE.Color(0.5, 0.56, 0.66) },
      uSmokeAmt: { value: 0.8 },
    };
    this.hemi = null;
    scene.traverse((o) => { if (!this.hemi && o.isHemisphereLight) this.hemi = o; });
  }

  /** Light this smoke material by the sun (its shader carries SMOKE_SUN). */
  litSmoke(mat) {
    if (!mat || !mat.isShaderMaterial) return;
    Object.assign(mat.uniforms, this.smokeU);
    mat.defines = { ...(mat.defines || {}), ULTRA: '' };
    mat.needsUpdate = true;
  }

  /** Undo litSmoke: the smoke shaded as it is without Ultra. */
  static unlitSmoke(mat) {
    if (!mat || !mat.defines || !('ULTRA' in mat.defines)) return;
    delete mat.defines.ULTRA;
    mat.needsUpdate = true;
  }

  /** The smoke's light for this frame: the sun as the camera now sees it. */
  lightSmoke() {
    const u = this.smokeU;
    u.uSunView.value.copy(this.lightDir).transformDirection(this.camera.matrixWorldInverse);
    // The sun's colour, kept to its hue and brought up to a strong light.
    const c = this.sun.color;
    const m = Math.max(c.r, c.g, c.b, 1e-3);
    const k = this.night ? 1.05 : 1.55;
    u.uSmokeSun.value.setRGB(c.r / m * k, c.g / m * k, c.b / m * k);
    // The shadowed side takes the sky's colour.
    if (this.hemi) {
      const h = this.hemi.color;
      const hm = Math.max(h.r, h.g, h.b, 1e-3);
      u.uSmokeShadow.value.setRGB(h.r / hm * 0.5, h.g / hm * 0.5, h.b / hm * 0.5);
    }
    u.uSmokeAmt.value = (this.night ? 0.45 : 0.9) * (0.3 + 0.7 * this.sunShow);
  }

  /**
   * Fire, flashes and glows let go past white, so the bloom catches them:
   * every additive effect shader in the scene has its colour scaled at the
   * end of its main(). Done once, as the battle is built, before any of them
   * is compiled.
   */
  boostAdditive(root, gain = 2) {
    root.traverse((o) => {
      for (const m of Array.isArray(o.material) ? o.material : o.material ? [o.material] : []) {
        if (!m.isShaderMaterial || m.blending !== THREE.AdditiveBlending || m.userData.hdr) continue;
        const src = m.fragmentShader;
        const at = src.lastIndexOf('}');
        const main = src.indexOf('void main');
        // Only where main() is the last thing in the shader.
        if (main < 0 || at < main || /\b(?:vec[234]|float|void)\s+\w+\s*\([^;]*\)\s*\{/.test(src.slice(src.indexOf('{', main) + 1))) continue;
        m.userData.hdrSrc = src;
        m.fragmentShader = `${src.slice(0, at)}  gl_FragColor.rgb *= ${gain.toFixed(2)};\n}${src.slice(at + 1)}`;
        m.userData.hdr = true;
        m.needsUpdate = true;
      }
    });
  }

  /** Undo boostAdditive: every boosted shader back to what it was. */
  static unboostAdditive(root) {
    root.traverse((o) => {
      for (const m of Array.isArray(o.material) ? o.material : o.material ? [o.material] : []) {
        if (!m.userData || !m.userData.hdr || m.userData.hdrSrc === undefined) continue;
        m.fragmentShader = m.userData.hdrSrc;
        delete m.userData.hdr;
        delete m.userData.hdrSrc;
        m.needsUpdate = true;
      }
    });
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
    const texel = (this.shadowHalf * 2) / this.shadowMap;
    this.focus.x = Math.round(this.focus.x / texel) * texel;
    this.focus.z = Math.round(this.focus.z / texel) * texel;
    this.sun.target.position.copy(this.focus);
    this.sun.position.copy(this.focus).addScaledVector(this.lightDir, 3000);
    this.sun.target.updateMatrixWorld();
    this.sun.updateMatrixWorld();
    if (this.lite && (this.frame++ & 1) === 0) this.renderer.shadowMap.needsUpdate = true;
  }

  resize() {
    const size = this.renderer.getDrawingBufferSize(TMP2);
    if (size.equals(this.size)) return;
    this.size.copy(size);
    this.composer.setSize(size.x, size.y);
    this.bloom.setSize(size.x * this.bloomScale, size.y * this.bloomScale);
    this.grade.uniforms.uRes.value.copy(size);
  }

  /** Where the sun is on the screen, and how much of the flare to show. */
  aimRays() {
    const cam = this.camera;
    const u = this.rays.uniforms;
    const fwd = cam.getWorldDirection(TMP);
    const facing = fwd.dot(this.lightDir);
    SUNP.copy(cam.position).addScaledVector(this.lightDir, 10000).project(cam);
    u.uSun.value.set(SUNP.x * 0.5 + 0.5, SUNP.y * 0.5 + 0.5);
    const edge = Math.max(Math.abs(SUNP.x), Math.abs(SUNP.y));
    // (Under the sea the shafts are the water's own: see underwater.js.)
    u.uVis.value = facing <= 0 || this.under ? 0
      : THREE.MathUtils.smoothstep(facing, 0, 0.35) * (1 - THREE.MathUtils.smoothstep(edge, 1.0, 1.8)) * this.sunShow;
    u.uAspect.value = this.size.x / Math.max(1, this.size.y);
  }

  /** Draw the frame through the finishing chain. */
  render() {
    this.resize();
    this.clock += 1 / 60;
    this.grade.uniforms.uTime.value = this.clock;
    this.aimRays();
    this.lightSmoke();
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
    this.renderer.shadowMap.autoUpdate = true;
    // Whatever was given a shadow gives it up, so nothing is left asking for
    // a shadow map that is no longer drawn.
    this.scene.traverse((o) => {
      if (!o.isMesh || !this.tagged.has(o)) return;
      if (o.castShadow || o.receiveShadow) {
        o.castShadow = false;
        o.receiveShadow = false;
        for (const m of Array.isArray(o.material) ? o.material : [o.material]) if (m) m.needsUpdate = true;
      }
    });
  }
}

const TMP = new THREE.Vector3();
const TMP2 = new THREE.Vector2();
const SUNP = new THREE.Vector3();

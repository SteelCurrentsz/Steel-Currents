// The finishing chain: what a battle is drawn through when the captain has asked
// for High quality or Ultra Graphics.
//
// The frame is drawn in high dynamic range and finished afterwards: a
// multisampled half-float target (so nothing loses its antialiasing), a bloom
// that lets muzzle flashes, fires, searchlights and the sun on the water spill
// light the way a camera lens does, the sun's shafts, and a light grade with the
// tone mapping in the one last pass. The High quality has the same without the
// shafts (`plain`). The sun's shadows are sunshadow.js's, in every mode that has
// them.
//
// What keeps its memory down: only the target the scene is drawn into is
// multisampled and has depth (three.js's composer makes two alike), at twice
// where there are already two pixels a point, and the bloom is worked at half size.
//
// The post-processing passes are three.js's own, bundled against the game's
// copy of three.js in vendor/postfx.module.js. To rebuild that file after an
// update of three: node build/vendor-postfx.mjs build/vendor-postfx-entry.js vendor/postfx.module.js
import * as THREE from '../../../vendor/three.module.js';
import { SceneDepth } from './softsmoke.js';
import { EffectComposer, RenderPass, UnrealBloomPass, ShaderPass } from '../../../vendor/postfx.module.js';

// A little contrast and saturation, and a soft darkening of the corners. In
// linear light, before the tone mapping, so it never clips.
const GRADE = {
  name: 'UltraGrade',
  uniforms: {
    tDiffuse: { value: null },
    uContrast: { value: 1.03 },
    uSaturation: { value: 1.06 },
    uVignette: { value: 0.18 },
    uGrain: { value: 0.018 },
    uTime: { value: 0 },
    uRes: { value: new THREE.Vector2(1, 1) },
  },
  vertexShader: /* glsl */`
    varying vec2 vUv;
    void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: /* glsl */`
    uniform sampler2D tDiffuse;
    uniform float uContrast, uSaturation, uVignette, uGrain, uTime;
    uniform vec2 uRes;
    varying vec2 vUv;
    float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
    void main() {
      vec4 c = texture2D(tDiffuse, vUv);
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
      gl_FragColor = vec4(col, 1.0);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`,
};

// Light through the air from the sun: shafts streaming out past whatever
// stands in front of it (a ship's upperworks, a column of smoke, the gaps in
// the cloud). No streak and no ghosts of a lens: the sun itself is never seen
// (the owner's asking), only its rays.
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
      gl_FragColor = vec4(base.rgb + acc * uTint * uVis, base.a);
    }`,
};

export class UltraFX {
  /**
   * @param renderer the game's renderer
   * @param scene    the battle's THREE.Scene
   * @param camera   the battle's camera
   * @param sun      the battle's sun (a DirectionalLight in the scene)
   * @param opts.night  whether it is night: less bloom threshold, so lamps and fires glow
   * @param opts.lite   Ultra Graphics Lite: every effect, cheaper: a shorter
   *                    march for the shafts
   * @param opts.plain  the High quality's: no shafts at all
   */
  constructor(renderer, scene, camera, sun, { night = false, lite = false, plain = false } = {}) {
    this.lite = lite;
    this.plain = plain;
    this.renderer = renderer;
    this.scene = scene;
    this.camera = camera;
    this.sun = sun;
    this.lightDir = sun.position.clone().normalize();

    // The finishing chain.
    const size = renderer.getDrawingBufferSize(new THREE.Vector2());
    const target = new THREE.WebGLRenderTarget(Math.max(1, size.x), Math.max(1, size.y), {
      type: THREE.HalfFloatType,
      samples: renderer.capabilities.isWebGL2 === false ? 0 : lite || plain || size.x * size.y > 1.7e6 ? 2 : 4,
    });
    this.composer = new EffectComposer(renderer, target);
    this.composer.setPixelRatio(1);
    // The scene goes into the second of the two; the first is only ever written flat.
    const flat = this.composer.renderTarget1;
    flat.samples = 0;
    flat.depthBuffer = false;
    this.composer.setSize(size.x, size.y);
    // What is solid in the frame, for the smoke to lie against.
    this.depth = new SceneDepth(scene, this.composer.renderTarget2);
    this.composer.addPass(new RenderPass(scene, camera));
    this.rays = new ShaderPass({ ...RAYS, defines: { RAY_STEPS: lite ? 14 : 48 } });
    this.rays.uniforms.uStrength.value = night ? 0.12 : 0.6;
    this.rays.uniforms.uThresh.value = night ? 2.0 : 1.6;
    if (!plain) this.composer.addPass(this.rays);
    this.bloomScale = 0.5;
    this.bloom = new UnrealBloomPass(new THREE.Vector2(size.x * this.bloomScale, size.y * this.bloomScale),
      night ? 0.5 : 0.24, 0.45, night ? 0.9 : 1.15);
    this.composer.addPass(this.bloom);
    this.grade = new ShaderPass(GRADE);
    this.composer.addPass(this.grade);
    this.grade.needsSwap = false;
    this.size = size.clone();
    this.grade.uniforms.uRes.value.copy(size);
    this.clock = 0;
    // How much the sun shows through the weather: set by the scene.
    this.sunShow = 1;
    this.night = night;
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
    if (!this.plain) this.aimRays();
    // Always the same way round, whichever passes there are.
    this.composer.writeBuffer = this.composer.renderTarget1;
    this.composer.readBuffer = this.composer.renderTarget2;
    this.composer.render(1 / 60);
    this.depth.end();
  }

  /** What the scene is drawn into, for whatever compiles its shaders beforehand. */
  get target() { return this.composer.renderTarget2; }

  dispose() {
    this.depth?.dispose();
    try {
      for (const p of this.composer.passes) p.dispose?.();
      if (this.plain) this.rays.dispose?.();
      this.composer.dispose();
    } catch { /* half built */ }
  }
}

const TMP = new THREE.Vector3();
const TMP2 = new THREE.Vector2();
const SUNP = new THREE.Vector3();

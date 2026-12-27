// The glow in the air round whatever is burning or going off.
//
// Ultra Graphics gets this from its bloom, which wants the whole picture drawn
// over again several times. For the other modes it is drawn directly: a soft
// round of light about each of the brightest lamps the effects are keeping
// (Effects.lights), for which one small draw does. It is the air and the eye
// that do it, so it goes over whatever is near the fire, and there is more of
// it in thick weather and by night.
import * as THREE from '../../../vendor/three.module.js';

const MOST = 8;

const VERT = /* glsl */`
attribute vec4 at;        // where, and how broad
attribute vec3 tint;
varying vec2 vQ;
varying float vUp;
varying vec3 vTint;
void main() {
  vQ = position.xy * 2.0;
  vTint = tint;
  vec4 mv = viewMatrix * vec4(at.xyz, 1.0);
  // Brought toward the eye, so a mast in front of a fire does not cut it out.
  float near = min(at.w * 0.5, max(-mv.z - 4.0, 0.0) * 0.6);
  float k = (-mv.z - near) / max(-mv.z, 0.1);
  mv.xyz *= k;
  mv.xy += position.xy * at.w * 2.0 * k;
  // How far over the sea it is here, in its own breadths: it thins out before
  // it gets there, or the water would cut it off along a line.
  vec3 here = (cameraPosition - at.xyz) * (1.0 - k) + at.xyz;
  vUp = (here.y + vQ.y * at.w * k * viewMatrix[1][1]) / at.w;
  gl_Position = projectionMatrix * mv;
}`;

const FRAG = /* glsl */`
varying vec2 vQ;
varying float vUp;
varying vec3 vTint;
void main() {
  float r2 = dot(vQ, vQ);
  if (r2 >= 1.0) discard;
  float edge = 1.0 - r2;
  // Tight round the fire and very faint a long way out.
  float g = (0.055 / (r2 + 0.055) * 0.75 + exp(-r2 * 34.0) * 0.6) * edge * edge * smoothstep(-0.02, 0.30, vUp);
  gl_FragColor = vec4(vTint * g, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

export class Halos {
  /** @param air how thick the air is: 1 on a clear day, more by night or in rain. */
  constructor(scene, air = 1) {
    this.air = air;
    const g = new THREE.InstancedBufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
    g.setIndex([0, 1, 2, 0, 2, 3]);
    g.setAttribute('at', this.at = new THREE.InstancedBufferAttribute(new Float32Array(MOST * 4), 4).setUsage(THREE.DynamicDrawUsage));
    g.setAttribute('tint', this.tint = new THREE.InstancedBufferAttribute(new Float32Array(MOST * 3), 3).setUsage(THREE.DynamicDrawUsage));
    g.instanceCount = 0;
    this.geo = g;
    this.mat = new THREE.ShaderMaterial({
      vertexShader: VERT, fragmentShader: FRAG, transparent: true, depthWrite: false,
      blending: THREE.AdditiveBlending, fog: false,
    });
    this.mesh = new THREE.Mesh(g, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 18;
    this.mesh.visible = false;
    scene.add(this.mesh);
  }

  /** `lights` as Effects keeps them; nothing drawn for one too faint to see from the eye. */
  update(lights, camera, off = false) {
    let n = 0;
    if (!off) for (const { light: l } of lights) {
      if (n >= MOST || !(l.intensity > 20) || l.userData.bare) continue;
      const p = l.position, d = Math.hypot(p.x - camera.position.x, p.y - camera.position.y, p.z - camera.position.z);
      const size = Math.min(150, 1.9 * Math.pow(l.intensity, 0.42)) * (0.8 + 0.2 * this.air);
      if (d > 9000) continue;
      // Not a wall of light when the eye is next to it.
      const k = 0.26 * this.air * Math.min(1, l.intensity / 1500) * Math.min(1, d / (size * 1.6));
      if (k < 0.004) continue;
      this.at.setXYZW(n, p.x, p.y, p.z, size);
      this.tint.setXYZ(n, l.color.r * k, l.color.g * k, l.color.b * k);
      n++;
    }
    this.geo.instanceCount = n;
    this.mesh.visible = n > 0;
    if (n) { this.at.needsUpdate = true; this.tint.needsUpdate = true; }
  }

  dispose() {
    this.mesh.removeFromParent();
    this.geo.dispose();
    this.mat.dispose();
  }
}

// Explosions: the flash, the fireball, the shockwave off the ground, the smoke
// that follows it up, and the debris thrown out.
//
// Everything is pooled. A raid drops bombs for as long as the title screen is
// up, so allocating a fireball per bomb would leave a few thousand dead meshes
// behind by the time anyone pressed a button. A blast claims the oldest free
// slot instead, and a slot is nothing but a handful of uniforms.

import * as THREE from '../../../vendor/three.module.js';
import { SMOKE_SUN } from './smokelight.js';
import { NOISE } from './fire.js';
import { SmokeTrails } from './trails.js';

// Value noise in three dimensions. A fireball has to be sampled on the ball it
// is, not on the disc it is drawn as: sampling in polar coordinates makes the
// lobes run out along the radius and turns the whole thing into a catherine
// wheel, which is exactly what it looks like.
const NOISE3 = /* glsl */`
float h31(vec3 p) {
  p = fract(p * vec3(0.1031, 0.1030, 0.0973));
  p += dot(p, p.yxz + 33.33);
  return fract((p.x + p.y) * p.z);
}
float vnoise3(vec3 p) {
  vec3 i = floor(p), f = fract(p);
  vec3 u = f * f * (3.0 - 2.0 * f);
  float a = mix(h31(i + vec3(0,0,0)), h31(i + vec3(1,0,0)), u.x);
  float b = mix(h31(i + vec3(0,1,0)), h31(i + vec3(1,1,0)), u.x);
  float c = mix(h31(i + vec3(0,0,1)), h31(i + vec3(1,0,1)), u.x);
  float d = mix(h31(i + vec3(0,1,1)), h31(i + vec3(1,1,1)), u.x);
  return mix(mix(a, b, u.y), mix(c, d, u.y), u.z);
}
float fbm3d(vec3 p) {
  float v = 0.0, a = 0.5;
  for (int i = 0; i < 4; i++) { v += a * vnoise3(p); p = p * 2.07 + 19.3; a *= 0.5; }
  return v;
}
// Two octaves, for the domain warp and the soot veins. Eight lookups a sample
// is expensive enough that the places which only need a shape, not a texture,
// are worth paying less for.
float fbm3dLow(vec3 p) {
  float v = 0.5 * vnoise3(p);
  return v + 0.25 * vnoise3(p * 2.07 + 19.3);
}
`;

// The fireball proper: a ball of burning gas that swells fast, slows, cools
// from white through yellow to a deep red, and is eaten from the outside in by
// the soot it is making.
//
// It is drawn as a sphere seen face on — the depth is reconstructed across the
// quad, the noise is sampled on the direction that gives, and the whole field
// is advected outward as the ball grows. That is what makes the surface roll
// the way burning gas does instead of sliding about like a texture.
const FIREBALL_FRAG = /* glsl */`
uniform float uAge;       // seconds since the detonation
uniform float uKeep;      // how much of her is left to draw: 1 until she is let go
uniform float uTau;       // how long this size of ball burns, in seconds
uniform float uSeed;
uniform float uPower;     // 0 for a drum going up, 1 for a magazine
uniform float uLife;      // grim: 0 a fuel fire, 1 a shell bursting in steel (see blast)
uniform vec3 uLit;        // the fire underneath, which lights the cloud's belly
uniform vec3 uFogColor;
varying vec2 vUv;
varying float vFog;
${NOISE3}

vec3 ramp(float t) {
  vec3 c = mix(vec3(0.10, 0.006, 0.001), vec3(0.86, 0.14, 0.010), smoothstep(0.00, 0.26, t));
  c = mix(c, vec3(1.00, 0.40, 0.040), smoothstep(0.24, 0.52, t));
  c = mix(c, vec3(1.00, 0.72, 0.180), smoothstep(0.50, 0.76, t));
  c = mix(c, vec3(1.00, 0.93, 0.640), smoothstep(0.76, 0.93, t));
  c = mix(c, vec3(1.00, 1.00, 0.97), smoothstep(0.93, 1.00, t));
  return c;
}

void main() {
  vec2 p = (vUv - 0.5) * 2.0;
  if (length(p) > 1.0) discard;

  // Life in the ball's own time. Everything below is in these units, so a
  // burning drum and a magazine go through the same stages at the speeds their
  // sizes actually give them, instead of both being stretched to fit whatever
  // duration the caller asked for.
  float e = uAge / uTau;

  // How big she is has already been settled: the card is grown on the CPU to
  // whatever radius she has reached, so the ball sits at a fixed fraction of
  // it and the shader is left to do shape, colour and dying.
  const float R = 0.62;

  // She does not stay a ball. The buoyant gas pulls up out of the middle, so
  // she is drawn in below and rolls over on top as she climbs.
  float roll = 1.0 - exp(-e * 1.3);
  float grim = clamp(uLife, 0.0, 1.0);
  vec2 pn = p / R;
  pn.y = (pn.y - 0.15 * roll) / (1.0 + 0.24 * roll);
  pn.x *= 1.0 + 0.12 * roll;

  float rn = length(pn);
  if (rn > 1.8) discard;
  // On the sphere inside the limb, and carried straight on outward past it,
  // so the heads standing proud of her change as they go out. Clamped to the
  // limb instead, every point along a radius sampled the same noise, and the
  // edge came out as a ring of spikes.
  // The depth is eased off at the limb: a true sphere's goes vertical
  // there, and the noise sampled on it creases into a thin ring round her.
  vec3 dir = vec3(pn.x, pn.y, sqrt(max(0.0, 1.0 - rn * rn) + 0.06) - 0.245);

  // The field she is boiling through. It is dragged outward as she swells and
  // lifted as she climbs, so a lump keeps its identity while it moves. It goes
  // on turning over long after the fire in her is out: that slow boil is the
  // whole difference between smoke and a grey balloon.
  vec3 q = dir * (2.55 / (1.0 + 0.55 * roll)) + vec3(uSeed * 53.0, -e * 0.85, uSeed * 17.0);
  // Domain warp: without it the heads are round and evenly spaced, which is
  // the one thing a real fireball never is.
  vec3 w = vec3(fbm3dLow(q * 0.85 + 4.2), fbm3dLow(q * 0.85 + 21.7),
                fbm3dLow(q * 0.85 + 60.4)) - 0.375;
  float n = fbm3d(q * 1.20 + w * 1.5);
  float fine = fbm3dLow(q * 3.60 + 7.7) * 1.34;

  // Cauliflower: the heads stand proud of the mean radius, so the silhouette
  // is lumpy and the lumps belong to the surface rather than to the outline.
  // The noise is stretched about its mean first — fbm sits in a narrow band
  // round a half, and used raw it makes a ball with a dimpled skin.
  float N = clamp((n - 0.46) * 3.1, -1.0, 1.0);
  float F = clamp((fine - 0.48) * 2.6, -1.0, 1.0);
  // ...and the lumps grow as she loses her skin: a burning ball is held
  // roughly round by the pressure in it, and a cooling one is not held at all.
  // Grim: a burst in a ship, as the newsreels have it -- a dull flash that is
  // a ragged black cloud almost before it is fire at all.
  float ragged = mix(smoothstep(0.25, 1.70, e), smoothstep(0.02, 0.55, e), grim);
  // Outward only, from a solid core: a head that sinks below the mean is no
  // longer a dent in her outline but a hole through the middle of her, and a
  // ball of holes reads as lace with the sky showing through.
  float lump = 0.90 + (0.30 + 0.28 * ragged) * (1.0 + 0.3 * grim) * clamp(N + 0.35, 0.0, 0.8)
             + (0.05 + 0.08 * ragged) * (1.0 + 0.8 * grim) * F;

  // The limb. While she is burning she has a skin and a hard edge; once the
  // fire is out of her there is nothing holding her together, and the edge
  // opens into rags. Drawing a cooled fireball with the edge it had when it
  // was hot is what makes it read as a dark dome parked over the town.
  // Never less than a band: with a hard threshold the lumps come out as a ring
  // of triangular teeth round the edge, which reads as a cartoon sun.
  float soft = mix(0.14, 0.36, ragged);
  float a = 1.0 - smoothstep(lump * (1.0 - soft * 0.6), lump * (1.0 + soft * 0.25), rn);
  // ...and the noise is allowed to bite into her, harder the older she is, so
  // she comes apart into separate heads rather than thinning uniformly.
  // Only at the rim, though: bitten through the middle she reads as a lace
  // ball with the sky showing through, and a cloud of soot is never that.
  float rim = smoothstep(0.80, 1.05, rn / lump);
  a *= mix(1.0, smoothstep(0.10, 0.70, fine * 0.66 + n * 0.34), ragged * (0.25 + 0.85 * rim));
  if (a < 0.004) discard;

  // How much gas the eye is looking through: most at the middle of the disc,
  // none at the limb. This is what gives it volume.
  // Measured against her own lumpy outline, not the unit circle, or the
  // shading draws that circle across her.
  float rl = min(rn / lump, 1.0);
  float thick = sqrt(max(0.0, 1.0 - rl * rl)) * a;

  // Soot: made in the flame, rolled out to the surface, and thickening as she
  // cools. The veins of it across the face are most of what separates a
  // fireball from a glowing balloon.
  // Broad, not spotted: veins at a finer scale than the heads come out as a
  // leopard's coat over the ball, which no fireball has ever worn.
  float vein = smoothstep(0.30, 0.92, fbm3dLow(q * 1.15 + w * 0.9 + 3.1) * 1.34);
  // Gas this hot cools in a moment; what is left burns on much longer, dirty
  // and red. Holding the white too long is what makes a blast read as a lamp.
  float cool = mix(smoothstep(0.14, 1.45, e), smoothstep(0.0, 0.3, e), grim);

  // Kept off the top of the ramp on purpose. A fireball is white only in the
  // few places where the gas is thickest and youngest; run the whole face up
  // to white and it stops being a fireball and becomes a light bulb.
  float heat = (0.98 - cool * 1.06) * (0.20 + 0.90 * thick)
             + 0.34 * N - vein * (0.26 + cool * 0.74) * 0.80;
  // A magazine keeps a white heart long after the skin has gone dirty.
  heat = max(heat, uPower * (1.0 - smoothstep(0.0, 0.75, e))
                   * (1.0 - smoothstep(0.0, 0.42, rn)));
  heat = clamp(heat * (1.0 - 0.3 * grim), 0.0, 1.0);

  float soot = clamp(mix(smoothstep(0.16, 1.05, e), smoothstep(0.02, 0.38, e), grim)
                     * mix(0.70 + 0.45 * vein, 0.95 + 0.1 * vein, grim) * (1.0 - thick * 0.25 * (1.0 - grim)), 0.0, 1.0);
  // Soot is not one colour: thick it is near black, thin it is a dirty
  // brown-grey with the daylight in it.
  vec3 sootCol = mix(vec3(0.075, 0.068, 0.062), vec3(0.25, 0.23, 0.215), smoothstep(0.2, 0.9, n) * (1.0 - thick * 0.6));
  // Grim soot has no warmth in it: cordite and burning paint, black to a cold
  // ash grey.
  sootCol = mix(sootCol, mix(vec3(0.045, 0.045, 0.047), vec3(0.20, 0.20, 0.205), smoothstep(0.25, 0.9, n) * (1.0 - thick * 0.7)), grim);
  vec3 col = mix(ramp(heat), sootCol, soot);
  // The underside of the cloud stands over a burning port and is lit by it, and
  // there is fire inside it for a long while yet, showing in the gaps between
  // the heads. Soot that takes no light off what it is sitting above and none
  // off what it is made of is a hole in the picture, not smoke.
  col = mix(col, uLit, soot * (1.0 - smoothstep(-0.55, 0.95, pn.y)) * 0.45
                      * (1.0 - smoothstep(1.0, 2.6, e)) * (1.0 - 0.85 * grim));
  col += uLit * (1.0 - vein) * (1.0 - smoothstep(0.3, 1.4, e)) * 0.28 * (1.0 - grim);
  // Fire still breaking out through the soot: the lobes that stand proudest
  // are the ones still burning, and they show orange against the black long
  // after the face of her has gone dark.
  // Only the biggest heads, and only for a moment: speckled with fire all
  // over the soot reads as embers on a cartoon bomb.
  float burst = smoothstep(0.60, 1.0, N) * smoothstep(0.15, 0.5, e) * (1.0 - smoothstep(0.7, 1.7, e));
  col = mix(col, ramp(0.50 + 0.18 * F), burst * 0.6 * (1.0 - grim));
  // Lit on the top by the sky and dark underneath, so the soot has a shape.
  col *= 0.86 + 0.28 * smoothstep(-0.6, 0.8, pn.y) * soot;
  // And what fire there is, dull: the orange of film, not of a poster.
  col = mix(col, vec3(dot(col, vec3(0.299, 0.587, 0.114))) * vec3(1.06, 0.98, 0.9), 0.35 * grim);

  // And she goes. Not quickly: what is left when the fire is out is soot, and
  // soot is opaque — it stands over the town as a black cloud, boiling and
  // climbing, and only thins out when it has spread far enough to stop being
  // in the way. This is the part that takes ten seconds, and cutting it short
  // is what makes a blast read as a puff rather than as something that
  // happened.
  float thin = 1.0 - 0.12 * smoothstep(0.5, 3.2, e);
  float gone = 1.0 - smoothstep(3.0, 6.4, e);

  // Hazed with range like everything else, but not all the way: the air here
  // is cool and the soot is warm, and taken to the full the two average out to
  // a green nobody has ever seen over a burning town.
  col = mix(col, uFogColor, vFog * 0.62);
  // Let go not by thinning evenly -- a ball going uniformly transparent is a
  // ghost of itself, with every head's outline showing through the others --
  // but by tearing: the thin places go first and the knots last, so she
  // comes apart into rags of soot.
  float tear = smoothstep(1.0 - uKeep - 0.05, 1.0 - uKeep + 0.30, n * 0.6 + fine * 0.25 + thick * 0.35);
  gl_FragColor = vec4(col, clamp(a * thin * gone * tear * min(1.0, uKeep * 1.6), 0.0, 1.0));
}
`;

// The glare round the fireball. The ball itself is drawn solid so its soot can
// actually darken what is behind it; this is the light it throws, laid over
// the top, which is what a bright thing does to a camera and to an eye.
const GLARE_FRAG = /* glsl */`
uniform float uAge;      // seconds since the blast, not a fraction of its life
uniform float uPower;
varying vec2 vUv;
varying float vFog;

void main() {
  float r = length(vUv - 0.5) * 2.0;
  float grow = 1.0 - exp(-uAge * 5.0);
  float R = mix(0.18, 1.0, grow);
  float k = r / R;
  // Bright core, soft skirt, and gone inside a second — the light off a blast
  // is over long before the smoke is.
  float a = (exp(-k * k * 2.6) * 0.80 + exp(-k * 2.1) * 0.26)
          * (1.0 - smoothstep(0.05, 0.75, uAge));
  // Out well inside the card. The skirt is exponential and has a long tail; a
  // tail that is still above zero where the quad stops does not draw a halo,
  // it draws the quad -- a pale rectangle laid over the water, with corners.
  a *= 1.0 - smoothstep(0.40, 0.92, r);
  a *= (0.45 + 0.75 * uPower) * (1.0 - vFog);
  if (a < 0.006) discard;
  gl_FragColor = vec4(mix(vec3(1.0, 0.44, 0.12), vec3(1.0, 0.88, 0.62), a), a * 0.85);
}
`;

// The column that stands after it: dirty, lit from beneath while the fire is
// still in it, spreading as it climbs.
const PLUME_FRAG = /* glsl */`
${SMOKE_SUN}
uniform float uLife;
uniform float uSeed;
uniform float uPower;
uniform vec3 uLit;
uniform vec3 uFogColor;
varying vec2 vUv;
varying float vFog;
${NOISE}

void main() {
  vec2 uv = vUv;
  // The column widens as it climbs and goes on widening as it ages -- but it
  // is capped well inside its own card. Uncapped it reached the sides, and a
  // sheet that is still solid where the quad stops draws a grey rectangle
  // across the sky with two straight edges down it.
  float spread = min(0.14 + uv.y * (0.34 + uLife * 0.34), 0.42);
  // A big enough blast rolls its head over into a cap, with the stem drawn in
  // under it: the column is not a cone all the way up.
  float head = smoothstep(0.45, 0.95, uv.y) * (1.0 - smoothstep(0.95, 1.0, uv.y));
  spread *= mix(1.0, 1.0 - 0.30 * smoothstep(0.15, 0.55, uv.y) + 0.75 * head, uPower);
  // Sampled at the same scale both ways, so the column boils in rounded
  // heads rather than hanging in curtains -- stretching the noise across the
  // column is what drew it as streaks.
  vec2 p = vec2((uv.x - 0.5) * 3.2, uv.y * 3.2 - uLife * 1.3 + uSeed * 11.0);
  vec2 warp = vec2(fbm3(p * 0.9), fbm3(p * 0.9 + 3.3));
  float n = fbm(p * 1.4 + warp * 1.2);
  float fineN = fbm3(p * 4.1 + warp * 2.0);

  // And its sides are the heads too, not a ruled line.
  float side = abs(uv.x - 0.5) / spread + (n - 0.5) * 0.55 + (fineN - 0.5) * 0.18;
  float across = 1.0 - smoothstep(0.35, 0.95, side);
  // The head of the column climbs as the blast ages; below it the stem thins.
  float rise = smoothstep(0.0, 0.16, uv.y) * (1.0 - smoothstep(uLife * 1.15, uLife * 1.15 + 0.35, uv.y));
  float d = across * rise * smoothstep(0.16, 0.58, n * 0.8 + fineN * 0.2);
  // Out before the border, on every side, whatever the spread has done.
  d *= smoothstep(0.0, 0.05, uv.x) * smoothstep(1.0, 0.95, uv.x)
     * (1.0 - smoothstep(0.92, 1.0, uv.y));

  // She stands long after the fire in her has gone out -- the column is what is
  // left of a blast, and cutting it short is what makes one read as a puff.
  float fade = smoothstep(0.03, 0.14, uLife) * (1.0 - smoothstep(0.55, 1.0, uLife));
  d = clamp(d * fade * 1.15, 0.0, 1.0);
  if (d < 0.004) discard;

  vec3 col = mix(vec3(0.060, 0.052, 0.046), vec3(0.175, 0.155, 0.140), n);
  // The heads catch the sky on their tops; the folds between them do not.
  col *= 0.80 + 0.45 * smoothstep(0.35, 0.75, fineN);
#ifdef ULTRA
  {
    vec2 so = sunOnCard() * 0.35;
    float nS = fbm(p * 1.4 + so * 1.4 + warp * 1.2);
    vec2 pc = vec2(clamp((uv.x - 0.5) / max(spread, 0.08), -1.0, 1.0), (uv.y - 0.5) * 0.6);
    col *= smokeShade(pc, d, n, nS);
  }
#endif
  col = mix(col, uLit, pow(1.0 - uv.y, 2.6) * (1.0 - smoothstep(0.0, 0.55, uLife)) * 0.85);
  col = mix(col, uFogColor, vFog);
  gl_FragColor = vec4(col, d);
}
`;

// The flash. For the first tenth of a second a detonation is not a fireball at
// all — it is a light too bright to have an edge, and everything round it is
// washed out. Without it a big blast reads as an orange balloon inflating.
const FLASH_FRAG = /* glsl */`
uniform float uAge;      // seconds
varying vec2 vUv;
varying float vFog;

void main() {
  float r = length(vUv - 0.5) * 2.0;
  // Up in a couple of frames, gone in a tenth of a second. In seconds, so a
  // long-burning blast does not hold its flash for half of it.
  float t = smoothstep(0.0, 0.015, uAge) * (1.0 - smoothstep(0.03, 0.15, uAge));
  float a = exp(-r * r * 5.0) * t * (1.0 - vFog);
  if (a < 0.003) discard;
  gl_FragColor = vec4(mix(vec3(1.0, 0.72, 0.34), vec3(1.0, 0.99, 0.95), a), a);
}
`;

// The ring of dust and spray driven out along the ground.
const RING_FRAG = /* glsl */`
uniform float uLife;
varying vec2 vUv;

void main() {
  float r = length(vUv - 0.5) * 2.0;
  float front = pow(uLife, 0.5);
  // A thin shell that thickens and softens as it runs out of energy.
  float w = 0.06 + uLife * 0.22;
  float d = 1.0 - smoothstep(0.0, w, abs(r - front));
  d *= 1.0 - smoothstep(0.52, 0.92, r);
  // Soft on both edges and thin: a shockwave picks dust up off the ground, it
  // does not lay a plate down on it.
  float fade = (1.0 - smoothstep(0.20, 0.85, uLife)) * smoothstep(0.0, 0.05, uLife);
  d *= fade;
  if (d < 0.004) discard;
  gl_FragColor = vec4(vec3(0.60, 0.54, 0.46), d * 0.11);
}
`;

// Every blast's cards of one kind, drawn in one go.
//
// A slot used to be nine meshes of its own -- the ball, five heads, the glare,
// the flash, the column -- and the shockwave on the ground, each a draw call
// with its own handful of uniforms; forty slots in a battle, and a fleet action
// with magazines going up kept most of them busy at once. Now each kind of card
// is one instanced draw for every blast in the sky, and what were uniforms are
// carried on each instance: the same numbers, read by the same shaders.
//
// The order they are laid down in is the order the renderer used to sort the
// meshes into: kind by kind (the column, the ring, the balls, the glare, the
// flash -- their render orders), and within a kind the furthest first.

// What each card carries for itself, and where in the two vectors it is.
const PER_CARD = { uSize: 'iA.x', uRise: 'iA.y', uAge: 'iA.z', uKeep: 'iA.w',
  uTau: 'iB.x', uSeed: 'iB.y', uPower: 'iB.z', uLife: 'iB.w' };
const CARD_VARY = ['uAge', 'uKeep', 'uTau', 'uSeed', 'uPower', 'uLife'];

const CARD_VERT = /* glsl */`
attribute vec3 iPos;
attribute vec4 iA;
attribute vec4 iB;
uniform float uFogDensity;
varying vec2 vUv;
varying float vFog;
${CARD_VARY.map((n) => `varying float v_${n};`).join('\n')}

void main() {
  vUv = uv;
  ${CARD_VARY.map((n) => `v_${n} = ${PER_CARD[n]};`).join('\n  ')}
  vec4 centre = viewMatrix * vec4(iPos + vec3(0.0, iA.y, 0.0), 1.0);
  // Brought forward toward the eye by half its own size. A blast goes off on
  // or in a ship, and a flat card standing in her is cut through by her side
  // and her deck: the ball and the flash came out with a ruled edge down them
  // wherever her plating crossed them.
  float cd = length(centre.xyz);
  centre.xyz *= max(0.05, (cd - min(iA.x * 0.35, cd * 0.5)) / max(cd, 1e-3));
  centre.xy += position.xy * iA.x;
  // Drawn through the same haze as everything else at that range, or a blast
  // two kilometres off is the only sharp thing in the frame.
  float fd = uFogDensity * length(centre.xyz);
  vFog = 1.0 - exp(-fd * fd);
  gl_Position = projectionMatrix * centre;
}
`;

// The shockwave's card lies on the ground, at its own size, rather than
// facing the eye.
const RING_VERT = /* glsl */`
attribute vec3 iPos;
attribute vec4 iA;
attribute vec4 iB;
varying vec2 vUv;
${CARD_VARY.map((n) => `varying float v_${n};`).join('\n')}
void main() {
  vUv = uv;
  ${CARD_VARY.map((n) => `v_${n} = ${PER_CARD[n]};`).join('\n  ')}
  gl_Position = projectionMatrix * viewMatrix * vec4(iPos + position * iA.x, 1.0);
}
`;

/** A fragment shader as it was, with its per-card uniforms read off the card instead. */
function perCard(frag) {
  let out = frag;
  for (const n of CARD_VARY) {
    out = out.replace(new RegExp(`uniform float ${n};[^\\n]*`), `varying float v_${n};\n#define ${n} v_${n}`);
  }
  return out;
}

/**
 * A stand-in for one card of one slot: what the slot's own code sets on it --
 * whether it shows, where, how big, and its uniforms -- and nothing else. The
 * layer it belongs to draws every one that is showing.
 */
function card(layer, names) {
  const uniforms = {};
  for (const n of names) uniforms[n] = { value: n === 'uLife' ? 2 : n === 'uAge' ? 99 : n === 'uKeep' || n === 'uTau' || n === 'uSize' ? 1 : 0 };
  const c = { visible: false, position: new THREE.Vector3(), scale: new THREE.Vector3(1, 1, 1),
    material: { uniforms }, seq: layer.cards.length };
  layer.cards.push(c);
  return c;
}

/** One kind of card, every blast's, in one instanced draw. */
class CardLayer {
  constructor(scene, { geo, vert, frag, uniforms, blending, order, max, ground = false }) {
    this.max = max;
    this.ground = ground;
    this.cards = [];
    const g = new THREE.InstancedBufferGeometry();
    g.index = geo.index;
    g.setAttribute('position', geo.attributes.position);
    g.setAttribute('uv', geo.attributes.uv);
    this.iPos = new THREE.InstancedBufferAttribute(new Float32Array(max * 3), 3);
    this.iA = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4);
    this.iB = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4);
    for (const a of [this.iPos, this.iA, this.iB]) { a.setUsage(THREE.DynamicDrawUsage); }
    g.setAttribute('iPos', this.iPos);
    g.setAttribute('iA', this.iA);
    g.setAttribute('iB', this.iB);
    g.instanceCount = 0;
    g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1);
    this.geo = g;
    this.mat = new THREE.ShaderMaterial({
      vertexShader: vert, fragmentShader: perCard(frag), uniforms,
      transparent: true, depthWrite: false, blending, side: THREE.DoubleSide,
    });
    this.mesh = new THREE.Mesh(g, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.matrixAutoUpdate = false;
    this.mesh.renderOrder = order;
    this.mesh.visible = false;
    scene.add(this.mesh);
    this.live = [];
  }

  /** Every card that is showing, into the buffers, furthest from the eye first. */
  write(camera) {
    const live = this.live;
    live.length = 0;
    for (const c of this.cards) if (c.visible) live.push(c);
    const n = Math.min(live.length, this.max);
    if (camera && n > 1) {
      // Along the line of sight, which is what the renderer sorted the
      // meshes by: the depth of each card's own centre.
      const e = camera.matrixWorldInverse.elements;
      for (const c of live) {
        const p = c.position;
        c.depth = e[2] * p.x + e[6] * p.y + e[10] * p.z + e[14];
      }
      // Most negative is furthest; ties as they were made.
      live.sort((a, b) => (a.depth - b.depth) || (a.seq - b.seq));
    }
    const P = this.iPos.array, A = this.iA.array, B = this.iB.array;
    let cx = 0, cy = 0, cz = 0;
    for (let i = 0; i < n; i++) {
      const c = live[i];
      const u = c.material.uniforms;
      P[i * 3] = c.position.x; P[i * 3 + 1] = c.position.y; P[i * 3 + 2] = c.position.z;
      A[i * 4] = this.ground ? c.scale.x : (u.uSize ? u.uSize.value : 1);
      A[i * 4 + 1] = u.uRise ? u.uRise.value : 0;
      A[i * 4 + 2] = u.uAge ? u.uAge.value : 0;
      A[i * 4 + 3] = u.uKeep ? u.uKeep.value : 1;
      B[i * 4] = u.uTau ? u.uTau.value : 1;
      B[i * 4 + 1] = u.uSeed ? u.uSeed.value : 0;
      B[i * 4 + 2] = u.uPower ? u.uPower.value : 0;
      B[i * 4 + 3] = u.uLife ? u.uLife.value : 0;
      cx += c.position.x; cy += c.position.y; cz += c.position.z;
    }
    this.geo.instanceCount = n;
    this.mesh.visible = n > 0;
    if (n) {
      this.geo.boundingSphere.center.set(cx / n, cy / n, cz / n);
      for (const a of [this.iPos, this.iA, this.iB]) {
        a.clearUpdateRanges();
        a.addUpdateRange(0, n * a.itemSize);
        a.needsUpdate = true;
      }
    }
  }
}

// Debris: everything thrown out by every blast at once, in one buffer. Each
// point carries where it started, how fast, and when — the arc is worked out in
// the vertex stage so the CPU never touches a particle.
const DEBRIS_VERT = /* glsl */`
uniform float uTime;
uniform float uPix;    // pixels per metre at one metre: viewportH / 2 tan(fov/2)
attribute vec3 vel;
attribute vec2 born;   // x = time of the blast, y = how long this piece lasts
attribute float psize; // how big the piece is, in metres
varying float vAge;
varying float vSpin;
varying float vSeed;
varying float vRot;

void main() {
  float age = (uTime - born.x) / born.y;
  vSeed = fract(psize * 73.31 + born.y * 11.7);
  vAge = age;
  if (age < 0.0 || age > 1.0) {
    gl_Position = vec4(2.0, 2.0, 2.0, 1.0);   // off-screen: cheaper than a draw
    gl_PointSize = 0.0;
    return;
  }
  float t = age * born.y;
  // A piece of plating tumbles as it goes, so it shows the light and loses it
  // again several times on the way down. That flicker is most of what says a
  // spark is a fragment of something rather than a dot.
  vSpin = 0.55 + 0.45 * sin(t * (7.0 + fract(psize * 91.7) * 22.0) + psize * 611.0);
  vRot = vSeed * 6.2832 + t * (vSeed - 0.5) * 9.0;
  vec3 pos = position + vel * t + vec3(0.0, -0.5 * 42.0 * t * t, 0.0);
  vec4 mv = modelViewMatrix * vec4(pos, 1.0);
  gl_Position = projectionMatrix * mv;
  // Sized off the projection, so a burning frame off a battleship two thousand
  // metres away is still a chunk of ship and not a one-pixel spark.
  // A fragment two thousand metres off is a fraction of a pixel across, and at
  // night what carries that far is not the piece but the fact that it is
  // burning. Floored, so the glow is drawn at a size an eye could see.
  gl_PointSize = max(1.4, psize * uPix / max(1.0, -mv.z)) * (1.0 - age * 0.35);
}
`;

const DEBRIS_FRAG = /* glsl */`
varying float vAge;
varying float vSpin;
varying float vSeed;
varying float vRot;
float hs(float x) { return fract(sin(x * 127.1 + vSeed * 311.7) * 43758.5453); }
void main() {
  // A torn scrap, turning: an irregular outline worked out from the angle
  // round its middle, longer one way than the other, so no two pieces are
  // the same disc.
  vec2 d = gl_PointCoord - 0.5;
  float c = cos(vRot), s = sin(vRot);
  d = mat2(c, -s, s, c) * d;
  d.x *= 0.55 + 0.5 * vSeed;
  float ang = atan(d.y, d.x) / 6.2832 * 6.0 + 6.0;
  float k = floor(ang), f = fract(ang);
  float lim = 0.16 + 0.30 * mix(hs(mod(k, 6.0)), hs(mod(k + 1.0, 6.0)), f);
  float r = length(d);
  if (r > lim) discard;
  // Struck metal and burning fragments: bright as they leave, dull as they fall.
  vec3 col = mix(vec3(1.0, 0.82, 0.42), vec3(0.42, 0.10, 0.03), pow(vAge, 0.7));
  float core = 1.0 - smoothstep(lim * 0.35, lim, r);
  gl_FragColor = vec4(col, core * (1.0 - smoothstep(0.55, 1.0, vAge)) * vSpin * 1.25);
}
`;

const QUAD = new THREE.PlaneGeometry(1, 1, 1, 1);
// A raid drops for as long as the screen is up, and every stick throws a
// couple of hundred pieces that are still in the air seconds later. Too small
// a ring and each blast wipes out the fragments of the one before it, so the
// bits vanish in mid-flight.
const DEBRIS_MAX = 3000;
// How far every blast is gone over to soot: 0 a fuel fire, 1 soot from the
// first frame. Enough fire in the head to be seen burning for a moment.
const BLAST_GRIM = 0.4;
// Extra heads round the fireball. See makeSlot.
const LOBES = 5;

/** One pool of blasts, from a stick of bombs down to a burning drum going up. */
export class ExplosionSystem {
  constructor(scene, { slots = 16, lights = true } = {}) {
    this.scene = scene;
    // A light a slot is right for a title screen and wrong for a battle,
    // where every light in the scene is paid for on every surface whether it
    // is lit or not -- and switching them on and off recompiles them all.
    this.lights = lights;
    // (x, y, z, scale): the cold wreckage and smoke a blast leaves, handed in
    // by whoever owns the effects (see blast).
    this.remains = null;
    this.time = 0;
    this.fogColor = scene.fog ? scene.fog.color.clone() : new THREE.Color(0, 0, 0);
    this.fogDensity = scene.fog ? (scene.fog.density || 0) : 0;
    this.slots = [];

    // The cards, a layer for each kind, with room for every slot's.
    const fogU = () => ({ uFogColor: { value: this.fogColor }, uFogDensity: { value: this.fogDensity } });
    const ringGeo = new THREE.PlaneGeometry(1, 1, 1, 1);
    ringGeo.rotateX(-Math.PI / 2);
    this.layers = {
      plume: new CardLayer(scene, { geo: QUAD, vert: CARD_VERT, frag: PLUME_FRAG, blending: THREE.NormalBlending,
        order: 9, max: slots, uniforms: { ...fogU(), uLit: { value: new THREE.Color(0.7, 0.28, 0.07) } } }),
      ring: new CardLayer(scene, { geo: ringGeo, vert: RING_VERT, frag: RING_FRAG, blending: THREE.NormalBlending,
        order: 10, max: slots, uniforms: {}, ground: true }),
      ball: new CardLayer(scene, { geo: QUAD, vert: CARD_VERT, frag: FIREBALL_FRAG, blending: THREE.NormalBlending,
        order: 11, max: slots * (1 + LOBES), uniforms: { ...fogU(), uLit: { value: new THREE.Color(0.42, 0.16, 0.05) } } }),
      glare: new CardLayer(scene, { geo: QUAD, vert: CARD_VERT, frag: GLARE_FRAG, blending: THREE.AdditiveBlending,
        order: 12, max: slots, uniforms: { ...fogU() } }),
      flash: new CardLayer(scene, { geo: QUAD, vert: CARD_VERT, frag: FLASH_FRAG, blending: THREE.AdditiveBlending,
        order: 13, max: slots, uniforms: { ...fogU() } }),
    };

    for (let i = 0; i < slots; i++) this.slots.push(this.makeSlot());

    // Debris for every blast, in one draw.
    const pos = new Float32Array(DEBRIS_MAX * 3);
    const vel = new Float32Array(DEBRIS_MAX * 3);
    const born = new Float32Array(DEBRIS_MAX * 2).fill(-1e9);
    const psize = new Float32Array(DEBRIS_MAX).fill(1);
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('vel', new THREE.BufferAttribute(vel, 3));
    geo.setAttribute('born', new THREE.BufferAttribute(born, 2));
    geo.setAttribute('psize', new THREE.BufferAttribute(psize, 1));
    this.debrisMat = new THREE.ShaderMaterial({
      vertexShader: DEBRIS_VERT,
      fragmentShader: DEBRIS_FRAG,
      uniforms: { uTime: { value: 0 }, uPix: { value: 900 } },
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
    });
    this.debris = new THREE.Points(geo, this.debrisMat);
    this.debris.frustumCulled = false;
    this.debris.renderOrder = 12;
    scene.add(this.debris);
    this.debrisNext = 0;
    // The smoke and fire the bigger pieces drag behind them. See trails.js.
    this.trails = new SmokeTrails(scene, 24000);
  }

  makeSlot() {
    const L = this.layers;
    const all = ['uLife', 'uAge', 'uTau', 'uSeed', 'uPower', 'uSize', 'uRise', 'uKeep'];
    const ball = card(L.ball, all);
    const glare = card(L.glare, all);
    const flash = card(L.flash, all);
    // Heads of her own, boiling out of her sides and top. One ball, however
    // lumpy, is still one ball -- an egg from far enough off. A real blast is
    // a cluster of them, each burning and cooling on its own, and it is the
    // cluster that gives the cauliflower outline.
    const lobes = [];
    for (let k = 0; k < LOBES; k++) lobes.push(card(L.ball, all));
    const plume = card(L.plume, all);
    // The shockwave lies on the ground rather than facing the camera.
    const ring = card(L.ring, ['uLife']);

    // Stood in for by a plain object where there are to be no lights, so
    // nothing below has to ask.
    const light = this.lights ? new THREE.PointLight(0xffb060, 0, 1200, 1.4)
      : { visible: false, intensity: 0, distance: 0, position: new THREE.Vector3() };
    light.visible = false;
    if (this.lights) this.scene.add(light);

    return {
      ball, lobes, lobeAt: lobes.map(() => ({ x: 0, y: 0, z: 0, k: 1, lag: 0 })),
      glare, flash, plume, ring, light,
      age: 1e9, total: 1, tau: 1, size: 1, lightPeak: 0, done: true,
    };
  }

  /**
   * Set one off.
   * @param size   radius of the fireball in metres — 12 for a burning drum,
   *               70 for a stick of bombs in a warehouse.
   * @param debris how many fragments to throw out; 0 for a small one.
   */
  blast(x, y, z, {
    size = 40, duration = 2.2, debris = 40, light = true, plume = true, power = 0, ring = true,
    linger = 3.4, grim = 1,
  } = {}) {
    // Every blast is drawn the one way: a hard flash, a ragged head of real
    // fire that goes over to black and grey soot as it climbs, dark wreckage
    // flung up out of it and a column of smoke leaning off downwind. No fiery
    // column and no light thrown about. It used to be soot from the first
    // frame (grim held at 1), and against a grey sea and sky that was no
    // explosion at all: a few black specks and nothing else. `grim` is held
    // down to BLAST_GRIM, so callers written for either look need no change.
    grim = Math.min(Math.max(grim, 0), BLAST_GRIM);
    light = false;
    plume = false;
    // What it throws is the effects' cold wreckage and smoke (see
    // Effects.burstRemains), sized off the blast, in place of the glowing
    // fragments and burning trails this used to scatter.
    const remains = debris > 0 && this.remains
      ? Math.min(4, Math.max(0.4, (size - 4) / 5.5)) : 0;
    debris = 0;
    // A free slot if there is one, and the one furthest through its life if
    // there is not: cutting a young fireball off in the middle to start another
    // is the one thing that reads as a glitch rather than as a blast.
    let s = null;
    for (const c of this.slots) if (c.done) { s = c; break; }
    if (!s) {
      s = this.slots[0];
      for (const c of this.slots) if (c.age / c.total > s.age / s.total) s = c;
    }

    s.age = 0;
    s.done = false;
    // `duration` is how long the fire in her lasts. What is left of her -- the
    // cloud, boiling and climbing and thinning -- stands for a good deal longer
    // than that, which is most of what a real blast does and nearly all of what
    // makes one look real.
    s.tau = duration * 0.62;
    // How long what is left of her hangs about after the fire: a long while
    // over a town, and not at all inside a ship, where the smoke of a hit is
    // her own smoke and a lingering grey ball is a ghost over her.
    s.total = duration * linger;
    s.ball.material.uniforms.uKeep.value = 1;
    s.size = size;
    s.plumeOn = plume;

    s.ball.visible = true;
    s.ball.position.set(x, y, z);
    s.glare.visible = true;
    s.glare.position.set(x, y, z);
    s.glare.material.uniforms.uPower.value = power * (1 - 0.8 * grim);
    s.grim = grim;
    s.flash.visible = true;
    s.flash.position.set(x, y + size * 0.3, z);
    s.ball.material.uniforms.uSeed.value = Math.random();
    s.ball.material.uniforms.uPower.value = power * (1 - grim);
    s.ball.material.uniforms.uLife.value = grim;
    s.ball.material.uniforms.uTau.value = s.tau;
    s.origin = [x, y, z];
    for (let k = 0; k < LOBES; k++) {
      const m = s.lobes[k], at = s.lobeAt[k];
      // Round the sides and over the top, never underneath: the ground or
      // the sea is in the way there.
      const th = (k / LOBES + Math.random() * 0.15) * Math.PI * 2;
      const el = -0.15 + Math.random() * 1.0;
      const c = Math.cos(el);
      at.x = Math.cos(th) * c; at.y = Math.sin(el); at.z = Math.sin(th) * c;
      at.k = 0.45 + Math.random() * 0.30;
      at.lag = Math.random() * 0.12 * s.tau;
      m.visible = true;
      const u = m.material.uniforms;
      u.uSeed.value = Math.random();
      u.uPower.value = power * 0.6 * (1 - grim);
      u.uLife.value = grim;
      u.uTau.value = s.tau * (0.75 + Math.random() * 0.4);
      u.uKeep.value = 1;
      u.uAge.value = 0;
      u.uSize.value = 0.01;
    }

    s.plume.visible = plume;
    s.plume.position.set(x, y, z);
    s.plume.material.uniforms.uSeed.value = Math.random();
    s.plume.material.uniforms.uPower.value = power;

    // The shockwave over the ground; a blast inside a ship has none.
    s.ring.visible = ring;
    s.ring.position.set(x, y + 1.5, z);

    // Capped: past a point a bigger blast does not put out proportionally more
    // light at the range this is seen from, it just burns the picture out.
    s.lightPeak = light ? Math.min(size * 0.9, 130) : 0;
    s.light.visible = light && this.lights;
    s.light.position.set(x, y + size * 0.5, z);
    s.light.distance = size * 26;

    // Not every piece trails -- most of them are too small to be seen burning
    // -- but enough that the blast is ringed by falling streaks.
    let trailed = 0;
    const trailWant = Math.min(70, Math.round(debris * 0.32));
    for (let i = 0; i < debris; i++) {
      this.throwDebris(x, y, z, size, trailed < trailWant && Math.random() < 0.45);
      if (this.lastTrailed) trailed++;
    }
    if (remains > 0) this.remains(x, y, z, remains);
  }

  throwDebris(x, y, z, size, trail = false) {
    const i = this.debrisNext;
    this.debrisNext = (this.debrisNext + 1) % DEBRIS_MAX;
    const g = this.debris.geometry;
    const p = g.attributes.position, v = g.attributes.vel, b = g.attributes.born;
    const ps = g.attributes.psize;

    // Up and out, with the slow pieces staying low and the fast ones arcing.
    // Cubed, so most of what goes up is thrown a short way and only a few
    // pieces are flung right across the yard — a flat spread reads as a
    // firework, where a blast throws a dense low fan with a few outliers.
    const th = Math.random() * Math.PI * 2;
    const up = 0.20 + Math.random() * 0.80;
    const speed = size * (0.18 + Math.pow(Math.random(), 2.0) * 0.80);
    p.setXYZ(i, x, y + 2, z);
    v.setXYZ(i, Math.cos(th) * speed * (1 - up), speed * up * 1.5, Math.sin(th) * speed * (1 - up));
    // Long enough to be seen falling as well as rising. Small bits burn out
    // quickly; the few big ones tumble down for several seconds.
    const flight = 1.2 + Math.pow(Math.random(), 0.7) * 3.6;
    b.setXY(i, this.time, flight);
    // Fragments run from cinders up to scraps of plate, and the big ones are
    // rare: what a bomb mostly throws is small bits, a great many of them.
    const piece = size * (0.0016 + Math.pow(Math.random(), 4.0) * 0.011);
    ps.setX(i, piece);
    p.needsUpdate = v.needsUpdate = b.needsUpdate = ps.needsUpdate = true;

    // The fast ones that go high are the ones that are seen trailing.
    this.lastTrailed = trail && speed > size * 0.3 && up > 0.3;
    if (this.lastTrailed) {
      const vx = Math.cos(th) * speed * (1 - up), vy = speed * up * 1.5;
      const vz = Math.sin(th) * speed * (1 - up);
      // Fat enough at this range to read as a streak and not a string of
      // beads: the puffs are laid closer than their own width.
      const puff = 2 + size * 0.06;
      this.trails.arc(x, y + 2, z, vx, vy, vz, {
        flight: flight * 0.97,
        gravity: 42,
        floor: Math.min(y - 1, Math.max(0, y - 30)),
        spacing: 0.02,
        limit: 56,
        size: puff,
        grow: puff * 1.4,
        life: 2.4 + size * 0.012,
        burnFor: flight * (0.25 + Math.random() * 0.5),
        tone: 0.3 + Math.random() * 0.4,
        start: 0.04,
      });
    }
  }

  /** Keep the debris sized correctly when the window or the lens changes. */
  resize(viewportHeight, fovDeg) {
    this.debrisMat.uniforms.uPix.value =
      viewportHeight / (2 * Math.tan((fovDeg * Math.PI) / 360));
  }

  update(dt, camera = null) {
    this.time += dt;
    this.debrisMat.uniforms.uTime.value = this.time;
    this.trails.update(dt);

    for (const s of this.slots) {
      if (s.done) continue;
      s.age += dt;
      const age = s.age;
      // Her life in her own time. A big ball burns longer than a small one and
      // takes longer to come apart, and both fall out of this one number.
      const e = age / s.tau;

      // How big she is. Two stages: the detonation, which is over in a moment,
      // and the slow swell of a cloud entraining the air it is climbing
      // through, which goes on and on. Leaving the second out is what makes a
      // blast read as a balloon that inflates and then pops.
      const radius = s.size * (0.62 * (1 - Math.exp(-e * 3.2))
                             + 0.95 * (1 - Math.exp(-e * 0.35)));
      // The ball climbs as she goes -- gas this hot does not stay where it was
      // made -- and once she is cool she is still buoyant and still going up.
      const rise = s.size * (0.50 * (1 - Math.exp(-e * 1.6)) + 0.52 * Math.min(e, 4.5));

      // The card is grown to her, so the shader draws her at a fixed fraction
      // of it and never has to clip her against her own quad.
      s.ball.material.uniforms.uAge.value = age;
      // (2.7 x 0.74 / 0.62: the card is a little bigger than the ball needs,
      // so the heads standing proud of her have room before the card's edge.)
      s.ball.material.uniforms.uSize.value = radius * 3.22;
      s.ball.material.uniforms.uRise.value = rise;
      for (let k = 0; k < LOBES; k++) {
        const m = s.lobes[k], at = s.lobeAt[k];
        const la = Math.max(0, age - at.lag);
        const off = radius * 0.95;
        m.position.set(s.origin[0] + at.x * off, s.origin[1] + Math.max(0, at.y) * off * 0.8,
          s.origin[2] + at.z * off);
        const u = m.material.uniforms;
        u.uAge.value = la;
        u.uSize.value = radius * 3.22 * at.k * Math.min(1, la / (s.tau * 0.08) + 0.15);
        u.uRise.value = rise * (0.85 + 0.25 * at.y) + Math.min(0, at.y) * off;
        u.uKeep.value = s.ball.material.uniforms.uKeep.value;
      }

      s.flash.material.uniforms.uAge.value = age;
      s.flash.material.uniforms.uSize.value = s.size * (2.8 - 1.2 * (s.grim || 0));
      s.glare.material.uniforms.uAge.value = age;
      s.glare.material.uniforms.uSize.value = s.size * 2.6;
      s.glare.material.uniforms.uRise.value = rise * 0.7;

      if (s.plumeOn) {
        // The column runs on its own clock, and a slow one: it is still
        // standing over the town when the fire that made it is long out.
        const pl = age / (s.tau * 4.6);
        if (pl >= 1) { s.plume.visible = false; } else {
          s.plume.material.uniforms.uLife.value = pl;
          s.plume.material.uniforms.uSize.value = s.size * (3.4 + 1.6 * pl);
          s.plume.material.uniforms.uRise.value = s.size * (2.1 + 2.6 * pl);
        }
      }

      if (s.flash.visible && age > 0.16) s.flash.visible = false;

      // The shockwave off the ground is over in well under a second, whatever
      // the cloud above it is still doing.
      const rg = age / Math.max(0.35, s.tau * 0.8);
      if (rg >= 1) { s.ring.visible = false; } else {
        s.ring.material.uniforms.uLife.value = rg;
        s.ring.scale.setScalar(s.size * 4.5);
      }

      // The flash is nearly all in the first fifth of a second, then it is only
      // the fire in the smoke.
      const flash = Math.exp(-e * 7.0) + Math.exp(-e * 1.6) * 0.35;
      s.light.intensity = s.lightPeak * flash * 0.3;
      if (s.light.visible && flash < 0.01) s.light.visible = false;

      if (s.glare.visible && age > s.tau * 0.55) s.glare.visible = false;

      // Thinned out over the last third of her time rather than cut off.
      s.ball.material.uniforms.uKeep.value = Math.max(0, Math.min(1, (s.total - age) / (s.total * 0.33)));
      if (age > s.total) {
        s.done = true;
        s.ball.visible = s.plume.visible = s.ring.visible = s.light.visible = false;
        for (const m of s.lobes) m.visible = false;
        s.flash.visible = s.glare.visible = false;
      }
    }
    // And every card that is showing, into its layer's draw.
    if (camera) camera.updateMatrixWorld();
    for (const k in this.layers) this.layers[k].write(camera);
  }
}

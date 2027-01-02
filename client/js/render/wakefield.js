// The wake, as water.
//
// A wake used to be a sheet drawn over the sea: its own mesh, its own shading,
// lifted a hand's breadth clear of the surface so it would win the depth test.
// However carefully it was shaded it was a thing laid on the water rather than
// the water itself, and from the air that is exactly what it looked like -- a
// white shape floating a little above a sea that was not doing anything.
//
// This is the other way round. Nothing is drawn on the sea at all. What a ship
// leaves behind her is written into a map -- how much the water is lifted or
// pulled down at each point, how much foam is on it, how churned it is -- and
// the ocean reads that map in its own vertex and fragment stages. The surface
// is displaced by it. The ocean's own normals bend round it, its own lighting
// falls on it, its own chop rides over it. There is no wake object in the
// scene and nothing to fit against anything, because the wake is not on the
// water: it is the water.
//
// The map is two square patches of sea carried under the camera:
//
//   near   two kilometres across at a metre or two a texel, for the ship you
//          are standing on and anything close enough to see the bow break;
//   far    sixteen kilometres at sixteen metres, for the rest of the horizon;
//   fine   a few hundred metres round the one ship that is being watched, at a
//          hand's breadth or two a texel, which is where the torn edge of a
//          breaking crest and the lace behind it can be told apart.
//
// All are re-drawn every frame from the ships' tracks and both are snapped to
// their own texel grid, so the water does not crawl when the camera moves. The
// near one is carried ahead of the eye rather than under it: an orbit camera
// stands astern of the ship it is watching, and a patch centred on the camera
// puts its best detail on the water behind you and the ship herself outside
// it altogether.
//
// What is in the map is four numbers, all of them positive so they can be
// added together where two wakes cross -- which is what water does:
//
//   R  how far the surface is lifted, over WAKE_H metres
//   G  how far it is pulled down, the same
//   B  foam: how much of the surface is white
//   A  aeration: water her screws have been through, full of fine bubbles,
//      which the sea draws paler and glassier than the water round it

import * as THREE from '../../../vendor/three.module.js';
import { seaNoise, bakeSeaNoise } from './seafft.js';

/**
 * The metres of lift one full channel of the map stands for.
 *
 * Two and a half, where it was five: nothing a hull does to the sea stands
 * more than a metre high now (see the heights in the strip's shader), and
 * over eight bits that is a centimetre a step instead of two.
 */
export const WAKE_H = 2.5;

/** How wide the two patches are, in metres. */
export const NEAR_M = 2048;
export const FAR_M = 16384;
/** And the widest and narrowest the fine one is, by how long the ship in it is. */
export const FINE_M = [288, 672];

// Kelvin's half-angle. Every wake on deep water opens at this, whatever the
// ship and whatever her speed: it falls out of the dispersion relation, and it
// is why a wake photographed from the air always looks the same shape.
export const KELVIN = Math.tan((19.47 * Math.PI) / 180);

// How far she runs between the points of her track, and how many are kept.
export const STEP_M = 28;
// Enough that the fastest boat afloat lays a whole LIFE of track before the
// far end is let go of, so a wake always dies by its age and never by being
// cut off at a length.
export const POINTS = 128;
// Vertices across the ribbon. It is a strip of parameter space, not a picture:
// what is drawn into the map is worked out per texel in the fragment stage, so
// the columns only have to be close enough to keep the strip's own edges
// straight where it bends.
const COLS = 9;
/** How long a piece of wake stays on the water, in seconds. */
export const LIFE = 150;
// The longest track she keeps, measured from her stem. Her strip is faded out
// toward this by distance, so its far end is soft and stays put rather than
// stepping aft a whole piece of track every time she lets go of one.
const TRACK_M = (POINTS - 2) * STEP_M;

/** How fast the white arms of her bow wave draw away from her track. */
export const ARM_K = 0.235;

/** Hermite step, as GLSL has it. */
function smooth(a, b, x) {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
}

/**
 * How far astern of her stem her own waves run before they have died.
 *
 * A ship's length or so past her transom, and never more than a few hundred
 * metres past it whatever she is. The strip's shader fades the wave train
 * out by here and the strip only spreads at Kelvin's angle this far, so the
 * two are worked out from one place.
 */
export function waveReach(length) {
  return length * 1.1 + Math.min(length * 1.4, 260);
}

// The strip is laid out in the world, so a ship that puts her helm over leaves
// her wake curving astern instead of swinging it round with her like a tail.
const RIBBON_VERT = /* glsl */`
attribute float aAge;      // seconds since this piece of water was disturbed
attribute float aSide;     // -1 to port, +1 to starboard
attribute float aSpeed;    // how fast she was going when she made it
attribute float aHalf;     // half the strip's width here, in metres
attribute float aRun;      // how far astern of her stem this is, in metres
attribute float aTail;     // 1 in the body of the strip, 0 at its far end
attribute float aOdo;      // how far she had run, all told, when she laid it
varying float vAge;
varying float vTail;
varying float vSide;
varying float vSpeed;
varying float vHalf;
varying float vRun;
varying float vOdo;
varying vec2 vWorld;

void main() {
  vAge = aAge;
  vSide = aSide;
  vSpeed = aSpeed;
  vHalf = aHalf;
  vRun = aRun;
  vTail = aTail;
  vOdo = aOdo;
  // The strip's mesh sits at the origin, so this is where it is on the sea.
  vWorld = position.xz;
  // Straight into the map's own frame: the camera looking down on it is
  // orthographic, so this is a plan of the sea and nothing else.
  gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
}
`;

const RIBBON_FRAG = /* glsl */`
precision highp float;
uniform float uLife;
uniform float uBeam;
uniform float uStern;      // her length: stem to transom
uniform float uSide[16];   // her half breadth at the waterline, stem to transom, at its fullest so far
uniform vec4 uScrew;       // her screws: how far abaft her stem, her half breadth there, how far out they are, their radius
uniform float uAhead;      // how far ahead of her stem the strip begins
uniform float uReach;      // how far astern of her stem her waves have died
uniform float uScale;      // metres of lift one channel stands for
uniform float uOpacity;
varying float vAge;
varying float vSide;
varying float vSpeed;
varying float vHalf;
varying float vRun;
varying float vTail;
varying float vOdo;
varying vec2 vWorld;

// The tile everything on the sea is broken up by (NOISE_FRAG in seafft.js),
// laid m metres to a tile: x noise a thirty-second of that across, y the net
// of foam's threads, z bubbles, w soft noise an eighth of it across. Looked up
// at the mip that goes with the map's own texel, so what a patch is too coarse
// to hold is in it as an average and nothing sparkles.
uniform sampler2D uNoise;
float gTex = 1.0;
vec4 tile(vec2 p, float m) { return textureLod(uNoise, p / m, log2(max(gTex * 512.0 / m, 1.0))); }
// Noise about nought, most of it within a half either way.
float nz(float v) { return (v - 0.47) * 2.1; }

// What a hull does to the height of the sea, in metres. The same for every
// ship afloat: a battleship spreads her wave over more water than a destroyer
// does, she does not stand it any higher. These used to be fractions of her
// beam, so a Yamato threw a sea three times the height of a Fletcher's and
// the two wakes looked like different oceans.
const float BOW_H = 0.80;     // the water heaped up either side of her stem
const float ARM_H = 0.55;     // the bow wave itself, standing along its arms
const float SIDE_H = 0.40;    // the trough her displacement drags along her
const float AFT_H = 0.45;     // the hollow under her counter
const float DIV_H = 0.42;     // the diverging waves off her bow
const float TRANS_H = 0.20;   // the transverse waves strung astern of her
const float CHOP_H = 0.26;    // the confused water her screws leave

// How fast the white arms of her bow wave draw away from her track: a slim
// arrow, thirteen degrees a side. It lies inside Kelvin's wedge, which is the
// waves' and opens at nineteen and a half.
const float ARM_K = ${ARM_K.toFixed(4)};

void main() {
  float age = vAge / uLife;
  if (age > 1.0) discard;
  float sgn = sign(vSide + 1e-6);
  float m = abs(vSide) * vHalf;          // metres off her track
  // Metres astern of her stem; negative is water still ahead of her.
  float run = vRun - uAhead;
  // Nothing is written where the strip is feathered to nothing (see edge at
  // the end): its outer tenth either side, its finished tail, and the water
  // ahead of the first rise at her stem. The strip is laid wide enough for her
  // widest waves, so this is most of it -- and every texel of it was worked
  // through all the noise below to be multiplied by nought.
  if (abs(vSide) >= 0.90 || vTail <= 0.0 || run <= -uAhead || uOpacity <= 0.0) discard;

  // How hard she is pushing. Nothing at steerage way and full height by ten
  // knots or so -- and, once she is under way, not a matter of how big she
  // is or how hard she is driven: see the heights above.
  float drive = smoothstep(0.6, 5.5, vSpeed);
  if (drive < 0.01) discard;

  // How much sea a texel of the map is, across her track: nothing below is
  // drawn finer than the map can hold.
  float px = clamp(fwidth(vSide * vHalf), 0.12, 24.0);
  gTex = px;

  // ---- how wide the white water is here -----------------------------------
  //
  // The one curve that gives a wake its shape seen from the air. Her bow
  // wave is an arrow: it starts at the cutwater, at a point, keeps just clear
  // of her side while she is still broadening, and from her shoulder runs on
  // out and aft in a straight line.
  float alongHull = clamp(run / max(uStern, 1.0), 0.0, 1.0);
  // Her own half beam at this point of her length, off her own waterline.
  float sAt = alongHull * 15.0, sLo = floor(sAt);
  float hullHalf = mix(uSide[int(sLo)], uSide[int(min(sLo + 1.0, 15.0))], sAt - sLo);
  float aft = max(run, 0.0);
  float clearOf = hullHalf + min(aft * 0.17, 0.6 + uBeam * 0.085);
  float spread = 0.5 * (clearOf + aft * ARM_K + sqrt((clearOf - aft * ARM_K) * (clearOf - aft * ARM_K) + aft * 0.12));
  // How far astern of the transom this water is: nothing at all until she has
  // gone by, and it is only past her that the wash is free to open out.
  float runS = max(run - uStern, 0.0);
  // Sublinear, because a wake broadens quickly just astern of the screws and
  // then hardly at all.
  float openAft = pow(runS, 0.62) * 0.26
                + min(max(vAge - uStern / max(vSpeed, 2.0), 0.0), 140.0) * 0.07;
  // And from her screws on, where it leaves her side, it fans out: soon as wide
  // as a ship of her beam churns, however fine she is drawn in aft.
  float runP = run - uScrew.x;
  openAft += max(uBeam * 0.40 - uScrew.y, 0.0) * smoothstep(0.0, uStern * 0.16, runP)
           + clamp(runP, 0.0, uStern * 0.22) * 0.055;
  // What the mound and the hollows are measured against. They are shapes in
  // the water rather than marks on it, so they are never a hairline.
  float wide = max(hullHalf, uBeam * 0.32) + uBeam * 0.12;

  // Both wave systems are set by her speed alone: 2*pi*V^2/g between the
  // transverse crests, sixty-five metres at twenty knots, a hundred and fifty
  // at thirty.
  float lam = clamp(6.2831853 * vSpeed * vSpeed / 9.81, 10.0, 300.0);
  float kT = 6.2831853 / lam;

  // Her waves are hers. They stand round her and go along with her, and a
  // ship's length or so past her transom they have spread themselves into
  // nothing. They used to run out along Kelvin's arms for the better part of
  // a mile, with a line of white on each, and from any height at all that was
  // a great arrowhead ruled on the sea with the ship at its point.
  float near = 1.0 - smoothstep(uStern * 1.05, uReach, run);
  // Everything that is hers -- the mound at her stem, the trough and the
  // white down her side, the boil under her counter -- stands in the water
  // only while she is there making it. This is how much longer this water
  // has been lying than it would have if she had held her speed: nothing
  // while she runs on, and growing from the moment she slows or stops, so
  // what she left alongside dies away on the water like the rest of her wake
  // rather than standing there until the whole of it is cleared.
  float lag = max(vAge - max(vRun, 0.0) / max(vSpeed, 0.5), 0.0);
  float hers = 1.0 - smoothstep(1.5, 9.0, lag);
  // And nothing lasts. The waves go first -- they are water, and water spreads
  // its energy until there is none of it anywhere.
  float liveW = 1.0 - smoothstep(0.02, 0.30, age);

  // The clock on the trail starts at her transom rather than her stem: the
  // water just astern of her is the newest in the wake, however long ago her
  // bow went past it.
  float tSt = max(vAge - uStern / max(vSpeed, 2.0), 0.0);
  float ageF = tSt / uLife;
  // The foam goes in well under half the time the bubbles under it take to
  // come up, and the bubbles thin out from the start rather than all at once
  // at the end. That is the whole look of an old wake: a long pale band with
  // no white left on it, fading into the sea.
  float liveF = 1.0 - smoothstep(0.0, 0.62, ageF);
  float liveA = pow(1.0 - smoothstep(0.02, 1.0, ageF), 1.6);

  // ---- the shape of the water ---------------------------------------------
  // The sea heaped up either side of her stem, the trough her own displacement
  // drags along her side, and the hollow the screws pull down astern.
  float bowRun = smoothstep(-3.0, 4.0, run) * (1.0 - smoothstep(0.0, uStern * 0.20, run));
  float bowSide = 1.0 - smoothstep(wide * 0.55, wide * 1.9, m);
  float bow = bowRun * bowSide * drive * BOW_H;
  // And the bow wave going out along its arms: a ridge, steep on the side it
  // is going and easy behind, sinking as it goes.
  float dArm = spread - m;               // metres inside the arm's leading edge
  float ridgeW = 2.2 + aft * 0.045 + px;
  float ridge = smoothstep(-ridgeW * 0.55, ridgeW * 0.35, dArm) * (1.0 - smoothstep(ridgeW * 0.35, ridgeW * 2.0, dArm));
  float armRun = smoothstep(0.0, 10.0, run) * (1.0 - smoothstep(uStern * 0.35, uStern * 1.25, run));
  float ampA = ARM_H * drive * ridge * armRun;

  float sideRun = smoothstep(uStern * 0.05, uStern * 0.25, run)
                * (1.0 - smoothstep(uStern * 0.70, uStern * 1.10, run));
  float sideM = smoothstep(wide * 0.55, wide * 1.05, m)
              * (1.0 - smoothstep(wide * 1.35, wide * 2.4, m));
  float hollow = -sideRun * sideM * drive * SIDE_H;

  float sternRun = smoothstep(uStern * 0.78, uStern * 1.00, run)
                 * (1.0 - smoothstep(uStern * 1.05, uStern * 1.9, run));
  float sternM = 1.0 - smoothstep(wide * 0.45, wide * 1.4, m);
  float hollowAft = -sternRun * sternM * drive * AFT_H;

  // Kelvin's waves, by the angles that can stand still beside a moving ship.
  // At any point inside the wedge two of them can: one running nearly along
  // with her, the transverse wave, and one running out from her side, the
  // diverging wave. The two meet along the wedge's edge, which is why the
  // edge is where the crests stand highest, short and slanting, one behind
  // another. (tq is the tangent of a wave's angle off her track; outside the
  // wedge there is no such wave, and what is there is only the edge dying.)
  float kx = aft + uBeam * 0.35, ky = max(m, 0.05);
  float inside = kx * kx - 8.0 * ky * ky;
  float root = sqrt(max(inside, 0.0));
  float tD = -(kx + root) / (4.0 * ky), tT = -(kx - root) / (4.0 * ky);
  float phD = kT * sqrt(1.0 + tD * tD) * (kx + ky * tD);
  float phT = kT * sqrt(1.0 + tT * tT) * (kx + ky * tT);
  float wedge = ky * 2.8284271 / kx;     // 1 on the edge of it
  float past = 1.0 - smoothstep(1.0, 1.16, wedge);
  // The diverging ones crowd together toward her track, shorter and shorter:
  // let go of well before the map cannot hold them.
  float longD = lam / (1.0 + tD * tD);
  float envD = past * smoothstep(0.50, 0.92, wedge) * smoothstep(px * 5.0, px * 9.0, longD)
             * smoothstep(uStern * 0.10, uStern * 0.45, run);
  float ampD = DIV_H * envD * drive * liveW * near;
  float envT = past * (1.0 - smoothstep(0.30, 0.95, wedge) * 0.6)
             * smoothstep(uStern * 0.55, uStern * 1.10, run);
  float ampT = TRANS_H * envT * drive * liveW * near;

  float h = (bow + ampA + hollow + hollowAft) * hers + ampD * cos(phD) + ampT * cos(phT);

  // ---- in the water's own frame -------------------------------------------
  // Everything below that is broken up -- the patches of foam, the threads of
  // it, the ragged edges of the trail -- is broken up by noise laid in the
  // water rather than on the ship: across her track in metres off it, and
  // along it by how far she had run when she laid it. Neither of those moves
  // while she sails on, so a patch of foam stays on the piece of sea she left
  // it on and dies there. It used to be measured from her stem, and slid
  // after her down the wake -- and jumped back twenty metres every time she
  // laid another piece of track.
  //
  // Across her track, though, the water is not still: what she has thrown
  // aside goes on spreading away from her, slowly, for as long as it lasts.
  // The noise is read at a point that falls back toward her track as the
  // water ages, so every patch and thread on it is carried outward at a
  // walking pace -- the wash easing away from her rather than lying where
  // she dropped it.
  // (In proportion to how far off it is. Taken off it by the metre, everything
  // near her track came to nought and the trail was ruled across in bars.)
  float outM = m / (1.0 + min(vAge, 140.0) * 0.011);
  vec2 wq = vec2(outM * sgn, vOdo);
  // The water does go on moving, slowly, on its own clock: the noise turns
  // over on the age of the water, so a patch changes shape as it dies rather
  // than sitting there like a transfer.
  float stir = vAge * 0.10;
  // Eddies, a few metres and a few tens of metres across: churned water rolls,
  // and nothing in it runs straight.
  //
  // Most of the strip is water that has nothing on it but the shape of her
  // waves: outside the arrow, and between its arms and her trail. None of the
  // looks that follow are taken there.
  float force = smoothstep(2.5, 13.0, vSpeed);
  float spent = 1.0 - smoothstep(uStern * (0.20 + 0.28 * force), uStern * (0.90 + 0.80 * force), run);
  float arm = smoothstep(-1.0, 3.0, run) * spent * (0.25 + 0.75 * force) * drive;
  float qRun = runP;
  float dQ0 = uScrew.y + max(qRun, 0.0) * ARM_K * 0.85 - m;
  float secs = ARM_K * max(vSpeed, 2.0);
  bool onArm = arm > 0.002 && dArm > -5.0 - aft * 0.03 && dArm < secs * 13.0 + 12.0;
  bool onQuarter = qRun > 0.0 && qRun < uStern * (0.50 + 0.40 * force) && dQ0 > -6.0 && dQ0 < secs * 8.0 + 8.0 && force * drive > 0.002;
  bool onTrail = runP > -1.0 && m < (min(hullHalf, uScrew.y) + openAft) * 2.0 + 3.0;
  float foam = 0.0, aer = 0.0;
  if (onArm || onQuarter || onTrail) {
  vec4 e1 = tile(wq + stir, 150.0), e2 = tile(wq.yx + 31.0 - stir, 61.0);
  vec2 eddy = vec2(nz(e1.w), nz(e2.w)) * 3.4 + vec2(nz(e2.x), nz(e1.x)) * 1.1;

  // ---- the trail ------------------------------------------------------------
  // The water her screws have been through. It breaks out against her side
  // abreast of them, as wide there as she is, and opens from there, well inside the arms of her
  // bow wave, with dark sea between them. Its edges are
  // ragged, because churned water does not stop along a ruled line.
  float coreW = min(hullHalf, uScrew.y) + openAft;
  // It begins at her screws, not behind her: she draws in from there, and the
  // white fills what she leaves, hard up against her plating.
  float behind = smoothstep(-1.0, 2.0 + uStern * 0.012, runP);
  float joined = 1.0 - smoothstep(uStern * 0.04, uStern * 0.24, runP);
  // They billow: the churned water rolls out into the sea either side in
  // lobes, big ones and small ones on those, the more so the older it is.
  // Each side has its own, about as long as the trail is wide.
  float lobe = (onTrail ? nz(tile(vec2(sgn * 37.0 + m * 0.10, vOdo), max(coreW, 6.0) * 11.0).w) * 0.42 : 0.0)
             + nz(e2.w) * 0.20 + nz(e1.x) * 0.12;
  float rag = mix(0.30, 1.0, smoothstep(0.0, 16.0, tSt)) * (1.0 - joined * 0.6);
  float mE = m / max(coreW * (1.0 + lobe * rag), 0.5);
  float inCore = 1.0 - smoothstep(mix(0.66, 0.90, joined), mix(1.0, 1.10, joined), mE);
  float inBand = 1.0 - smoothstep(0.86, 1.34, mE);

  // The confused water just astern of her is not flat: it is a heap of short
  // chop with nothing to do with the swell, and it settles in half a minute.
  float wash = behind * inBand * (1.0 - smoothstep(4.0, 40.0, tSt)) * drive;
  if (wash > 0.002) h += nz(tile(wq + eddy, 74.0).x) * CHOP_H * wash;

  // ---- foam ---------------------------------------------------------------
  // How much of the surface is white, which the ocean turns into foam per
  // pixel. Never all of it: even the boil under her counter is broken water
  // with the sea showing through.
  //
  // The arms of her bow wave: the arrow. From the cutwater the sea she turns
  // aside curls over and breaks along one line either side of her: clean dark
  // sea outside it, white along it, and behind it the lace it has left lying
  // on the water, which is dying from the moment the crest has gone by.
  // Between that and her plating is dark water again. (There was a white strip
  // against her side here, the whole length of her, and a patch of foam pushed
  // along ahead of her stem. No ship has either.)
  float wob = nz(e1.w) * min(0.4 + aft * 0.022, 3.6) + nz(e2.x) * min(0.35 + aft * 0.006, 1.3);
  float dF = dArm + wob;
  // How long ago the crest went over this water, in seconds.
  float since = max(dF, 0.0) / (ARM_K * max(vSpeed, 2.0));
  // How hard it is breaking: a ripple at ten knots, a sheet at thirty, and
  // spent by a ship's length or so astern of where it began.
  // One unbroken curl at her stem, and further aft no longer one crest but the
  // heads of her diverging waves, one behind another down the arm. Each of
  // them lies slanted across it, so it breaks along a line of its own that
  // runs out and aft past the next one's shoulder: feathers on a wing, which
  // is what gives a wake its look from the air. They go along with her, being
  // her waves; the white they leave behind them is the sea's, and stays.
  float feather = smoothstep(uStern * 0.10, uStern * 0.52, run);
  float gapF = clamp(lam * 0.30, 6.0, 34.0) * (0.70 + 0.55 * clamp(run / max(uStern * 1.4, 1.0), 0.0, 1.0));
  float ph = (run - m * 1.55) / gapF + nz(e1.w) * 0.16 + sgn * 0.19;
  float nth = floor(ph), into = ph - nth;
  float one = fract(sin(nth * 12.9898 + sgn * 4.1) * 43758.5453);
  // Sharp where it breaks, torn away behind.
  float fw = clamp(px * 1.2 / gapF, 0.04, 0.5);
  float plume = smoothstep(0.0, fw, into) * exp(-into * (3.6 - 1.2 * force)) * (0.55 + 0.45 * one);
  plume = mix(plume, 0.33, smoothstep(0.25, 0.6, px / gapF));
  // The end of each reaches out past the line of the arm, and thins to a point.
  float tip = 0.35 + feather * (0.8 + aft * 0.016) + px * 0.5;
  float lead = smoothstep(-tip, tip * 0.45, dF - feather * into * 1.6);
  float deep = (1.4 + 2.6 * force) * (0.80 + 0.20 * smoothstep(0.0, uStern * 0.25, run)) + aft * 0.020 + px * 0.5;
  float inward = max(dF, 0.0) / deep;
  // Curdled along the crest itself.
  vec4 c1 = vec4(0.47), c2 = c1, t1 = c1, t2 = c1;
  if (onArm || onQuarter) {
    c1 = tile(wq * vec2(1.0, 0.72) + eddy * 0.5, 23.0); c2 = tile(wq.yx + eddy * 0.3, 8.2);
    t1 = tile(vec2(wq.x, wq.y * 0.24) + eddy * 0.55, 21.0); t2 = tile(vec2(wq.x, wq.y * 0.40) + eddy * 0.35, 8.8);
  }
  float curd = clamp(0.5 + nz(c1.y) * 0.62 + nz(c2.y) * 0.34, 0.0, 1.0);
  float crestF = lead * exp(-inward * inward * 1.1) * mix(1.0, plume * 1.7, feather) * (0.55 + 0.75 * curd);
  // What it leaves: threads and torn patches, drawn out along the way the
  // water is going by, thinner and thinner till the sea has closed over them.
  float thread = clamp(0.5 + nz(t1.y) * 0.75 + nz(t2.y) * 0.45, 0.0, 1.0);
  float gone = exp(-since / (1.1 + 1.9 * force));
  float laceF = smoothstep(-0.3, 1.2, dF) * smoothstep(0.98 - gone * 0.85, 1.30 - gone * 0.62, thread + 0.18 * plume * feather)
              * gone * smoothstep(hullHalf + 0.4, hullHalf + 4.5, m);
  // And at her cutwater it is one solid curl, springing from the steel.
  float curlF = exp(-aft / (3.0 + uStern * 0.045)) * lead * (1.0 - smoothstep(deep * 0.7, deep * 1.5, dF));
  float armF = arm * (max(crestF * 1.25, curlF * (0.75 + 0.5 * curd)) + laceF * 0.85);
  // The slanted crests stand up out of the water as well as whitening it.
  h += arm * lead * exp(-inward * inward * 0.6) * mix(0.10, plume * 0.34, feather) * hers;

  // A second and lesser pair springs from her quarters, where the sea closes
  // in behind her and is thrown out again.
  float dQ = dQ0 + wob * 0.8;
  float sinceQ = max(dQ, 0.0) / (ARM_K * max(vSpeed, 2.0));
  float phQ = (qRun - m * 1.45) / (gapF * 0.72) + nz(e2.w) * 0.2;
  float intoQ = fract(phQ);
  float plumeQ = mix(smoothstep(0.0, clamp(fw * 1.4, 0.05, 0.5), intoQ) * exp(-intoQ * 3.0), 0.36, smoothstep(0.25, 0.6, px / gapF));
  float quarter = smoothstep(0.0, uStern * 0.03, qRun) * (1.0 - smoothstep(uStern * 0.12, uStern * (0.50 + 0.40 * force), qRun))
                * smoothstep(-0.8 - px * 0.6, 0.6 + px * 0.6, dQ - intoQ * 1.2)
                * (exp(-sinceQ * sinceQ * 1.2) * plumeQ * 1.5 * (0.5 + 0.7 * curd)
                   + smoothstep(1.0 - 0.8 * exp(-sinceQ / 1.8), 1.32 - 0.55 * exp(-sinceQ / 1.8), thread) * exp(-sinceQ / 1.8) * 0.8)
                * force * drive;

  // The wash off her screws. Nearly solid straight astern of the transom, in
  // heaps that turn over as the race spreads; a few hundred metres back it has
  // opened into a net, cells of dark water with foam gathered along their
  // walls, wider and wider as the foam drains and drawn out along the track by
  // the shear between the churned water and the sea either side; and past that
  // there is no white left, only the pale band it was lying on.
  float old1 = smoothstep(5.0, 30.0, tSt), old2 = smoothstep(26.0, 80.0, tSt);
  vec2 wt = wq + eddy * mix(0.9, 2.0, old1);
  vec4 n1 = vec4(0.47), n2 = n1, n3 = n1;
  if (onTrail) {
  n1 = tile(wt * vec2(1.0, mix(0.9, 0.5, old1)), mix(20.0, 34.0, step(0.5, old1)));
  n2 = tile(wt.yx * vec2(mix(0.9, 0.6, old2), 1.0) + 11.0, 9.4);
  n3 = tile(wt * vec2(1.0, 0.34) + 57.0, 58.0);
  }
  float net = 0.5 + mix(nz(n1.y) * 0.60 + nz(n2.y) * 0.42, nz(n3.y) * 0.72 + nz(n2.y) * 0.26, max(old1 * 0.6, old2));
  // How much of it is white, by how long it has lain there.
  float cover = mix(0.80, 0.56, old1) * (1.0 - smoothstep(12.0, 95.0, tSt) * 0.90);
  // The race itself runs down the middle of it, two streams of it till they
  // have run together; and along either margin, where the churned water shears
  // against the still, the foam is rolled up into a line of its own.
  float twin = 1.0 - smoothstep(uStern * 1.10, uStern * 1.9, run);
  float jet = exp(-pow((m - uScrew.z * twin) / max(coreW * 0.42, 1.0), 2.0));
  float rim = smoothstep(0.60, 0.88, mE) * (1.0 - smoothstep(0.94, 1.14, mE));
  float across = clamp(0.62 + 0.42 * jet + 0.30 * rim * (1.0 - old2) - 0.20 * old1 * (1.0 - rim) * (1.0 - jet), 0.0, 1.15);
  // Against her transom it is a boil with hardly a hole in it.
  float boil = 1.0 - smoothstep(0.0, uStern * 0.10 + 4.0, runS);
  // Great patches of it are thinner than others.
  float thick = clamp(cover * across * (0.78 + 0.55 * clamp(0.5 + nz(e1.w) * 0.8, 0.0, 1.0)) + 0.22 * boil, 0.0, 1.0);
  float torn = smoothstep(0.98 - thick, 1.34 - thick * 0.72, net);
  float core = max(inCore, rim) * behind * liveF * (torn * 0.86 + thick * thick * 0.24) * smoothstep(0.0, 0.3, thick);
  // Under her counter itself the water is not broken, it is boiling: the
  // screw race heaped up and thrown white, widest just abaft her transom.
  float race = behind
             * (1.0 - smoothstep(uStern * 1.08, uStern * 1.75, run))
             * (1.0 - smoothstep(coreW * mix(0.35, 0.80, joined), coreW * mix(0.90, 1.05, joined), m)) * drive;

  // Added up, but never past what broken water is: the more of it there is
  // already, the less another lot of it whitens.
  foam = (armF + quarter * 0.75
             + race * clamp(0.18 + net * 0.85, 0.0, 1.0)) * hers + core;
  foam = 0.96 * (1.0 - exp(-foam * 1.45));
  // Foam stands on the water, and its heaps higher than its hollows.
  h += foam * (0.05 + 0.11 * clamp(max(net * behind, curd * (1.0 - behind)), 0.0, 1.0));

  // ---- aeration -----------------------------------------------------------
  // The water her screws and her bow have been through, foam or no foam. It
  // is a little wider than the white on it, and it lasts the whole life of
  // the wake: the bubbles take minutes to come up. In clouds, not a sheet.
  float puff = clamp(0.5 + nz(e1.w) * 0.55 + nz(n1.w) * 0.35, 0.0, 1.0);
  aer = inBand * behind * liveA * mix(0.55, 1.0, puff) * drive;
  // And the lace her arms have left goes on fizzing under the surface.
  aer = max(aer, arm * lead * exp(-since / (1.8 + 2.9 * force)) * (0.30 + 0.30 * puff) * hers);
  // Anything white has bubbles under it.
  aer = max(aer, foam * 0.85);
  }

  // Feathered in from the strip's own edges, or the strip is what you see.
  float edge = (1.0 - smoothstep(0.70, 0.90, abs(vSide))) * vTail;
  edge *= smoothstep(0.0, 0.015, vAge);
  edge *= uOpacity;

  h *= edge;
  foam *= edge;
  aer *= edge;

  gl_FragColor = vec4(max(h, 0.0) / uScale, max(-h, 0.0) / uScale, foam, aer);
}
`;

/**
 * One ship's track, and the strip of parameter space drawn from it.
 *
 * Told where she is each frame. Keeps the points she has been through and
 * rebuilds the strip that covers them; the strip is drawn into the wake map by
 * the field below, twice -- once into each patch.
 */
export class Wake {
  constructor({ length = 120, beam = 14 } = {}) {
    this.length = length;
    this.beam = beam;
    // The head of the track rides her stem. Every wave she makes is made at
    // the bow, so a track that starts at her transom has no water in it where
    // the bow wave actually is.
    //
    // And a little ahead of it, so that the strip's own end is never seen: her
    // bow wave rises just before her cutwater. No white is laid out there: the
    // arrow begins at her stem.
    this.ahead = Math.min(12, Math.max(6, beam * 0.5));
    this.bowOffset = length * 0.5 + this.ahead;
    this.reach = waveReach(length);
    this.pts = [];
    this.clock = 0;
    // How far her stem has run, all told. Every piece of her track carries
    // the reading it was laid at, so how far astern of her any of it is comes
    // straight off the difference -- and so does where a patch of foam sits
    // along it, which is what keeps it on the piece of sea it was made on.
    this.odo = 0;
    this.opacity = 1;
    this.build();
  }

  /**
   * Where her waterline really begins and ends, in her own frame, and how broad
   * it is. Her stem rakes: the cutwater is metres abaft the end of her deck, and
   * an arrow that starts at the end of her deck starts in front of her.
   */
  fit(aft, fore, beam, side = null, screws = null) {
    if (!(fore - aft > this.length * 0.5) || !(beam > 0)) return;
    const u = this.mat.uniforms, long = fore - aft, wide = Math.min(beam, this.beam * 1.15);
    u.uAhead.value = Math.max(0, this.bowOffset - fore);
    u.uStern.value = long;
    u.uBeam.value = wide;
    this.shape(long, wide, side && ((t) => side(fore - long * t)), screws && { ...screws, run: fore - screws.z });
  }

  /**
   * Her waterline and her screws, for the white to lie against the one and come
   * from the other: `side(t)` her half breadth from stem (0) to transom (1).
   * Without them, a ship of ordinary lines.
   */
  shape(long, beam, side, screws) {
    const u = this.mat.uniforms, S = u.uSide.value, n = S.length;
    const lines = (t) => { const e = 1 - Math.min(1, t / 0.34); return beam * 0.5 * (1 - e * e); };
    let most = 0;
    // The widest she has been so far: the sea she has parted does not close
    // in again on her side as she narrows aft.
    for (let i = 0; i < n; i++) S[i] = most = Math.max(most, Math.min(side ? side(i / (n - 1)) : lines(i / (n - 1)), beam * 0.55) || 0);
    if (!(most > beam * 0.25)) for (let i = 0; i < n; i++) S[i] = lines(i / (n - 1));
    const run = Math.min(long * 0.985, Math.max(long * 0.68, screws ? screws.run : long * 0.9));
    const there = Math.max(beam * 0.06, Math.min(beam * 0.5, side ? side(run / long) || 0 : beam * 0.42));
    u.uScrew.value.set(run, there, screws ? screws.x : beam * 0.2, screws ? screws.r : 2);
  }

  build() {
    const verts = POINTS * COLS;
    const pos = new Float32Array(verts * 3);
    const age = new Float32Array(verts);
    const side = new Float32Array(verts);
    const speed = new Float32Array(verts);
    const half = new Float32Array(verts);
    const run = new Float32Array(verts);
    const tail = new Float32Array(verts);
    const odo = new Float32Array(verts);
    for (let i = 0; i < POINTS; i++) {
      for (let j = 0; j < COLS; j++) side[i * COLS + j] = (j / (COLS - 1)) * 2 - 1;
    }
    const idx = [];
    for (let i = 0; i < POINTS - 1; i++) {
      for (let j = 0; j < COLS - 1; j++) {
        const a = i * COLS + j;
        idx.push(a, a + 1, a + COLS + 1, a, a + COLS + 1, a + COLS);
      }
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('aAge', new THREE.BufferAttribute(age, 1));
    geo.setAttribute('aSide', new THREE.BufferAttribute(side, 1));
    geo.setAttribute('aSpeed', new THREE.BufferAttribute(speed, 1));
    geo.setAttribute('aHalf', new THREE.BufferAttribute(half, 1));
    geo.setAttribute('aRun', new THREE.BufferAttribute(run, 1));
    geo.setAttribute('aTail', new THREE.BufferAttribute(tail, 1));
    geo.setAttribute('aOdo', new THREE.BufferAttribute(odo, 1));
    geo.setIndex(idx);
    // A bounding sphere big enough for anything the strip can become, so the
    // ortho camera drawing the map never culls a wake that is half inside it.
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e7);
    this.geo = geo;

    this.mat = new THREE.ShaderMaterial({
      vertexShader: RIBBON_VERT,
      fragmentShader: RIBBON_FRAG,
      uniforms: {
        uLife: { value: LIFE },
        uBeam: { value: this.beam },
        // Until she is measured (fit), a stem raked as most are.
        uStern: { value: this.length * 0.96 },
        uSide: { value: new Float32Array(16) },
        uScrew: { value: new THREE.Vector4() },
        uAhead: { value: this.ahead + this.length * 0.02 },
        uReach: { value: this.reach },
        uScale: { value: WAKE_H },
        uOpacity: { value: 1 },
        uNoise: { value: seaNoise() },
      },
      // Where two wakes cross, the water does both. Added rather than blended,
      // which is what superposition means and what stops one ship's wake
      // cutting a hole in another's.
      transparent: true,
      blending: THREE.CustomBlending,
      blendSrc: THREE.OneFactor,
      blendDst: THREE.OneFactor,
      blendSrcAlpha: THREE.OneFactor,
      blendDstAlpha: THREE.OneFactor,
      depthTest: false,
      depthWrite: false,
      side: THREE.DoubleSide,
    });
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.shape(this.length * 0.96, this.beam);
    this.mesh.frustumCulled = false;
    this.mesh.visible = false;
  }

  /** Where she is now, and how fast. Lays another piece of track if she has run far enough. */
  update(dt, x, z, heading, speed) {
    this.clock += dt;
    if (this.opacity < 1) this.setOpacity(1);
    const bx = x + Math.sin(heading) * this.bowOffset;
    const bz = z + Math.cos(heading) * this.bowOffset;
    // How far she is from the last piece of water she laid. Further than she
    // could have sailed since means she did not sail it -- she was put there,
    // at the start of a battle or when a view of her is built fresh -- and
    // joining the two would rule a straight band of wake across the sea from
    // where she was to where she is.
    const gap = this.pts.length > 1
      ? Math.hypot(bx - this.pts[1].x, bz - this.pts[1].z) : 0;
    const jumped = this.pts.length > 1
      && gap > Math.max(STEP_M * 3, Math.abs(speed) * dt * 8 + STEP_M);
    // Run on from wherever her stem was last frame. Not across a jump: she did
    // not sail that.
    const head = this.pts[0];
    if (head && !jumped) this.odo += Math.hypot(bx - head.x, bz - head.z);
    const cur = {
      x: bx, z: bz, t: this.clock, v: Math.abs(speed), h: heading, odo: this.odo,
    };
    if (this.pts.length < 2 || jumped) {
      this.pts = [cur, { ...cur }];
    } else if (gap >= STEP_M) {
      this.pts.unshift(cur);
      if (this.pts.length > POINTS) this.pts.length = POINTS;
    } else {
      this.pts[0] = cur;
    }

    this.lay();
  }

  /** Write the track she has laid into the strip. */
  lay() {
    if (this.pts.length < 3) { this.mesh.visible = false; return; }
    // Drop what has aged out of the water, keeping one point past it so the
    // strip still reaches the end of what is left.
    while (this.pts.length > 3 && this.clock - this.pts[this.pts.length - 2].t > LIFE) this.pts.pop();
    if (this.clock - this.pts[0].t > LIFE && this.clock - this.pts[1].t > LIFE) {
      this.pts = [];
      this.mesh.visible = false;
      return;
    }
    this.mesh.visible = true;

    const pos = this.geo.attributes.position;
    const age = this.geo.attributes.aAge;
    const spd = this.geo.attributes.aSpeed;
    const hlf = this.geo.attributes.aHalf;
    const rn = this.geo.attributes.aRun;
    const tl = this.geo.attributes.aTail;
    const od = this.geo.attributes.aOdo;
    const last = this.pts.length - 1;
    const lastRun = this.odo - this.pts[last].odo;
    for (let i = 0; i < POINTS; i++) {
      const spare = i >= this.pts.length;
      const p = this.pts[Math.min(i, last)];
      // Vertices past the end of the track are stacked on the last point and
      // aged out of the shader's life, so they discard instead of piling into
      // a bright knot at the tail.
      const a = spare ? LIFE + 1 : this.clock - p.t;
      // How far astern of her stem this piece of track is, measured along it.
      //
      // It used to be counted -- the row's number times the length of a piece
      // -- which is right only at the instant a piece is laid. Between pieces
      // her stem runs on and the first piece behind it stays put, so the
      // whole wake was stretched a little more every frame, and then the
      // moment she laid the next piece every row moved one number down and
      // the wake behind her jumped twenty metres back to where it started.
      // Twice a second at speed: the whole wake pulsing and resetting.
      const run = this.odo - p.odo;
      // How near this row is to the end of the track she has actually laid.
      // The last stretch of it is faded out, because a strip that simply stops
      // draws a straight line ruled across the sea -- and it stops in the
      // wrong place as well: a ship working up from rest has a short track
      // whose oldest water is only a few seconds old, so nothing else fades it
      // either. By distance, both ends of it, so it slides rather than steps.
      const fade = spare ? 0
        : Math.min(1, Math.max(0, (lastRun - run) / (STEP_M * 5)))
          * (1 - smooth(TRACK_M * 0.6, TRACK_M, run));
      // Half again as wide as Kelvin's arm out to where her waves die, so the
      // diverging waves are not under the strip's own edge fade; and wide
      // enough past that for the trail, which goes on opening slowly.
      const runS = Math.max(run - this.ahead - this.length, 0);
      const trail = 2.6 * (this.beam * 0.82 + Math.pow(runS, 0.8) * 0.10);
      const half = Math.max(this.beam * 1.7,
        (this.beam * 0.5 + Math.min(run, this.reach) * KELVIN) * 1.55, trail);
      const nx = Math.cos(p.h);
      const nz = -Math.sin(p.h);
      for (let j = 0; j < COLS; j++) {
        const off = half * ((j / (COLS - 1)) * 2 - 1);
        const k = i * COLS + j;
        pos.setXYZ(k, p.x + nx * off, 0, p.z + nz * off);
        age.setX(k, a);
        spd.setX(k, p.v);
        hlf.setX(k, half);
        rn.setX(k, run);
        tl.setX(k, fade);
        od.setX(k, p.odo);
      }
    }
    pos.needsUpdate = true;
    age.needsUpdate = true;
    spd.needsUpdate = true;
    hlf.needsUpdate = true;
    rn.needsUpdate = true;
    tl.needsUpdate = true;
    od.needsUpdate = true;
  }

  /**
   * She is laying no more track: lying stopped, going down, under the water,
   * lifted out of it.
   *
   * What she has already laid is real water and does not go because she has
   * stopped. It goes on ageing exactly as it would behind a ship under way --
   * the white alongside her first, then the foam on the trail, then the pale
   * band -- piece by piece, each at its own age, and the track is let go of
   * once the last of it has died. (It used to be faded out all at once, the
   * whole wake together in a few seconds, and if she got under way before it
   * had gone it came back at full strength.)
   */
  stop(dt = 0) {
    this.clock += dt;
    if (this.pts.length) { this.lay(); return; }
    this.mesh.visible = false;
  }

  setOpacity(v) {
    this.opacity = v;
    this.mat.uniforms.uOpacity.value = v;
  }

  dispose() {
    this.mesh.removeFromParent();
    this.geo.dispose();
    this.mat.dispose();
  }
}

/**
 * The map itself: two patches of sea, and the pass that draws them.
 *
 * Nothing here is added to the scene. The strips live in a scene of this
 * field's own and are drawn straight down into two render targets, once per
 * frame, before the water is drawn. What comes out is handed to the ocean,
 * which is the only thing that ever reads it.
 */
// ------------------------------------------------------- the waves off a splash

// How fast the ring off a splash runs out, in metres a second. The same number
// the simulation rolls ships with (SURGE_SPEED in sim.js), so the hull that is
// thrown about is thrown about as the wave the eye can see reaches her.
export const RING_SPEED = 11;
const RINGS = 96;

const RING_VERT = /* glsl */`
attribute vec4 aRing;   // xy where it went in, z when, w how high the first crest stands
attribute vec4 aShape;  // x crest-to-crest length, y how long it runs, z seed, w foam
varying vec2 vWorld;
varying vec4 vRing;
varying vec4 vShape;
void main() {
  vRing = aRing;
  vShape = aShape;
  vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.0);
  vWorld = w.xz;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`;

const RING_FRAG = /* glsl */`
uniform float uTime;
uniform float uScale;
uniform float uSpeed;
varying vec2 vWorld;
varying vec4 vRing;
varying vec4 vShape;

float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), u.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), u.x), u.y);
}

void main() {
  float age = uTime - vRing.z;
  float life = vShape.y;
  if (age < 0.0 || age > life) discard;
  float lam = vShape.x;
  float seed = vShape.z;
  vec2 d = vWorld - vRing.xy;
  float r = length(d);
  float th = atan(d.y, d.x);
  // Not a circle. Water thrown out of a splash leaves it unevenly -- more of it
  // goes the way the shell was travelling, and the sea it runs across has a
  // swell of its own -- so the ring is lobed and torn round its circumference,
  // differently every time.
  float warp = 1.0 + 0.075 * sin(3.0 * th + seed) + 0.05 * sin(5.0 * th - seed * 1.7)
    + 0.03 * sin(9.0 * th + seed * 3.1) + 0.06 * (noise(d / (lam * 1.6) + seed) - 0.5);
  float rr = r / warp;
  float front = uSpeed * age + lam * 0.6;
  float s = (rr - front) / lam;
  // A leading crest and a train of lower ones behind it, the way a wave group
  // off an impact runs out: steep in front, dying away astern.
  float env = exp(-max(s, 0.0) * max(s, 0.0) * 5.0) * exp(min(s, 0.0) * 0.6);
  float spread = sqrt(lam * 2.5 / (lam * 2.5 + front));
  float fade = 1.0 - smoothstep(life * 0.5, life, age);
  float h = vRing.w * env * cos(6.2832 * s) * spread * fade;
  // And where it went in: the cavity the shell punched closing up again,
  // heaving the water in the middle up and down for a few seconds.
  float core = exp(-(rr * rr) / (lam * lam * 1.4));
  h += vRing.w * 1.2 * core * exp(-age * 0.9) * cos(age * 3.1);
  // No white on the crest: it ran out across the sea as a pale shockwave. But
  // the water that went up comes down again where it went in, and leaves the
  // sea torn white there: no wider than the splash's own foot, ragged, let
  // through the sea's own foam, and gone in a dozen seconds or so. (Once it lay
  // half a minute as a flat pale disc a couple of hundred metres across.)
  float R = (lam - 3.0) * (0.75 + 0.55 * (1.0 - exp(-age * 0.5)));
  float torn = r / max(R, 0.5) + 0.9 * (noise(d / (R * 0.35 + 0.8) + seed) - 0.5) + 0.5 * (noise(d / (R * 0.12 + 0.6) - seed) - 0.5);
  float foam = vShape.w * (1.0 - smoothstep(0.35, 1.05, torn)) * smoothstep(0.0, 0.5, age)
    * exp(-age / (3.0 + 0.16 * R)) * (1.0 - smoothstep(life * 0.7, life, age));
  gl_FragColor = vec4(max(h, 0.0) / uScale, max(-h, 0.0) / uScale, foam * 0.85, foam * 0.25);
}
`;

/**
 * The waves a splash throws, written into the wake map.
 *
 * Not a ring laid on the water: the water itself. Each one lifts and drops the
 * surface in the map the ocean is displaced by, so the crest running out from
 * a near miss is the sea moving -- lit by the sea's own light, carrying the
 * sea's own chop, crossing the swell and the other splashes' rings by adding
 * to them -- and the foam it tears up is foam in the sea, not a decal on it.
 */
export class SplashRings {
  constructor() {
    const geo = new THREE.PlaneGeometry(2, 2);
    geo.rotateX(-Math.PI / 2);
    this.ring = new THREE.InstancedBufferAttribute(new Float32Array(RINGS * 4), 4);
    this.shape = new THREE.InstancedBufferAttribute(new Float32Array(RINGS * 4), 4);
    this.ring.setUsage(THREE.DynamicDrawUsage);
    this.shape.setUsage(THREE.DynamicDrawUsage);
    geo.setAttribute('aRing', this.ring);
    geo.setAttribute('aShape', this.shape);
    this.mat = new THREE.ShaderMaterial({
      vertexShader: RING_VERT,
      fragmentShader: RING_FRAG,
      uniforms: {
        uTime: { value: 0 },
        uScale: { value: WAKE_H },
        uSpeed: { value: RING_SPEED },
      },
      // Added, the same as a wake: where two rings cross the water does both.
      transparent: true,
      blending: THREE.CustomBlending,
      blendSrc: THREE.OneFactor,
      blendDst: THREE.OneFactor,
      blendSrcAlpha: THREE.OneFactor,
      blendDstAlpha: THREE.OneFactor,
      depthTest: false,
      depthWrite: false,
      side: THREE.DoubleSide,
    });
    this.mesh = new THREE.InstancedMesh(geo, this.mat, RINGS);
    this.mesh.frustumCulled = false;
    this.mesh.count = 0;
    this.clock = 0;
    this.live = [];
    this.m = new THREE.Matrix4();
  }

  /**
   * A ring off a splash at (x, z). `height` is how tall the column stood and
   * `radius` how wide its foot was (see splashSize), which is all the size of
   * the wave needs to know; `foam` is how much white water it leaves.
   */
  add(x, z, height, radius, foam = 1) {
    // The crest stands in proportion to the water thrown, and is held under
    // what the map can carry: a metre and a half off an eighteen-inch shell.
    // Low: a ring that stood a metre and a half high ran out across the sea
    // like a shockwave. What a splash sends out is a few low ripples.
    const amp = Math.min(0.45, 0.006 * height + 0.03);
    const lam = 3 + radius * 1.05;
    // It runs until it has gone as far as the simulation says it is felt.
    const reach = 75 * Math.pow(Math.max(0.35, height / 23), 0.91);
    const life = Math.min(30, Math.max(4, reach / RING_SPEED));
    if (this.live.length >= RINGS) this.live.shift();
    // A small splash leaves less white water than a big one, not the same
    // patch smaller.
    const white = foam * Math.min(1, 0.3 + height / 50);
    this.live.push({ x, z, t0: this.clock, amp, lam, life, seed: Math.random() * 100, foam: white });
  }

  update(dt) {
    this.clock += dt;
    this.mat.uniforms.uTime.value = this.clock;
    this.live = this.live.filter((r) => this.clock - r.t0 < r.life);
    const n = this.live.length;
    for (let i = 0; i < n; i++) {
      const r = this.live[i];
      // The quad only has to cover where the water is moving yet.
      const span = RING_SPEED * (this.clock - r.t0) + r.lam * 4;
      this.m.makeScale(span, 1, span).setPosition(r.x, 0, r.z);
      this.mesh.setMatrixAt(i, this.m);
      this.ring.setXYZW(i, r.x, r.z, r.t0, r.amp);
      this.shape.setXYZW(i, r.lam, r.life, r.seed, r.foam);
    }
    this.mesh.count = n;
    this.mesh.instanceMatrix.needsUpdate = true;
    this.ring.needsUpdate = true;
    this.shape.needsUpdate = true;
  }
}

export class WakeField {
  constructor({ size = 1024 } = {}) {
    this.size = size;
    // The fine patch never has fewer than keep a metre to a texel or better.
    this.fineSize = size < 64 ? size : Math.min(2048, Math.max(384, size <= 512 ? size * 1.25 : size));
    // The light presets draw one of the two patches she is in a frame, always.
    this.thrift = size <= 512;
    this.scene = new THREE.Scene();
    this.wakes = new Set();
    // Straight down, orthographic: what is rendered is a plan of the sea.
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.5, 400);
    this.cam.rotation.order = 'YXZ';
    this.cam.rotation.x = -Math.PI / 2;
    this.cascades = [
      { span: NEAR_M, centre: new THREE.Vector2(), rt: null },
      { span: FAR_M, centre: new THREE.Vector2(), rt: null },
    ];
    for (const c of this.cascades) c.rt = this.target(size);
    // The ship being watched has one to herself (see watch), with mip levels,
    // because it is looked at from every distance.
    // And a map of half the size, for when that is all the screen can show of it
    // or all the card can keep up with: it is four times as cheap to draw.
    const half = Math.max(512, Math.round(this.fineSize / 2));
    const full = this.target(this.fineSize, true);
    this.fine = { span: 0, centre: new THREE.Vector2(), rt: full, size: this.fineSize, of: null, full,
      half: half < this.fineSize ? this.target(half, true) : null, halfSize: half };
    this.ms = 16;
    // And the rings the splashes throw, drawn into the same map.
    this.rings = new SplashRings();
    this.scene.add(this.rings.mesh);
  }

  target(size, mips = false) {
    const rt = new THREE.WebGLRenderTarget(size, size, {
      minFilter: mips ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter,
      magFilter: THREE.LinearFilter,
      wrapS: THREE.ClampToEdgeWrapping,
      wrapT: THREE.ClampToEdgeWrapping,
      depthBuffer: false,
      stencilBuffer: false,
      // Eight bits a channel, and deliberately.
      //
      // A float target would carry the height more finely, but half-float
      // colour attachments are not renderable everywhere and adding into one
      // is rarer still -- and where they are not, the whole map comes back
      // blank and there is no wake at all rather than a coarse one. The
      // encoding was chosen to survive this: lift and fall are separate
      // channels so nothing has to be signed, which is what lets the blend add
      // two wakes together, and five metres over two hundred and fifty-five
      // steps is two centimetres of water.
      type: THREE.UnsignedByteType,
    });
    rt.texture.generateMipmaps = mips;
    return rt;
  }

  /**
   * The wake's shader, compiled ahead into the map it is drawn into -- a
   * render target is part of what a shader is -- rather than in the frame
   * the first ship gets under way. A wake of no ship is kept for the battle,
   * because a program no material holds is thrown away.
   */
  warm(renderer, camera = this.cam) {
    if (this.warmed || !renderer) return;
    this.warmed = new Wake({});
    // In the map's own scene for the moment it is compiled, and out again.
    this.scene.add(this.warmed.mesh);
    const prev = renderer.getRenderTarget();
    try {
      renderer.setRenderTarget(this.cascades[0].rt);
      const done = renderer.compileAsync ? renderer.compileAsync(this.scene, camera) : renderer.compile(this.scene, camera);
      done?.catch?.(() => {});
    } catch { /* compiled the first time a wake is drawn instead */ }
    renderer.setRenderTarget(prev);
    this.scene.remove(this.warmed.mesh);
  }

  add(wake) {
    this.wakes.add(wake);
    this.scene.add(wake.mesh);
  }

  remove(wake) {
    this.wakes.delete(wake);
    if (this.fine.of === wake) this.fine.of = null;
    this.scene.remove(wake.mesh);
  }

  /**
   * Draw both patches, centred where the camera is looking.
   *
   * Each is snapped to its own texel grid. Without that the whole map slides
   * by a fraction of a texel every frame and the water shimmers along with it,
   * which is the one artefact of a scheme like this that the eye picks up
   * immediately.
   */
  render(renderer, camera) {
    // Ahead of the eye, not under it. The camera looks at the ship from astern
    // at half a kilometre or more, so a patch centred on the camera has the
    // ship out past its edge -- which is where all the detail is wanted.
    const fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(camera.quaternion);
    const flat = Math.hypot(fwd.x, fwd.z) || 1;
    let camX = camera.position.x + (fwd.x / flat) * NEAR_M * 0.3;
    let camZ = camera.position.z + (fwd.z / flat) * NEAR_M * 0.3;
    // But a ship looked at from further off than that -- through a periscope
    // or a gun sight, two or three kilometres away -- fell in the far patch,
    // at sixteen metres a texel, and the white down her sides ran together
    // into one round blot. The near patch goes out to her instead, with her
    // a few hundred metres in from its near edge so her trail is in it too.
    const focus = this.focus(camera, fwd, camX, camZ);
    if (focus) { camX = focus.x; camZ = focus.z; }
    if (renderer.properties) bakeSeaNoise(renderer);
    const prevTarget = renderer.getRenderTarget();
    // The renderer's clear colour is global state and the sky is drawn with
    // it, so it goes back exactly as it was found.
    const prevClear = renderer.getClearColor(new THREE.Color());
    const prevAlpha = renderer.getClearAlpha();
    renderer.setClearColor(0x000000, 0);
    // The far patch is sixteen metres a texel, and nothing on the sea moves a
    // texel of it in a frame: it is drawn every other frame. Its centre is
    // kept with what was drawn, so the sea always reads it where it was laid.
    this.tick = (this.tick || 0) + 1;
    // The near patch, too, is drawn every other frame while frames are coming
    // quickly (the far one then every fourth): at forty frames a second or
    // better nothing moves half a texel of it between drawings, and the map
    // is a good part of what a frame costs a phone's GPU. Slower than that,
    // a ship would run out from under her own bow wave between drawings, so
    // whichever of the maps she is in is drawn every frame.
    const now = performance.now();
    const quick = this.lastAt != null && now - this.lastAt < 25;
    if (this.lastAt != null) this.ms += (Math.min(now - this.lastAt, 200) - this.ms) * 0.04;
    this.lastAt = now;
    for (const c of this.cascades) {
      if (c.drawn) {
        if (c.span === NEAR_M ? (quick || this.fine.of) && (this.tick & 1) : quick ? (this.tick & 3) !== 2 : (this.tick & 1)) continue;
      }
      c.drawn = true;
      // The far patch stays under the eye: it is what carries the horizon, and
      // biasing it forward would drop the wakes astern of you off its edge.
      this.draw(renderer, c, this.size, c.span === NEAR_M ? camX : camera.position.x, c.span === NEAR_M ? camZ : camera.position.z);
    }
    // And hers: turn about with the near one while frames come quickly, else
    // every frame, and it is the near one that waits (she is not in it).
    const f = this.fine, w = this.watch(camera, fwd);
    if (w !== f.of) { f.of = w; f.drawn = false; }
    if (!w) f.span = 0;
    else if (!f.drawn || !(quick || this.thrift) || (this.tick & 1)) {
      f.drawn = true;
      f.span = Math.min(FINE_M[1], Math.max(FINE_M[0], w.length * 2.5));
      // From a little ahead of her stem back over as much of her track as it holds.
      const p = w.pts[0], back = f.span * 0.40;
      this.fineness(f, w, renderer, camera);
      this.draw(renderer, f, f.size, p.x - Math.sin(p.h) * back, p.z - Math.cos(p.h) * back);
    }
    renderer.setRenderTarget(prevTarget);
    renderer.setClearColor(prevClear, prevAlpha);
  }

  /** Which of the two maps she is drawn in, and not to and fro between them. */
  fineness(f, w, renderer, camera) {
    if (!f.half) return;
    const p = w.pts[0], q = camera.position, tall = renderer.domElement?.height || 1080;
    // How much sea a pixel of the screen is, at the nearest of her track.
    let near = Infinity;
    for (const k of [0, 0.5, 1, 1.5]) near = Math.min(near, Math.hypot(p.x - Math.sin(p.h) * w.length * k - q.x, q.y, p.z - Math.cos(p.h) * w.length * k - q.z));
    const pixel = 2 * near * Math.tan(((camera.fov || 50) * Math.PI) / 360) / tall;
    const need = (f.span / f.halfSize) / Math.max(pixel, 1e-4);
    const was = f.rt === f.full;
    const full = need > (was ? 0.85 : 1.1) && this.ms < (was ? 27 : 21);
    f.rt = full ? f.full : f.half;
    f.size = full ? this.fineSize : f.halfSize;
  }

  /** One patch, snapped to its own texels. */
  draw(renderer, c, size, cx, cz) {
    const texel = c.span / size, half = c.span / 2;
    c.centre.set(Math.round(cx / texel) * texel, Math.round(cz / texel) * texel);
    this.cam.left = -half;
    this.cam.right = half;
    this.cam.top = half;
    this.cam.bottom = -half;
    this.cam.position.set(c.centre.x, 200, c.centre.y);
    this.cam.updateProjectionMatrix();
    this.cam.updateMatrixWorld(true);
    renderer.setRenderTarget(c.rt);
    renderer.render(this.scene, this.cam);
  }

  /**
   * Whose wake is being looked at: the ship under way that is nearest, the ones
   * toward the edge of the view counted as further off than they are and any
   * behind the eye not at all. The one that has the fine patch keeps it till
   * another is well the nearer, or two ships abeam would hand it to and fro.
   */
  watch(camera, fwd) {
    const px = camera.position.x, py = camera.position.y, pz = camera.position.z;
    const zoom = camera.isPerspectiveCamera ? Math.max(1, 50 / camera.fov) : 1;
    let best = null, least = Infinity;
    for (const w of this.wakes) {
      if (!w.mesh.visible || w.pts.length < 3) continue;
      const p = w.pts[0], dx = p.x - Math.sin(p.h) * w.length * 0.8 - px, dz = p.z - Math.cos(p.h) * w.length * 0.8 - pz;
      const d = Math.hypot(dx, py, dz);
      if (d > 2600 * zoom) continue;
      const c = (dx * fwd.x - py * fwd.y + dz * fwd.z) / Math.max(d, 1);
      if (c < 0.1 && d > w.length * 1.6) continue;
      const far = d * (1 + 2.5 * (1 - c)) * (w === this.fine.of ? 0.7 : 1);
      if (far < least) { least = far; best = w; }
    }
    return best;
  }

  /**
   * The ship nearest the middle of the view, if she is out past the near
   * patch where it would be put; where to put it to take her in. Null when
   * the patch already holds what is being looked at -- and any ship close by
   * and in the picture is that, or her wake is. A ship on the horizon behind
   * her, nearer the middle of the view, used to take the patch away, and the
   * one filling the screen lost her wake from that bearing alone.
   */
  focus(camera, fwd, cx, cz) {
    const fov = camera.isPerspectiveCamera ? camera.fov : 60;
    // Half the width of the view, as a cosine, and never under a few degrees.
    const halfW = Math.atan(Math.tan((fov * Math.PI) / 360) * (camera.aspect || 1));
    const cosLim = Math.cos(Math.max(halfW * 0.8, 0.05));
    const px = camera.position.x, py = camera.position.y, pz = camera.position.z;
    const reach = NEAR_M / 2 - 260;
    // The picture out to its corners, for what is close.
    const tanH = Math.tan((fov * Math.PI) / 360);
    const cosIn = 1 / Math.hypot(1, tanH, tanH * (camera.aspect || 1));
    const seen = (x, z) => {
      const dx = x - px, dz = z - pz;
      return dx * fwd.x - py * fwd.y + dz * fwd.z > cosIn * Math.hypot(dx, py, dz);
    };
    // Through a glass it is the ships that count, not the water between.
    const wide = fov > 30;
    let best = null, bestCos = cosLim;
    for (const w of this.wakes) {
      if (!w.mesh.visible || !w.pts.length) continue;
      const p = w.pts[0];
      const mx = p.x - Math.sin(p.h) * w.bowOffset;
      const mz = p.z - Math.cos(p.h) * w.bowOffset;
      // Already well inside the patch: if she is in the picture -- her bow, her
      // middle, her stern or the water she has just been through -- it stays.
      if (Math.abs(mx - cx) < reach - w.length && Math.abs(mz - cz) < reach - w.length) {
        const sx = Math.sin(p.h), cz1 = Math.cos(p.h), half = w.length / 2;
        if (seen(mx, mz) || seen(mx + sx * half, mz + cz1 * half) || seen(mx - sx * half, mz - cz1 * half)) return null;
        if (wide) {
          for (let i = 1; i < w.pts.length && i < 24; i += 2) if (seen(w.pts[i].x, w.pts[i].z)) return null;
        }
        continue;
      }
      const dx = mx - px, dy = -py, dz = mz - pz;
      const d = Math.hypot(dx, dy, dz);
      if (d < 1 || d > FAR_M * 0.45) continue;
      const c = (dx * fwd.x + dy * fwd.y + dz * fwd.z) / d;
      if (c > bestCos) { bestCos = c; best = { x: mx, z: mz, d: Math.hypot(dx, dz) }; }
    }
    if (!best) return null;
    // Pulled back toward the eye, so the patch runs from her out to as near
    // the camera as it will go.
    const pull = Math.min(best.d, NEAR_M / 2 - 420);
    const ux = (best.x - px) / Math.max(best.d, 1), uz = (best.z - pz) / Math.max(best.d, 1);
    return { x: best.x - ux * pull, z: best.z - uz * pull };
  }

  /** Hand the map to the ocean, which is the only thing that reads it. */
  bind(uniforms) {
    if (!uniforms.uWakeNear) return;
    uniforms.uWakeNear.value = this.cascades[0].rt.texture;
    uniforms.uWakeFar.value = this.cascades[1].rt.texture;
    uniforms.uWakeNearAt.value.set(this.cascades[0].centre.x,
      this.cascades[0].centre.y, NEAR_M / 2, 0);
    uniforms.uWakeFarAt.value.set(this.cascades[1].centre.x,
      this.cascades[1].centre.y, FAR_M / 2, 0);
    if (uniforms.uWakeFine) {
      const f = this.fine;
      uniforms.uWakeFine.value = f.rt.texture;
      uniforms.uWakeFineAt.value.set(f.centre.x, f.centre.y, f.span / 2, f.span ? f.span / f.size : 1);
    }
    uniforms.uWakeScale.value = WAKE_H;
    uniforms.uWakeStep.value = NEAR_M / this.size;
  }

  dispose() {
    for (const c of this.cascades) c.rt.dispose();
    this.fine.full.dispose();
    this.fine.half?.dispose();
    this.fine.of = null;
    this.warmed?.dispose();
    this.warmed = null;
    this.wakes.clear();
  }
}

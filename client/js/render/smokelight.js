// Ultra Graphics: smoke lit by the sun.
//
// Smoke drawn on cards is lit, in the ordinary game, by a flat sky colour and
// a little brightening on the tops of the curls, which is right for a phone
// and reads as cut-out paper next to the Ultra sky. Real smoke is a volume
// the sun lights from one side: the billows facing the sun are bright and
// warm, the far side of the column is in its own shadow and takes the blue of
// the sky, and when the sun is behind it the thin edges glow. That is what
// this does, as a multiplier on whatever colour each smoke shader already
// works out -- so its own tuning (oily black, dirty grey, steam) is kept.
//
// Each shader pastes SMOKE_SUN in its header and, under #ifdef ULTRA, calls
//   smokeShade(p, dens, lump, lumpSun)
// with p its point on the card as the eye sees it (-1..1, y up), dens how
// thick the smoke is there, lump its noise there and lumpSun the same noise a
// little way towards the sun on the card (sunOnCard() gives the step). The
// uniforms are one shared set (see UltraFX.smokeU), set every frame.

export const SMOKE_SUN = /* glsl */`
#ifdef ULTRA
uniform vec3 uSunView;     // towards the sun, in the camera's frame
uniform vec3 uSmokeSun;    // the sun's colour on smoke
uniform vec3 uSmokeShadow; // the sky's, in the shadowed side
uniform float uSmokeAmt;   // how much of this there is: less under cloud
vec2 sunOnCard() {
  vec2 s = uSunView.xy;
  float l = length(s);
  return l > 1e-4 ? s / l : vec2(0.0, 1.0);
}
vec3 smokeShade(vec2 p, float dens, float lump, float lumpSun) {
  vec3 s = normalize(uSunView);
  // The card as the near half of a ball, its relief from the noise.
  vec3 nrm = normalize(vec3(p * 0.85, sqrt(max(0.0, 1.0 - min(dot(p, p), 1.0))) + 0.25));
  float wrap = clamp(dot(nrm, s) * 0.6 + 0.42, 0.0, 1.0);
  float relief = clamp(0.5 + (lump - lumpSun) * 4.0, 0.0, 1.0);
  float lit = wrap * (0.5 + 0.5 * relief);
  // Thick smoke shadows itself: less of the sun gets into the far side.
  lit *= 1.0 - 0.45 * clamp(dens, 0.0, 1.0) * (1.0 - wrap);
  // The sun behind it: the thin edges light up.
  float back = pow(clamp(-s.z, 0.0, 1.0), 4.0) * (1.0 - clamp(dens, 0.0, 1.0)) * (1.0 - 0.5 * wrap);
  vec3 shade = mix(uSmokeShadow, uSmokeSun, lit) + uSmokeSun * back * 2.2;
  return mix(vec3(1.0), shade, uSmokeAmt);
}
#endif
`;

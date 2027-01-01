// Nothing smaller than a pixel is drawn.
//
// A ship is built out of a great many pieces -- every mounting, rail, vent and
// boat on her -- and at the ranges a battle is fought over most of them come
// out far smaller than one pixel on the screen. Each was still a draw call and
// all of its triangles, sent to the GPU to produce at most a dot nobody could
// see: in a fleet action more than half of the draw calls and of the triangles
// in a frame went on that. So the renderer's own frustum test is given one
// more question: is the whole of this thing, all of its bounding sphere,
// inside half a pixel? If it is, it is not drawn. Come in close and every
// piece of her is there again, because then it covers pixels.
//
// Only solid, ordinary surfaces are judged. Anything blended or glowing -- a
// muzzle flash on the horizon, a tracer, a fire, smoke -- can light a pixel
// it is smaller than, and a shader that sizes its geometry itself does not
// have a bounding sphere that means anything; those are always drawn.

import * as THREE from '../../../vendor/three.module.js';
import { pickLod, pumpLods } from './lod.js';

const state = { on: false, x: 0, y: 0, z: 0, k: 0, min: 0.5, box: null, casts: null };
const sphere = new THREE.Sphere();
const buffer = new THREE.Vector2();
const base = THREE.Frustum.prototype.intersectsObject;

function judged(object) {
  if (!object.isMesh || object.isInstancedMesh || object.isSkinnedMesh) return false;
  if (object.userData && object.userData.alwaysDraw) return false;
  const m = object.material;
  if (!m || Array.isArray(m)) return false;
  if (m.transparent || m.isShaderMaterial || m.isRawShaderMaterial || m.blending !== THREE.NormalBlending) return false;
  return true;
}

THREE.Frustum.prototype.intersectsObject = function intersectsObject(object) {
  const g = object.geometry;
  if (state.casts !== null && this === state.box && g) return casts(this, object, g);
  if (!state.on || !g || object.boundingSphere !== undefined || !judged(object)) return base.call(this, object);
  // The same sphere the frustum test puts into the world, put there once for
  // both questions rather than once for each -- there are thousands of these a
  // frame in a fleet action -- and the cheaper question asked first, since at
  // the ranges a battle is fought over most of what is in view is under a
  // pixel. What is drawn is what was drawn: it has to pass both.
  if (g.boundingSphere === null) g.computeBoundingSphere();
  sphere.copy(g.boundingSphere).applyMatrix4(object.matrixWorld);
  const dx = sphere.center.x - state.x, dy = sphere.center.y - state.y, dz = sphere.center.z - state.z;
  const d = Math.sqrt(dx * dx + dy * dy + dz * dz) - sphere.radius;
  // Its radius on the screen, in pixels of the drawing buffer.
  if (d > 0 && sphere.radius * state.k < state.min * d) return false;
  if (!this.intersectsSphere(sphere)) return false;
  // In view, and drawn: with a coarser copy of itself if there is one that
  // nobody could tell from it at this range (see lod.js). The renderer reads
  // the geometry off the object straight after this, and it is put back the
  // moment the frame is drawn, so nothing else ever sees the copy.
  if (d > 0) {
    const lod = pickLod(object, g, d, state.k, sphere.radius / (g.boundingSphere.radius || Infinity));
    if (lod !== g) { swapped.push(object, g); object.wholeGeometry = g; object.geometry = lod; }
  }
  return true;
};
const swapped = [];

/** The sun's box (sunshadow.js): what is asked of it is asked below. `rig.texel` is a texel of its map, metres. */
export function castFrustum(frustum, rig) {
  if (frustum) { state.box = frustum; state.casts = rig; } else if (state.casts === rig) { state.box = null; state.casts = null; }
}
// A shadow a texel or two across is a speck that crawls, and is not drawn; and a
// big piece throws its own with the coarsest copy that puts nothing out by half a
// texel (most of one on a small map). The copy is put back with the rest when the frame is done.
function casts(box, object, g) {
  if (object.boundingSphere !== undefined || object.isSkinnedMesh || object.isInstancedMesh) return base.call(box, object);
  const whole = object.wholeGeometry || g;
  if (whole.boundingSphere === null) whole.computeBoundingSphere();
  sphere.copy(whole.boundingSphere).applyMatrix4(object.matrixWorld);
  const texel = state.casts.texel || 0.3;
  if (sphere.radius < texel * state.casts.grade.least || !box.intersectsSphere(sphere)) return false;
  if (!state.on || Array.isArray(object.material)) return true;
  const lod = pickLod(object, whole, 1, state.casts.grade.truth / texel, sphere.radius / (whole.boundingSphere.radius || Infinity));
  if (lod !== g) {
    if (!object.wholeGeometry) { swapped.push(object, whole); object.wholeGeometry = whole; }
    object.geometry = lod;
  }
  return true;
}
/**
 * How many pixels across (in radius) a solid piece has to cover to be drawn.
 * Half a pixel is invisible; potato mode raises it and gives up the specks.
 */
export function setCullPixels(px) { state.min = Number.isFinite(px) && px > 0 ? px : 0.5; }
let lastSwaps = 0;
/** For the console: how many meshes the last frame drew with a coarser copy. */
export function lodSwaps() { return lastSwaps; }

/**
 * Draw `scene` through `camera` with pieces under half a pixel left out. Only
 * this one draw is judged, and the sun's shadow map with it (see `casts`); every
 * other render (the wake map, the targeting panel's picture) sees the frustum
 * test as it always was.
 */
export function renderCulled(renderer, scene, camera, draw = null, height = 0) {
  // `height`: how many pixels high the picture is, when it is not the frame (mirror.js).
  // `draw`, when given, draws the frame in place of renderer.render (Ultra
  // Graphics draws it through its finishing chain; see ultrafx.js).
  const paint = draw || (() => renderer.render(scene, camera));
  const h = height || (renderer.getDrawingBufferSize ? renderer.getDrawingBufferSize(buffer).y : 0);
  if (!camera.isPerspectiveCamera || !(h > 0)) { paint(); return; }
  camera.updateMatrixWorld();
  const p = camera.matrixWorld.elements;
  state.x = p[12]; state.y = p[13]; state.z = p[14];
  state.k = (h / 2) / Math.tan((camera.fov * Math.PI) / 360) * (camera.zoom || 1);
  state.on = true;
  try { paint(); } finally {
    state.on = false;
    for (let i = 0; i < swapped.length; i += 2) { swapped[i].geometry = swapped[i + 1]; swapped[i].wholeGeometry = null; }
    lastSwaps = swapped.length / 2;
    swapped.length = 0;
  }
  // And a few milliseconds on the copies still to be made, behind the frame.
  if (!height) pumpLods();
}

/** For the tests: how a mesh at this distance is judged. */
export function pixelRadius(radius, distance, bufferHeight, fovDeg) {
  return radius * (bufferHeight / 2) / Math.tan((fovDeg * Math.PI) / 360) / Math.max(1e-6, distance);
}

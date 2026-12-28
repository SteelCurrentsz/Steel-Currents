// What a ship's steel and planking are made to look like, on top of their paint.
//
// Patched into the Phong shader itself rather than put on one material, because
// a ship's materials are copied -- for her paint to be marked, for her holes to
// be cut -- and a copy keeps its maps but not a compile hook. Only a surface
// with both a relief and a specular map takes it, which is a ship's steel and
// planking and nothing else in the game.
//
// Three things, for three looks at a picture:
//
//  - Weather. The plating tile laid once more, eight times as broad and drawn
//    out down her side: dirt and rust run down from what stands over them, and
//    no two lengths of her come out alike, so the tile is not seen repeating.
//    Planking (told by its want of shine) is bleached.
//  - The wet. Her side where the sea reaches is dark and shines, with a pale rim
//    of salt over it, by its height over the sea. The rim is ragged.
//  - The sky in her paint. Painted steel is a dielectric, and seen at a grazing
//    angle a dielectric is a mirror: the broad wash of reflected sky along a
//    ship's side is what makes a grey hull read as metal and not as grey card.
//    It is read from the sky's own light (skylight.js), by Schlick's term, as
//    much as her specular colour and map say, so a seam gives none back.
import * as THREE from '../../../vendor/three.module.js';

const ON = 'defined( USE_NORMALMAP ) && defined( USE_SPECULARMAP ) && defined( USE_MAP )';

const WEATHER = /* glsl */`
#if ${ON}
  float skinUp = dot( viewMatrix[ 1 ].xyz, normal );
  float skinY = cameraPosition.y - dot( viewMatrix[ 1 ].xyz, vViewPosition );
  float skinWet = 0.0;
  {
    vec3 run = texture2D( map, vMapUv * vec2( 0.83, 0.118 ) + 0.37 ).rgb;
    float runK = dot( run, vec3( 0.299, 0.587, 0.114 ) ) * 1.25;
    // Teak after a year at sea is a dry silver brown, not the orange of a new floor.
    if ( shininess < 6.0 ) {
      float teak = dot( diffuseColor.rgb, vec3( 0.333 ) );
      diffuseColor.rgb = mix( diffuseColor.rgb, teak * vec3( 1.10, 1.0, 0.86 ), 0.68 );
    }
    float side = 1.0 - smoothstep( 0.35, 0.8, abs( skinUp ) );
    diffuseColor.rgb *= mix( 1.0, clamp( runK, 0.55, 1.18 ), 0.30 + 0.45 * side );
    // Rust where it runs darkest, thin and brown.
    float rust = side * smoothstep( 0.86, 0.60, runK ) * 0.30;
    diffuseColor.rgb = mix( diffuseColor.rgb, diffuseColor.rgb * vec3( 1.25, 0.86, 0.62 ), rust );
    float reach = skinY + ( runK - 1.0 ) * 3.0;
    skinWet = ( 1.0 - smoothstep( 0.5, 2.1, reach ) ) * side;
    float salt = smoothstep( 1.6, 2.3, reach ) * ( 1.0 - smoothstep( 2.4, 4.2, reach ) ) * side;
    diffuseColor.rgb *= 1.0 - 0.42 * skinWet;
    diffuseColor.rgb = mix( diffuseColor.rgb, vec3( dot( diffuseColor.rgb, vec3( 0.333 ) ) + 0.045 ), salt * 0.22 );
  }
#endif
`;

const SHEEN = /* glsl */`
#if ${ON}
{
  vec3 sheenV = normalize( vViewPosition );
  vec3 sheenR = reflect( - sheenV, normal );
  float sheenF = pow( 1.0 - saturate( dot( normal, sheenV ) ), 5.0 );
  vec3 sheenSky = vec3( 0.0 );
#ifdef ENVMAP_TYPE_CUBE_UV
  sheenSky = textureCubeUV( envMap, envMapRotation * transformDirectionByInverseViewMatrix( sheenR, viewMatrix ), 0.305 ).rgb * envMapIntensity * 2.2;
#elif NUM_HEMI_LIGHTS > 0
  float sheenUp = dot( sheenR, hemisphereLights[ 0 ].direction );
  // The horizon is the brightest part of a sea sky, and a sharp one: the
  // reflection steps from sky to sea across it rather than fading.
  sheenSky = mix( hemisphereLights[ 0 ].groundColor, hemisphereLights[ 0 ].skyColor, smoothstep( - 0.08, 0.12, sheenUp ) );
  sheenSky += hemisphereLights[ 0 ].skyColor * 0.35 * exp( - abs( sheenUp ) * 9.0 );
#endif
  float sheenK = dot( specular, vec3( 0.333 ) ) * 3.2 * specularStrength;
  outgoingLight += sheenSky * ( sheenK * ( 0.05 + 0.95 * sheenF ) * 0.55 + skinWet * ( 0.03 + 0.5 * sheenF ) );
}
#endif
`;

const lib = THREE.ShaderLib && THREE.ShaderLib.phong;
if (lib && !lib.sheen) {
  lib.sheen = true;
  lib.fragmentShader = lib.fragmentShader
    .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n${WEATHER}`)
    .replace('#include <opaque_fragment>', `${SHEEN}\n#include <opaque_fragment>`);
}

// A detonation, worked out as gas.
//
// The game's explosions are film of this: a three-dimensional simulation of
// burning gas, soot and thrown wreckage, run here once, offline, and pictured
// frame by frame. build/prepare-explosions.mjs compiles it, runs each kind of
// blast and packs the pictures into client/js/render/explosionFilm.data.js.
//
//   gcc -O3 -march=native -ffast-math -fopenmp build/explosion-sim.c -o sim -lm
//   ./sim <kind> <N> <frames> <pixels> <seed> <outdir>
//
// kind 0  petrol, oil or cordite going up in the open: several gouts of rich
//         gas thrown out one after another, burning only where they meet the
//         air, rolling over and going to black soot as they climb.
// kind 1  high explosive bursting on something solid: a fan of jets thrown up
//         out of it, each dragging its smoke behind it, slowing in the air and
//         falling back, round a short hard fire.
// kind 2  high explosive bursting in the air: jets every way, a flash of fire
//         and a knot of black smoke that hangs, turns over and spreads.
// kind 3  a fire: oil burning on a deck, six metres across. It is let run
//         until it has settled down, then filmed for LOOP_S seconds and some
//         over, which prepare-explosions.mjs folds back into the beginning.
//         Nothing tells it to flicker: hot gas climbing off a pool rolls the
//         air in under itself about once and a half a second over the root of
//         how wide the pool is, and that is the beat of it.
// kind 4  a gun's charge let go at the muzzle: thirty gouts of burning gas
//         under pressure that blow up together, are alight for an instant and
//         are then one thick bank of pale smoke, rolling over slowly in great
//         soft heads. Nothing solid is thrown out with it.
//
// The gas: velocities on a staggered grid, carried by MacCormack advection,
// made divergence-free by a multigrid pressure solve (but for what the
// burning adds: hot gas takes more room), driven by its own buoyancy, with
// the curl the grid loses put back (vorticity confinement). The grid grows
// with the blast: whenever the smoke nears a wall everything is resampled
// onto a coarser one.
//
// The picture: a march through the smoke from the front, lit separately from
// the right, the left, above and in front, so the game can light it from
// wherever its own sun is. Beside those, how much of the view it covers, the
// light of the fire in it, and how fast it is moving across the frame.
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

typedef float F;
static int NX, NY, NZ;
static size_t NC;
static F H, Y0;               // cell size, height of the grid's floor
static int GROUND, KIND;
// The fire's pool, metres in radius; how rich its vapour is; seconds before it is filmed, and of film.
static F BURN = 3.2f, COOL = 0.9f, PUSH = 5.0f, SOOT = 2.2f, LIFT = 22.0f;
static F POOL = 3.0f, FUEL = 1.0f, WARM = 5.0f, LOOP_S = 5.0f;
// The gun's: how hard the air is stirred, its fine eddies, how light it is, how long its fire lasts.
static F GK = 18.0f, GF = 0.8f, GB = 4.0f, GC = 2.4f, GX_ = 1.8f;
static F *u, *v, *w, *t0, *t1, *t2, *rho, *T, *fuel, *dv, *prs, *rhs;
#define ID(i,j,k) ((size_t)(k)*NY*NX + (size_t)(j)*NX + (i))
#define FORK _Pragma("omp parallel for schedule(static)") for (int k = 0; k < NZ; k++) for (int j = 0; j < NY; j++) for (int i = 0; i < NX; i++)
static F *al(void) { return calloc(NC, sizeof(F)); }
static inline F cl(F x, F a, F b) { return x < a ? a : x > b ? b : x; }
static unsigned long long rs = 1;
static F rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (F)((rs >> 11) * (1.0 / 9007199254740992.0)); }
static F sst(F a, F b, F x) { F q = cl((x - a) / (b - a), 0, 1); return q * q * (3 - 2 * q); }

static inline F samp(const F *q, F x, F y, F z) {   // in index space
  x = cl(x, 0, NX - 1.001f); y = cl(y, 0, NY - 1.001f); z = cl(z, 0, NZ - 1.001f);
  int i = (int)x, j = (int)y, k = (int)z; F a = x - i, b = y - j, c = z - k;
  const F *p = q + ID(i, j, k); size_t sy = NX, sz = (size_t)NX * NY;
  F x0 = p[0] + a * (p[1] - p[0]), x1 = p[sy] + a * (p[sy + 1] - p[sy]);
  F x2 = p[sz] + a * (p[sz + 1] - p[sz]), x3 = p[sz + sy] + a * (p[sz + sy + 1] - p[sz + sy]);
  F y0 = x0 + b * (x1 - x0), y1 = x2 + b * (x3 - x2);
  return y0 + c * (y1 - y0);
}
static inline void ext(const F *q, F x, F y, F z, F *lo, F *hi) {
  x = cl(x, 0, NX - 1.001f); y = cl(y, 0, NY - 1.001f); z = cl(z, 0, NZ - 1.001f);
  const F *p = q + ID((int)x, (int)y, (int)z); size_t sy = NX, sz = (size_t)NX * NY;
  F a = p[0], b = p[0]; const size_t o[7] = {1, sy, sy + 1, sz, sz + 1, sz + sy, sz + sy + 1};
  for (int n = 0; n < 7; n++) { F c = p[o[n]]; if (c < a) a = c; if (c > b) b = c; }
  *lo = a; *hi = b;
}
// velocity at a point given in cell-centre index space
static inline void vel(const F *U, const F *V, const F *W, F x, F y, F z, F *a, F *b, F *c) {
  *a = samp(U, x + 0.5f, y, z); *b = samp(V, x, y + 0.5f, z); *c = samp(W, x, y, z + 0.5f);
}
static F *Us, *Vs, *Ws;       // the velocity the gas is carried by this step
// MacCormack advection of q (sitting ox,oy,oz off the cell centres) into out
static void advect(const F *q, F *out, F *tmp, F dt, F ox, F oy, F oz, int first) {
  F s = dt / H;
  FORK {
    F x = i + ox, y = j + oy, z = k + oz, a, b, c;
    vel(Us, Vs, Ws, x, y, z, &a, &b, &c);
    vel(Us, Vs, Ws, x - 0.5f * s * a, y - 0.5f * s * b, z - 0.5f * s * c, &a, &b, &c);
    tmp[ID(i, j, k)] = samp(q, i - s * a, j - s * b, k - s * c);
  }
  if (first) { memcpy(out, tmp, NC * sizeof(F)); return; }
  FORK {
    F x = i + ox, y = j + oy, z = k + oz, a, b, c, lo, hi;
    vel(Us, Vs, Ws, x, y, z, &a, &b, &c);
    vel(Us, Vs, Ws, x - 0.5f * s * a, y - 0.5f * s * b, z - 0.5f * s * c, &a, &b, &c);
    F bx = i - s * a, by = j - s * b, bz = k - s * c;
    size_t id = ID(i, j, k);
    F back = samp(tmp, i + s * a, j + s * b, k + s * c);
    F r = tmp[id] + 0.5f * (q[id] - back);
    ext(q, bx, by, bz, &lo, &hi);
    // Past what was there to begin with, the correction is an overshoot.
    out[id] = (r < lo || r > hi) ? tmp[id] : r;
  }
}

// ---- pressure: V-cycles, open sides and top, a wall for the ground --------
#define LV 7
static F *mp[LV], *mr[LV], *mt[LV]; static int mx[LV], my[LV], mz[LV], nl;
static void mgInit(void) {
  int a = NX, b = NY, c = NZ; nl = 0;
  while (nl < LV) {
    mx[nl] = a; my[nl] = b; mz[nl] = c; size_t n = (size_t)a * b * c;
    mp[nl] = calloc(n, 4); mr[nl] = calloc(n, 4); mt[nl] = calloc(n, 4); nl++;
    if ((a | b | c) & 1 || a < 8 || b < 8 || c < 8) break;
    a /= 2; b /= 2; c /= 2;
  }
}
static inline F nb(const F *p, int X, int Y, int Z, int i, int j, int k, F *dg) {
  size_t id = (size_t)k * Y * X + (size_t)j * X + i; F s = 0; *dg = 6;
  s += i > 0 ? p[id - 1] : -p[id]; s += i < X - 1 ? p[id + 1] : -p[id];
  if (j > 0) s += p[id - X]; else if (GROUND) s += p[id]; else s -= p[id];
  s += j < Y - 1 ? p[id + X] : -p[id];
  s += k > 0 ? p[id - (size_t)X * Y] : -p[id]; s += k < Z - 1 ? p[id + (size_t)X * Y] : -p[id];
  return s;
}
static void smooth(int l, int it) {
  int X = mx[l], Y = my[l], Z = mz[l]; F *p = mp[l], *r = mr[l];
  for (int n = 0; n < it; n++) for (int c = 0; c < 2; c++)
#pragma omp parallel for schedule(static)
    for (int k = 0; k < Z; k++) for (int j = 0; j < Y; j++) for (int i = (j + k + c) & 1; i < X; i += 2) {
      F dg, s = nb(p, X, Y, Z, i, j, k, &dg); size_t id = (size_t)k * Y * X + (size_t)j * X + i;
      // the walls' own terms came in as +-p: relaxing with them lagged is stable
      p[id] += 0.95f * ((s - r[id]) / dg - p[id]);
    }
}
static void vcyc(int l) {
  if (l == nl - 1) { smooth(l, 40); return; }
  smooth(l, 3);
  int X = mx[l], Y = my[l], Z = mz[l], A = mx[l + 1], B = my[l + 1], C = mz[l + 1];
  F *p = mp[l], *r = mr[l], *t = mt[l], *R = mr[l + 1], *P = mp[l + 1];
#pragma omp parallel for
  for (int k = 0; k < Z; k++) for (int j = 0; j < Y; j++) for (int i = 0; i < X; i++) {
    F dg, s = nb(p, X, Y, Z, i, j, k, &dg); size_t id = (size_t)k * Y * X + (size_t)j * X + i;
    t[id] = r[id] - (s - 6 * p[id]);
  }
#pragma omp parallel for
  for (int k = 0; k < C; k++) for (int j = 0; j < B; j++) for (int i = 0; i < A; i++) {
    F s = 0; for (int c = 0; c < 8; c++) s += t[(size_t)(2 * k + (c >> 2)) * Y * X + (size_t)(2 * j + ((c >> 1) & 1)) * X + 2 * i + (c & 1)];
    size_t id = (size_t)k * B * A + (size_t)j * A + i; R[id] = s * 0.5f; P[id] = 0;
  }
  vcyc(l + 1);
#pragma omp parallel for
  for (int k = 0; k < Z; k++) for (int j = 0; j < Y; j++) for (int i = 0; i < X; i++)
    p[(size_t)k * Y * X + (size_t)j * X + i] += P[(size_t)(k / 2) * B * A + (size_t)(j / 2) * A + i / 2];
  smooth(l, 3);
}
static void project(int cyc) {
  F *r = mr[0], *p = mp[0];
  FORK {
    size_t id = ID(i, j, k);
    F ur = i < NX - 1 ? u[id + 1] : u[id], vr = j < NY - 1 ? v[id + NX] : v[id], wr = k < NZ - 1 ? w[id + (size_t)NX * NY] : w[id];
    F vl = (j == 0 && GROUND) ? 0 : v[id];
    r[id] = (ur - u[id] + vr - vl + wr - w[id]) - dv[id] * H;
  }
  for (int n = 0; n < cyc; n++) vcyc(0);
  FORK {
    size_t id = ID(i, j, k); F c = p[id];
    u[id] -= c - (i > 0 ? p[id - 1] : -c);
    if (j == 0) v[id] = GROUND ? 0 : v[id] - 2 * c; else v[id] -= c - p[id - NX];
    w[id] -= c - (k > 0 ? p[id - (size_t)NX * NY] : -c);
  }
}

// ---- noise ---------------------------------------------------------------
static F h3(int x, int y, int z, int s) {
  unsigned n = x * 374761393u + y * 668265263u + z * 2147483647u + s * 1274126177u; n = (n ^ (n >> 13)) * 1274126177u; n ^= n >> 16; return (n & 0xffffff) / (F)0xffffff;
}
static F vn(F x, F y, F z, int s) {
  int i = floorf(x), j = floorf(y), k = floorf(z); F a = x - i, b = y - j, c = z - k;
  a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b); c = c * c * (3 - 2 * c); F r = 0;
  for (int n = 0; n < 8; n++) r += ((n & 1) ? a : 1 - a) * ((n & 2) ? b : 1 - b) * ((n & 4) ? c : 1 - c) * h3(i + (n & 1), j + ((n >> 1) & 1), k + (n >> 2), s);
  return r;
}
static F fbm(F x, F y, F z, int s) { F r = 0, a = 0.5; for (int o = 0; o < 4; o++) { r += a * vn(x, y, z, s + o); x *= 2.03f; y *= 2.03f; z *= 2.03f; a *= 0.5; } return r / 0.9375f; }

// A block of swirling air, repeating every TB cells: the eddies too small and
// too many to come out of the grid by themselves.
#define TB 64
static F *tb[3];
static void eddies(void) {
  F *q[3]; for (int c = 0; c < 3; c++) { q[c] = calloc(TB * TB * TB, 4); tb[c] = calloc(TB * TB * TB, 4); }
  for (int c = 0; c < 3; c++) for (int o = 0; o < 2; o++) { int n = o ? 16 : 7; F am = o ? 0.35f : 1;
    for (int k = 0; k < TB; k++) for (int j = 0; j < TB; j++) for (int i = 0; i < TB; i++) {
      F x = (F)i / TB * n, y = (F)j / TB * n, z = (F)k / TB * n; int a = x, b = y, d = z; F fa = x - a, fb = y - b, fd = z - d, s = 0;
      fa = fa * fa * fa * (fa * (fa * 6 - 15) + 10); fb = fb * fb * fb * (fb * (fb * 6 - 15) + 10); fd = fd * fd * fd * (fd * (fd * 6 - 15) + 10);
      for (int m = 0; m < 8; m++) s += ((m & 1) ? fa : 1 - fa) * ((m & 2) ? fb : 1 - fb) * ((m & 4) ? fd : 1 - fd) * h3((a + (m & 1)) % n, (b + ((m >> 1) & 1)) % n, (d + (m >> 2)) % n, 31 * c + 7 * o);
      q[c][(k * TB + j) * TB + i] += am * s; } }
#define Q(c, i, j, k) q[c][((((k) + TB) % TB) * TB + ((j) + TB) % TB) * TB + ((i) + TB) % TB]
  F m = 0; for (int k = 0; k < TB; k++) for (int j = 0; j < TB; j++) for (int i = 0; i < TB; i++) { size_t id = (k * TB + j) * TB + i;
    tb[0][id] = (Q(2, i, j + 1, k) - Q(2, i, j - 1, k)) - (Q(1, i, j, k + 1) - Q(1, i, j, k - 1));
    tb[1][id] = (Q(0, i, j, k + 1) - Q(0, i, j, k - 1)) - (Q(2, i + 1, j, k) - Q(2, i - 1, j, k));
    tb[2][id] = (Q(1, i + 1, j, k) - Q(1, i - 1, j, k)) - (Q(0, i, j + 1, k) - Q(0, i, j - 1, k));
    m += tb[0][id] * tb[0][id]; }
  m = 1 / sqrtf(m / (TB * TB * TB)); for (int c = 0; c < 3; c++) for (int n = 0; n < TB * TB * TB; n++) tb[c][n] *= m;
}
static inline void eddy(F x, F y, F z, F *a) {
  x -= floorf(x); y -= floorf(y); z -= floorf(z); x *= TB; y *= TB; z *= TB; int i = x, j = y, k = z; F fa = x - i, fb = y - j, fc = z - k; a[0] = a[1] = a[2] = 0;
  for (int n = 0; n < 8; n++) { F q = ((n & 1) ? fa : 1 - fa) * ((n & 2) ? fb : 1 - fb) * ((n & 4) ? fc : 1 - fc); size_t id = (((k + (n >> 2)) % TB) * TB + (j + ((n >> 1) & 1)) % TB) * TB + (i + (n & 1)) % TB;
    a[0] += q * tb[0][id]; a[1] += q * tb[1][id]; a[2] += q * tb[2][id]; }
}

// ---- what goes off -------------------------------------------------------
typedef struct { F x, y, z, r, t, dur, grow, heat, vx, vy, vz; int s; } Gout;
#define MAXJ 1600
static Gout gout[40]; static int ng;
typedef struct { F x, y, z, vx, vy, vz, drag, m, r, life, hot; } Jet;
static Jet *jet; static int nj; static F life00[MAXJ];
// A tongue thrown out along (dx, dy, dz): not one body but a swarm of them, the
// lightest thrown furthest, so it runs out to a ragged point, and the slow
// heavy stuff of it close in to the root.
static void tongue(int n, F dx, F dy, F dz, F reach, F drag, F fat, F life, F hot, F m) {
  for (int q = 0; q < n && nj < MAXJ; q++) {
    F a = (q + rnd()) / n, out = 0.22f + 0.78f * a, wide = (0.05f + 0.16f * rnd()) * (1.1f - 0.45f * a), th = rnd() * 6.283f, sp = rnd() * wide;
    F x = dx + sp * cosf(th), y = dy + sp * sinf(th), z = dz + sp * sinf(th + 1.7f), l = sqrtf(x * x + y * y + z * z), dr = drag * (0.75f + 0.6f * rnd()), s = reach * out * dr / l;
    jet[nj++] = (Jet){ 0.5f * dx, GROUND ? 0.35f : 0.5f * dy, 0.5f * dz, s * x, s * y, s * z, dr, m * (1.25f - 0.7f * a), fat * (1.3f - 0.85f * a) * (0.65f + 0.6f * rnd()), life * (0.45f + 0.9f * rnd()), hot * (0.4f + 0.9f * rnd()) };
  }
}
static void setup(void) {
  jet = calloc(MAXJ, sizeof(Jet)); nj = 0;
  if (KIND == 0) {
    ng = 26;
    for (int n = 0; n < ng; n++) {
      F th = rnd() * 6.283f, el = (rnd() - 0.25f) * 1.2f, d = n ? 0.6f + 4.0f * sqrtf(rnd()) : 0;
      F up = 3 + 22 * rnd(), out = n ? 5 + 20 * rnd() : 0;
      gout[n] = (Gout){ d * cosf(th) * cosf(el), d * sinf(el) * 0.9f, d * sinf(th) * cosf(el),
        n < 4 ? 1.2f + 0.5f * rnd() : 0.4f + 0.75f * rnd(), n ? 0.34f * rnd() * rnd() + 0.006f * n : 0, 0.10f + 0.08f * rnd(), 13 + 9 * rnd(), 0.95f,
        out * cosf(th), up, out * sinf(th), 100 + n * 7 };
    }
    for (int n = 0; n < 15; n++) {
      F th = rnd() * 6.283f, sy = rnd() * 1.4f - 0.4f, c = sqrtf(fmaxf(0.05f, 1 - sy * sy));
      tongue(16, c * cosf(th), sy, c * sinf(th), 8 + 9 * rnd() * rnd(), 3.2f, 0.42f, 1.0f, 0.85f, 1.0f);
    }
    for (int n = 0; n < 70; n++) { F th = rnd() * 6.283f, sy = rnd() * 1.4f - 0.4f, c = sqrtf(fmaxf(0.05f, 1 - sy * sy)); tongue(2, c * cosf(th), sy, c * sinf(th), 4 + 12 * rnd(), 3.4f, 0.22f, 0.9f, 0.7f, 0.7f); }
  } else if (KIND == 1) {
    ng = 15;
    for (int n = 0; n < ng; n++) {
      F th = rnd() * 6.283f, d = n ? 0.4f + 1.5f * sqrtf(rnd()) : 0;
      gout[n] = (Gout){ d * cosf(th), 0.4f + 1.5f * rnd(), d * sinf(th), n < 3 ? 1.0f + 0.3f * rnd() : 0.45f + 0.6f * rnd(), 0.012f * n * rnd(), 0.05f + 0.05f * rnd(), 20 + 12 * rnd(), 0.95f,
        (3 + 8 * rnd()) * cosf(th), 10 + 42 * rnd() * rnd(), (3 + 8 * rnd()) * sinf(th), 200 + n * 7 };
    }
    F lean = rnd() * 6.283f, lx = 0.12f * cosf(lean), lz = 0.12f * sinf(lean);
    for (int n = 0; n < 30; n++) {
      F th = (n + rnd() * 1.6f) / 30 * 6.283f * 7, el = 0.50f + 1.02f * powf(rnd(), 0.9f), c = cosf(el);
      tongue(26, c * cosf(th) + lx, sinf(el), c * sinf(th) + lz, 10 + 19 * rnd() * rnd() + 8 * sinf(el) * rnd(), 1.9f, 0.62f, 1.7f, 0.6f, 1.5f);
    }
    for (int n = 0; n < 170; n++) { F th = rnd() * 6.283f, el = 0.06f + 1.4f * rnd() * rnd(), c = cosf(el); tongue(3, c * cosf(th) + lx, sinf(el), c * sinf(th) + lz, 3 + 13 * rnd(), 2.8f, 0.36f, 1.1f, 0.4f, 0.9f); }
  } else if (KIND == 4) {
    ng = 30;
    for (int n = 0; n < ng; n++) {
      F th = rnd() * 6.283f, el = rnd() * 2 - 1, c = sqrtf(1 - el * el), d = n ? 0.6f + 2.2f * sqrtf(rnd()) : 0, out = 4 + 16 * rnd();
      gout[n] = (Gout){ d * c * cosf(th), d * el * 0.85f, d * c * sinf(th), n < 4 ? 1.2f + 0.4f * rnd() : 0.35f + 0.65f * rnd(), 0.006f * rnd() * n, 0.08f + 0.05f * rnd(), 13 + 9 * rnd(), 1.0f,
        out * c * cosf(th), out * el * 0.85f, out * c * sinf(th), 500 + n * 7 };
    }
  } else {
    ng = 18;
    for (int n = 0; n < ng; n++) {
      F th = rnd() * 6.283f, d = n ? 0.5f + 2.0f * sqrtf(rnd()) : 0, el = rnd() * 2 - 1;
      gout[n] = (Gout){ d * cosf(th), d * el, d * sinf(th), n < 3 ? 0.9f + 0.3f * rnd() : 0.4f + 0.55f * rnd(), 0.006f * rnd() * n, 0.07f, 18 + 12 * rnd(), 0.9f, d * 7 * cosf(th), d * el * 7, d * 7 * sinf(th), 300 + n * 7 };
    }
    for (int n = 0; n < 26; n++) { F th = rnd() * 6.283f, sy = rnd() * 2 - 1, c = sqrtf(1 - sy * sy); tongue(18, c * cosf(th), sy, c * sinf(th), 5 + 6 * rnd() * rnd(), 5.0f, 0.5f, 0.6f, 0.5f, 1.3f); }
    for (int n = 0; n < 120; n++) { F th = rnd() * 6.283f, sy = rnd() * 2 - 1, c = sqrtf(1 - sy * sy); tongue(2, c * cosf(th), sy, c * sinf(th), 2 + 7 * rnd(), 5.0f, 0.26f, 0.6f, 0.4f, 0.8f); }
  }
}
typedef struct { F x, y, z, r, amt, hot, b, vx, vy, vz; } Dab;
static Dab *pt; static int npt, cap;
static void sources(F t, F dt) {
  npt = 0;
  memset(dv, 0, NC * 4);
  if (KIND == 3) {
    // Vapour coming off burning oil: slowly, in patches that wander over it.
#pragma omp parallel for
    for (int k = 0; k < NZ; k++) for (int i = 0; i < NX; i++) {
      F x = (i + 0.5f - NX * 0.5f) * H, z = (k + 0.5f - NZ * 0.5f) * H, r = sqrtf(x * x + z * z);
      if (r > POOL * 1.5f) continue;
      F edge = POOL * (0.62f + 0.75f * fbm(x * 0.45f + 7, z * 0.45f + 7, t * 0.35f, 400));
      F in = 1 - sst(edge * 0.8f, edge, r), n = fbm(x * 0.8f, z * 0.8f, t * 0.9f + 3, 410);
      in *= 0.25f + 0.95f * sst(0.36f, 0.60f, n);
      if (in < 0.02f) continue;
      int top = 0.45f / H + 1;
      for (int j = 0; j < top; j++) {
        size_t id = ID(i, j, k);
        fuel[id] = fmaxf(fuel[id], in * FUEL);
        T[id] = fmaxf(T[id], in * 0.55f);
        rho[id] = fmaxf(rho[id], in * 0.10f);
        v[id] += cl(dt * 12, 0, 1) * (in * 1.6f - v[id]);
      }
    }
    return;
  }
  for (int n = 0; n < ng; n++) {
    Gout *g = &gout[n]; if (t + dt < g->t || t > g->t + g->dur) continue;
    // Gas under pressure: it pushes everything out from it, unevenly, for as
    // long as the pressure lasts, and carries fuel and fire out with it.
    F a = (t - g->t) / g->dur; if (a < 0) a = 0;
    F x = g->x + g->vx * a * g->dur, y = g->y + g->vy * a * g->dur, z = g->z + g->vz * a * g->dur, r = g->r * (1 + 0.7f * a);
    int R = r * 1.6f / H + 2, ci = x / H + NX * 0.5f, cj = (y - Y0) / H, ck = z / H + NZ * 0.5f;
#pragma omp parallel for
    for (int k = ck - R; k <= ck + R; k++) for (int j = cj - R; j <= cj + R; j++) for (int i = ci - R; i <= ci + R; i++) {
      if (i < 1 || j < 0 || k < 1 || i >= NX - 1 || j >= NY - 1 || k >= NZ - 1) continue;
      F px = (i + 0.5f - NX * 0.5f) * H - x, py = Y0 + (j + 0.5f) * H - y, pz = (k + 0.5f - NZ * 0.5f) * H - z;
      F d = sqrtf(px * px + py * py + pz * pz) + 1e-4f, q = 0.75f / d;
      F nn = fbm(px * q * 2.6f + 9, py * q * 2.6f + 9, pz * q * 2.6f + 9, g->s), n2 = fbm(px * 1.1f, py * 1.1f, pz * 1.1f, g->s + 50);
      F rr = r * (0.25f + 1.55f * nn);
      F in = 1 - sst(rr * 0.6f, rr, d); if (in <= 0) continue;
      size_t id = ID(i, j, k);
      dv[id] += in * g->grow * (0.35f + 1.3f * n2) * (1 - 0.6f * a);
      F add = in;
      fuel[id] = fmaxf(fuel[id], add * (KIND == 0 ? 1.0f : KIND == 4 ? 0.8f : 0.55f));
      F n3 = fbm(px * 2.6f + 40, py * 2.6f, pz * 2.6f, g->s + 90);
      T[id] = fmaxf(T[id], add * g->heat * (0.30f + 0.85f * sst(0.34f, 0.62f, n3)));
      rho[id] = fmaxf(rho[id], add * (KIND == 0 ? 0.5f : 1.3f) * (0.4f + 1.4f * (1 - sst(0.34f, 0.62f, n3)) + n2));
      F bl = in * cl(dt * 40, 0, 1);
      u[id] += bl * (g->vx - u[id]); v[id] += bl * (g->vy - v[id]); w[id] += bl * (g->vz - w[id]);
    }
  }
  if (!life00[0]) for (int n = 0; n < nj; n++) life00[n] = jet[n].life;
  // The jets: wreckage, dirt and burning lumps, each a body flying through
  // the air, dragging air and smoke along behind it.
  for (int n = 0; n < nj; n++) {
    Jet *p = &jet[n]; if (p->life <= 0) continue;
    F sp = sqrtf(p->vx * p->vx + p->vy * p->vy + p->vz * p->vz); int sub = 1 + sp * dt / (0.7f * fmaxf(p->r, H));
    F life0 = p->life;
    for (int s = 0; s < sub; s++) {
      F d = dt / sub; p->x += p->vx * d; p->y += p->vy * d; p->z += p->vz * d;
      F e = expf(-p->drag * d); p->vx *= e; p->vz *= e; p->vy = p->vy * e - 9.81f * d; p->life -= d;
      if (GROUND && p->y < 0.1f) { p->life = 0; break; }
      p->vx += sp * 2.2f * d * (vn(p->life * 7, n * 1.7f, 3, 9) - 0.5f) * 2; p->vz += sp * 2.2f * d * (vn(p->life * 7, n * 1.7f, 30, 9) - 0.5f) * 2;
      F lump = 0.15f + 1.5f * sst(0.32f, 0.72f, vn(p->life * 11, n * 3.1f, 60, 5));
      F r = fmaxf(p->r * (0.6f + 1.1f * (1 - p->life / life00[n])) * (0.7f + 0.4f * lump), 1.1f * H), sh = cl(p->life / (0.5f * life0 + 0.01f), 0, 1);
      if (npt >= cap) { cap = cap ? cap * 2 : 65536; pt = realloc(pt, cap * sizeof(Dab)); }
      pt[npt++] = (Dab){ p->x, p->y, p->z, r, lump * p->m * sh * cl(d * sp * 0.9f / r, 0, 1) * (p->r / r) * (p->r / r) * 1.7f, p->hot, cl(d * 14 * p->m, 0, 0.5f), p->vx * 0.55f, p->vy * 0.55f, p->vz * 0.55f };
    }
  }
  // Each slab of the grid takes its own share of every dab, in order.
  F hotk = expf(-t * 2.2f);
#pragma omp parallel
  {
    int id_ = omp_get_thread_num(), nt = omp_get_num_threads(), k0_ = NZ * id_ / nt, k1_ = NZ * (id_ + 1) / nt;
    for (int n = 0; n < npt; n++) {
      Dab *p = &pt[n]; F r = p->r;
      int R = r / H + 1, ci = p->x / H + NX * 0.5f, cj = (p->y - Y0) / H, ck = p->z / H + NZ * 0.5f;
      for (int k = ck - R < k0_ ? k0_ : ck - R; k <= ck + R && k < k1_; k++) for (int j = cj - R; j <= cj + R; j++) for (int i = ci - R; i <= ci + R; i++) {
        if (i < 1 || j < 0 || k < 1 || i >= NX - 1 || j >= NY - 1 || k >= NZ - 1) continue;
        F px = (i + 0.5f - NX * 0.5f) * H - p->x, py = Y0 + (j + 0.5f) * H - p->y, pz = (k + 0.5f - NZ * 0.5f) * H - p->z;
        F d2 = (px * px + py * py + pz * pz) / (r * r); if (d2 > 1) continue;
        F k0 = (1 - d2) * (1 - d2); size_t id = ID(i, j, k);
        size_t e_ = ((k & 63) * TB + (j & 63)) * TB + (i & 63); rho[id] += k0 * p->amt * cl(0.9f + 0.9f * tb[0][e_], 0, 3); if (rho[id] > 4) rho[id] = 4;
        T[id] = fmaxf(T[id], k0 * p->hot * hotk);
        if (KIND == 0) fuel[id] = fmaxf(fuel[id], k0 * 0.5f * hotk);
        F b = k0 * p->b;
        u[id] += b * (p->vx - u[id]); v[id] += b * (p->vy - v[id]); w[id] += b * (p->vz - w[id]);
      }
    }
  }
}

// The ripple two cells long that a grid makes for itself, taken off without
// touching anything longer.
static void unripple(F *q, F c) {
  F *l = t0; size_t Y = NX, Z = (size_t)NX * NY;
  FORK {
    size_t id = ID(i, j, k);
    l[id] = (i && j && k && i < NX - 1 && j < NY - 1 && k < NZ - 1) ? q[id + 1] + q[id - 1] + q[id + Y] + q[id - Y] + q[id + Z] + q[id - Z] - 6 * q[id] : 0;
  }
  FORK {
    size_t id = ID(i, j, k); if (!(i && j && k && i < NX - 1 && j < NY - 1 && k < NZ - 1)) continue;
    q[id] -= c * (l[id + 1] + l[id - 1] + l[id + Y] + l[id - Y] + l[id + Z] + l[id - Z] - 6 * l[id]);
  }
}
static void step(F t, F dt) {
  sources(t, dt);
  F burnK = KIND == 0 ? 2.3f : KIND == 3 ? BURN : 6.0f, cool = KIND == 0 ? 0.42f : KIND == 4 ? GC : KIND == 1 ? 1.6f : KIND == 3 ? COOL : 1.8f;
  F KICK = (KIND == 0 ? 15 : KIND == 1 ? 12 : 9) * (0.35f + 2.6f * expf(-t * (KIND == 0 ? 1.1f : 1.8f))), conf = 0.55f, buo = KIND == 2 ? 7 : KIND == 3 ? LIFT : 26;
  if (KIND == 3) KICK = PUSH;
  if (KIND == 4) { KICK = GK * (0.3f + 2.2f * expf(-t * 1.6f)); buo = GB; }
  F *cx = t0, *cy = t1, *cz = t2;
  FORK {
    size_t id = ID(i, j, k); F f = fuel[id];
    if (f > 1e-3f) {
      // Rich gas has no air in it to burn with: it burns where it has mixed.
      F b = burnK * f * (0.10f + 1.0f * (1 - cl(f, 0, 1))) * cl(T[id] * 4, 0, 1) * dt; if (b > f) b = f;
      fuel[id] = f - b; T[id] = fminf(1.25f, T[id] + b * 2.1f); rho[id] += b * (KIND == 0 ? 2.6f : KIND == 3 ? SOOT : 1.7f); dv[id] += b / dt * (KIND == 0 ? 1.4f : 0.8f);
    }
    F q = T[id]; q -= dt * cool * (0.16f * q + 1.5f * q * q * q); T[id] = q > 0 ? q : 0;
    // curl, at the cell's middle
    if (i > 0 && j > 0 && k > 0 && i < NX - 1 && j < NY - 1 && k < NZ - 1) {
      size_t X = 1, Y = NX, Z = (size_t)NX * NY; F q2 = 0.25f / H;
      cx[id] = q2 * ((w[id + Y] + w[id + Y + Z] - w[id - Y] - w[id - Y + Z]) - (v[id + Z] + v[id + Z + Y] - v[id - Z] - v[id - Z + Y]));
      cy[id] = q2 * ((u[id + Z] + u[id + Z + X] - u[id - Z] - u[id - Z + X]) - (w[id + X] + w[id + X + Z] - w[id - X] - w[id - X + Z]));
      cz[id] = q2 * ((v[id + X] + v[id + X + Y] - v[id - X] - v[id - X + Y]) - (u[id + Y] + u[id + Y + X] - u[id - Y] - u[id - Y + X]));
    } else cx[id] = cy[id] = cz[id] = 0;
  }
  F *mag = prs;
  FORK { size_t id = ID(i, j, k); mag[id] = sqrtf(cx[id] * cx[id] + cy[id] * cy[id] + cz[id] * cz[id]); }
  static F *fx, *fy, *fz; if (!fx) { fx = al(); fy = al(); fz = al(); }
  FORK {
    size_t id = ID(i, j, k), Y = NX, Z = (size_t)NX * NY; F a = 0, b = 0, c = 0;
    if (i > 0 && j > 0 && k > 0 && i < NX - 1 && j < NY - 1 && k < NZ - 1) {
      F gx = mag[id + 1] - mag[id - 1], gy = mag[id + Y] - mag[id - Y], gz = mag[id + Z] - mag[id - Z], l = sqrtf(gx * gx + gy * gy + gz * gz) + 1e-3f;
      gx /= l; gy /= l; gz /= l; F e = conf * H * cl(rho[id] + T[id] * 2, 0, 1);
      a = e * (gy * cz[id] - gz * cy[id]); b = e * (gz * cx[id] - gx * cz[id]); c = e * (gx * cy[id] - gy * cx[id]);
    }
    // Hot gas is light; soot and dirt have weight.
    b += buo * T[id] / (0.45f + T[id]) - (KIND == 1 ? 1.1f : 0.25f) * fminf(rho[id], 2);
    F act = cl(rho[id] * 1.5f + T[id] * 2, 0, 1);
    if (act > 0.02f) {
      F e1[3], e2[3], x = i * H, y = Y0 + j * H, z = k * H, L1 = 0.42f * NX * H, L2 = L1 * 0.36f, k1 = KICK * act, k2 = k1 * 1.1f; F e3[3], L3 = L1 * 0.15f, k3 = k1 * (KIND == 4 ? GF : 1.4f + (KIND == 3 ? 0 : 5.0f * expf(-t * 5)));
      eddy(x / L1 + t * 0.13f, y / L1 - t * 0.21f, z / L1, e1); eddy(x / L2 + t * 0.2f, y / L2, z / L2 + t * 0.31f, e2); eddy(x / L3, y / L3 + t * 0.7f, z / L3, e3);
      a += k1 * e1[0] + k2 * e2[0] + k3 * e3[0]; b += k1 * e1[1] + k2 * e2[1] + k3 * e3[1]; c += k1 * e1[2] + k2 * e2[2] + k3 * e3[2];
    }
    fx[id] = a; fy[id] = b; fz[id] = c;
  }
  FORK {
    size_t id = ID(i, j, k), Y = NX, Z = (size_t)NX * NY;
    if (i > 0) u[id] += dt * 0.5f * (fx[id] + fx[id - 1]);
    if (j > 0) v[id] += dt * 0.5f * (fy[id] + fy[id - Y]);
    if (k > 0) w[id] += dt * 0.5f * (fz[id] + fz[id - Z]);
  }
  project(t < 0.5f ? 4 : 3);
  memcpy(Us, u, NC * 4); memcpy(Vs, v, NC * 4); memcpy(Ws, w, NC * 4);
  F *tmp = t0, *o;
#define ADV(q, X, Y, Z) advect(q, t1, tmp, dt, X, Y, Z, 0); o = q; q = t1; t1 = o;
  ADV(u, -0.5f, 0, 0) ADV(v, 0, -0.5f, 0) ADV(w, 0, 0, -0.5f)
  ADV(rho, 0, 0, 0) ADV(T, 0, 0, 0) ADV(fuel, 0, 0, 0)
  unripple(u, 0.004f); unripple(v, 0.004f); unripple(w, 0.004f); unripple(T, 0.003f); unripple(rho, 0.0015f);
  FORK { size_t id = ID(i, j, k); if (T[id] < 0) T[id] = 0; if (rho[id] < 0) rho[id] = 0; }
  // A fire goes on for ever in a box that does not: its smoke is let out near the walls.
  if (KIND == 3) FORK {
    int m = i < NX - 1 - i ? i : NX - 1 - i, q = k < NZ - 1 - k ? k : NZ - 1 - k, y = NY - 1 - j; if (q < m) m = q;
    F e = fmaxf(1 - m / (0.10f * NX), 0.7f * (1 - y / (0.08f * NY))); if (e <= 0) continue;
    size_t id = ID(i, j, k); F d = 1 - cl(dt * 9 * e, 0, 0.9f); rho[id] *= d; T[id] *= d; fuel[id] *= d;
  }
}

// Everything onto a grid of cell H2 with its floor at Y2.
static void regrid(F H2, F Y2) {
  F *f[6] = {u, v, w, rho, T, fuel}, off[6][3] = {{0, .5, .5}, {.5, 0, .5}, {.5, .5, 0}, {.5, .5, .5}, {.5, .5, .5}, {.5, .5, .5}};
  for (int n = 0; n < 6; n++) {
    F *q = f[n], ox = off[n][0], oy = off[n][1], oz = off[n][2];
    FORK {
      F x = ((i + ox - NX * 0.5f) * H2) / H + NX * 0.5f - ox, y = (Y2 + (j + oy) * H2 - Y0) / H - oy, z = ((k + oz - NZ * 0.5f) * H2) / H + NZ * 0.5f - oz;
      F s = samp(q, x, y, z);
      if (x < 0 || z < 0 || x > NX - 1 || z > NZ - 1 || y > NY - 1 || (y < -0.6f && !GROUND)) s = n < 3 ? s * 0.6f : 0;
      t0[ID(i, j, k)] = s;
    }
    memcpy(q, t0, NC * 4);
  }
  memset(mp[0], 0, NC * 4); H = H2; Y0 = Y2;
}
static void bounds(F *hw, F *lo, F *hi) {   // of the smoke, metres
  F a = 0, b = 1e9, c = -1e9;
#pragma omp parallel for reduction(max:a) reduction(min:b) reduction(max:c)
  for (int k = 0; k < NZ; k += 2) for (int j = 0; j < NY; j++) for (int i = 0; i < NX; i++) {
    size_t id = ID(i, j, k); if (rho[id] < 0.05f && T[id] < 0.12f) continue;
    F x = fabsf((i + 0.5f - NX * 0.5f) * H), z = fabsf((k + 0.5f - NZ * 0.5f) * H), y = Y0 + (j + 0.5f) * H;
    if (z > x) x = z; if (x > a) a = x; if (y < b) b = y; if (y > c) c = y;
  }
  *hw = a; *lo = b > 1e8 ? 0 : b; *hi = c < -1e8 ? 1 : c;
}

// ---- the picture -----------------------------------------------------------
static F *Lr, *Ll, *Lt, *Gl;
static void soften(F *a, F *b, int A, int B) {  // a sheet of optical depth, spread a little
  for (int y = 0; y < B; y++) for (int x = 0; x < A; x++) {
    int x0 = x ? x - 1 : 0, x1 = x < A - 1 ? x + 1 : x, y0 = y ? y - 1 : 0, y1 = y < B - 1 ? y + 1 : y;
    b[y * A + x] = 0.80f * a[y * A + x] + 0.05f * (a[y * A + x0] + a[y * A + x1] + a[y0 * A + x] + a[y1 * A + x]);
  }
}
static F dens(size_t id) { return rho[id] + 0.55f * T[id]; }
static void lights(F ex) {
  F kk = ex * H;
#pragma omp parallel sections
  {
#pragma omp section
    { F *a = calloc(NY * NZ, 4), *b = calloc(NY * NZ, 4); for (int i = NX - 1; i >= 0; i--) { soften(a, b, NY, NZ); F *q = a; a = b; b = q; for (int k = 0; k < NZ; k++) for (int j = 0; j < NY; j++) { size_t id = ID(i, j, k); F d = dens(id) * kk; Lr[id] = a[k * NY + j] + 0.5f * d; a[k * NY + j] += d; } } free(a); free(b); }
#pragma omp section
    { F *a = calloc(NY * NZ, 4), *b = calloc(NY * NZ, 4); for (int i = 0; i < NX; i++) { soften(a, b, NY, NZ); F *q = a; a = b; b = q; for (int k = 0; k < NZ; k++) for (int j = 0; j < NY; j++) { size_t id = ID(i, j, k); F d = dens(id) * kk; Ll[id] = a[k * NY + j] + 0.5f * d; a[k * NY + j] += d; } } free(a); free(b); }
#pragma omp section
    { F *a = calloc(NX * NZ, 4), *b = calloc(NX * NZ, 4); for (int j = NY - 1; j >= 0; j--) { soften(a, b, NX, NZ); F *q = a; a = b; b = q; for (int k = 0; k < NZ; k++) for (int i = 0; i < NX; i++) { size_t id = ID(i, j, k); F d = dens(id) * kk; Lt[id] = a[k * NX + i] + 0.5f * d; a[k * NX + i] += d; } } free(a); free(b); }
  }
}
static inline F heat(F t) { return t < 0.16f ? 0 : powf((t - 0.16f) / 0.84f, 2.4f) * 6; }
// The light of the fire on the smoke round it: spread through a coarse copy
// of the cloud, soaked up as it goes.
static int GX, GY, GZ;
static void glow(F ex) {
  GX = NX / 4; GY = NY / 4; GZ = NZ / 4; size_t n = (size_t)GX * GY * GZ; static F *e, *s, *g2; if (!e) { e = calloc(n, 4); s = calloc(n, 4); g2 = calloc(n, 4); Gl = calloc(n, 4); }
#pragma omp parallel for
  for (int k = 0; k < GZ; k++) for (int j = 0; j < GY; j++) for (int i = 0; i < GX; i++) {
    F a = 0, b = 0; for (int c = 0; c < 64; c++) { size_t id = ID(4 * i + (c & 3), 4 * j + ((c >> 2) & 3), 4 * k + (c >> 4)); a += heat(T[id]) * cl(dens(id), 0, 1); b += dens(id); }
    size_t q = (size_t)k * GY * GX + j * GX + i; e[q] = a / 64; s[q] = expf(-b / 64 * ex * H * 4 * 0.30f); Gl[q] = e[q];
  }
  for (int it = 0; it < 36; it++) {
#pragma omp parallel for
    for (int k = 0; k < GZ; k++) for (int j = 0; j < GY; j++) for (int i = 0; i < GX; i++) {
      size_t q = (size_t)k * GY * GX + j * GX + i, Y = GX, Z = (size_t)GX * GY; F a = 0;
      if (i) a += Gl[q - 1]; if (i < GX - 1) a += Gl[q + 1]; if (j) a += Gl[q - Y]; if (j < GY - 1) a += Gl[q + Y]; if (k) a += Gl[q - Z]; if (k < GZ - 1) a += Gl[q + Z];
      g2[q] = e[q] * 0.5f + s[q] * (a / 6) * 0.97f;
    }
    F *o = Gl; Gl = g2; g2 = o;
  }
}
static inline F gsamp(F x, F y, F z) {
  x = cl(x, 0, GX - 1.001f); y = cl(y, 0, GY - 1.001f); z = cl(z, 0, GZ - 1.001f); int i = x, j = y, k = z; F a = x - i, b = y - j, c = z - k, r = 0;
  for (int n = 0; n < 8; n++) r += ((n & 1) ? a : 1 - a) * ((n & 2) ? b : 1 - b) * ((n & 4) ? c : 1 - c) * Gl[(size_t)(k + (n >> 2)) * GY * GX + (j + ((n >> 1) & 1)) * GX + i + (n & 1)];
  return r;
}
static inline F thru(F tau) { return 0.62f * expf(-tau) + 0.38f * expf(-tau * 0.22f); }   // once- and many-times-scattered light
static void picture(const char *dir, int f, int P, F E, F Yc, F ex) {
  lights(ex); glow(ex);
  int ch = 8; F *im = calloc((size_t)P * P * ch, 4);
#pragma omp parallel for schedule(dynamic, 4)
  for (int py = 0; py < P; py++) for (int px = 0; px < P; px++) {
    F acc[8] = {0}; const int SS = 2;
    for (int s = 0; s < SS * SS; s++) {
      F x = ((px + ((s % SS) + 0.5f) / SS) / P * 2 - 1) * E, y = Yc + (1 - (py + ((s / SS) + 0.5f) / SS) / P * 2) * E;
      F gi = x / H + NX * 0.5f - 0.5f, gj = (y - Y0) / H - 0.5f;
      if (gi < 0 || gi > NX - 1 || gj < -0.5f || gj > NY - 1 || (GROUND && y < 0)) continue;
      F tr = 1, tauF = 0, em = 0, r = 0, l = 0, t = 0, fr = 0, mx_ = 0, my_ = 0, a = 0;
      for (int k = NZ - 1; k >= 0 && tr > 0.004f; k--) {
        F d = samp(rho, gi, gj, k), q = samp(T, gi, gj, k); F dd = d + 0.55f * q; if (dd < 0.004f) continue;
        F tau = dd * ex * H, ab = 1 - expf(-tau), wgt = tr * ab;
        r += wgt * thru(samp(Lr, gi, gj, k)); l += wgt * thru(samp(Ll, gi, gj, k)); t += wgt * thru(samp(Lt, gi, gj, k)); fr += wgt * thru(tauF + tau * 0.5f);
        em += wgt * (heat(q) + 0.16f * gsamp(gi / 4 - 0.375f, gj / 4 - 0.375f, k / 4.0f - 0.375f));
        mx_ += wgt * samp(u, gi + 0.5f, gj, k); my_ += wgt * samp(v, gi, gj + 0.5f, k);
        a += wgt; tr *= 1 - ab; tauF += tau;
      }
      acc[0] += a; acc[1] += em; acc[2] += t; acc[3] += r; acc[4] += l; acc[5] += fr; acc[6] += mx_; acc[7] += my_;
    }
    for (int c = 0; c < 8; c++) im[((size_t)py * P + px) * ch + c] = acc[c] / (SS * SS);
  }
  char nm[512]; snprintf(nm, 512, "%s/f%03d.raw", dir, f); FILE *o = fopen(nm, "wb"); fwrite(im, 4, (size_t)P * P * ch, o); fclose(o); free(im);
}

int main(int c, char **a) {
  KIND = atoi(a[1]); int N = atoi(a[2]), Fr = atoi(a[3]), P = atoi(a[4]); rs = 88172645463325252ull + 7919ull * atoi(a[5]); const char *dir = a[6];
  for (int n = 0; n < 20; n++) rnd();
  GROUND = KIND == 1 || KIND == 3; NX = NZ = N; NY = KIND == 2 || KIND == 4 ? N : (N * 5 / 4) / 16 * 16; NC = (size_t)NX * NY * NZ;
  u = al(); v = al(); w = al(); t0 = al(); t1 = al(); t2 = al(); rho = al(); T = al(); fuel = al(); dv = al(); prs = al(); Us = al(); Vs = al(); Ws = al(); Lr = al(); Ll = al(); Lt = al();
  mgInit(); eddies(); setup();
  H = (KIND == 0 ? 15.0f : 9.0f) / N; Y0 = GROUND ? 0 : -0.45f * NY * H;
  F Tend = KIND == 0 ? 7.5f : KIND == 1 ? 7.0f : 7.0f, pw = KIND == 0 ? 1.7f : 2.0f, ex = KIND == 0 ? 1.9f : 1.8f;
  { const char *q; if ((q = getenv("GUN"))) sscanf(q, "%f,%f,%f,%f,%f", &GK, &GF, &GB, &GC, &GX_); if (KIND == 4) ex = GX_; }
  F E = 0, Yc = 0; char nm[512]; snprintf(nm, 512, "%s/frames.txt", dir); FILE *log = fopen(nm, "w"); fprintf(log, "%g %g %d\n", Tend, pw, Fr);
  F t = 0; int st = 0;
  if (KIND == 3) {
    const char *q;
    if ((q = getenv("FIRE"))) sscanf(q, "%f,%f,%f,%f,%f,%f,%f", &BURN, &COOL, &PUSH, &SOOT, &LIFT, &FUEL, &POOL);
    H = 22.0f / N; Y0 = 0; ex = 1.5f; E = 12.5f; Yc = E * 0.985f;
    if ((q = getenv("WARM"))) WARM = atof(q);
    // Fr frames of the loop, and a quarter as many again to fold into its start.
    for (int f = -1; f < Fr + Fr / 4; f++) {
      F at = f < 0 ? WARM : WARM + LOOP_S * f / Fr;
      while (t < at - 1e-5f) {
        F vm = 1;
#pragma omp parallel for reduction(max:vm)
        for (size_t n = 0; n < NC; n++) { F q = fabsf(u[n]) + fabsf(v[n]) + fabsf(w[n]); if (q > vm) vm = q; }
        F dt = fminf(fminf(0.03f, 2.6f * H / vm), at - t); if (dt < 0.001f) dt = fminf(0.001f, at - t);
        step(t + 1, dt); t += dt; st++;
      }
      if (f < 0) continue;
      picture(dir, f, P, E, Yc, ex);
      fprintf(log, "%g %g %g\n", at - WARM, E, Yc); fflush(log);
      printf("fire %d t %.3f steps %d\n", f, at, st); fflush(stdout);
    }
    return 0;
  }
  for (int f = 0; f < Fr; f++) {
    if (getenv("TSTOP") && Tend * powf((f + 0.6f) / Fr, pw) > atof(getenv("TSTOP"))) break;
    F at = Tend * powf((f + 0.6f) / Fr, pw);
    while (t < at - 1e-5f) {
      F vm = 1; 
#pragma omp parallel for reduction(max:vm)
      for (size_t n = 0; n < NC; n++) { F q = fabsf(u[n]) + fabsf(v[n]) + fabsf(w[n]); if (q > vm) vm = q; }
      F dt = fminf(fminf(t < 0.3f ? 0.006f : 0.03f, 3.2f * H / vm), at - t); if (dt < 0.0008f) dt = fminf(0.0008f, at - t);
      step(t, dt); t += dt; st++;
      F hw, lo, hi; bounds(&hw, &lo, &hi);
      if (hw > 0.43f * NX * H || hi - Y0 > 0.90f * NY * H || (!GROUND && lo - Y0 < 0.06f * NY * H)) {
        F need = fmaxf(hw / (0.40f * NX), (GROUND ? hi : hi - lo) / ((GROUND ? 0.84f : 0.80f) * NY));
        F H2 = cl(need, H * 1.0f, H * 1.12f), mid = 0.5f * (lo + hi);
        regrid(H2, GROUND ? 0 : mid - 0.5f * NY * H2 + 0.03f * NY * H2);
      }
    }
    F hw, lo, hi; bounds(&hw, &lo, &hi);
    F e = fmaxf(hw, 0.5f * (GROUND ? hi : hi - lo)) * 1.05f, yc = GROUND ? 0 : 0.5f * (lo + hi);
    if (!GROUND && f) { yc = Yc + 0.6f * (yc - Yc); e = fmaxf(e, fmaxf(hi - yc, yc - lo) * 1.04f); }
    E = f ? fmaxf(E, e) : e; if (GROUND) yc = E * 0.97f; Yc = yc;
    picture(dir, f, P, E, Yc, ex);
    fprintf(log, "%g %g %g\n", at, E, Yc); fflush(log);
    printf("frame %d t %.3f steps %d H %.4f E %.2f Yc %.2f\n", f, at, st, H, E, Yc); fflush(stdout);
  }
  return 0;
}

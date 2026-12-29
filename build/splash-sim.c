// The water a shell, a bomb or a depth charge throws up, worked out as water.
//
// The game's splashes are film of this, as its explosions are of
// explosion-sim.c, whose air it borrows: a few million parcels of water thrown
// out of the sea, each falling as a body falls, each held back by the air as
// much as its size asks, and each tearing up into finer and finer drops as it
// goes. The air is moved by the water in its turn, so the thick of a column
// drags its own wind up with it and goes far higher than a loose drop would,
// its edges curl and shed veils, and when it falls back it brings the air down
// too and that runs out low over the sea with the last of the spray in it.
// Nobody drew the shape: only how the water leaves the sea is put in.
//
//   gcc -O3 -march=native -ffast-math -fopenmp build/splash-sim.c -o sim -lm
//   ./sim <kind> <parcels, millions> <frames> <pixels across> <seed> <outdir>
//
// kind 0, 1  a heavy shell (two of them, so a salvo is not one splash nine
//            times): a crown flung out low, then the hole in the sea closing
//            and driving a sheaf of jets nearly straight up.
// kind 2     a bomb: burst just under, so the water goes up all at once in a
//            fan of tongues, narrow at the foot and open at the top.
// kind 3     a depth charge: the sea domes up white, and then the gas breaks
//            through it in plumes.
// kind 4, 5  the sea thrown off a ship's bow, from abeam of her: a length of it
//            driven up and out along the flare in a sheet, which frays into
//            ropes at its lip, tears open and blows off as spray.
// kind 6, 7  the same from ahead of her, her side at the left of it (SIDE_X).
//
// Metres and seconds are real, for a splash some sixty metres high; the game
// draws other sizes with the time run as the root of the height (Froude).
//
// Each frame's picture stands on the sea, a shell's twice as high as it is wide
// and the others' square, and there is one from straight above. See prepare-splashes.mjs for what is
// in them.
#define main explosion_main
#include "explosion-sim.c"
#undef main

typedef struct { F x, y, z, vx, vy, vz, vt, v1, tb, t0, m; char st; } Par;   // st 0 not yet thrown, 1 flying, 2 gone, 3 thrown up by what fell
static Par *P; static long np, capP;
static const F G = 9.81f;
static F gauss(void) { return sqrtf(-2 * logf(rnd() + 1e-9f)) * cosf(6.2831853f * rnd()); }

// One jet: `tilt` off the upright toward `az`, its front leaving at `V` and
// what follows slower and slower, so it is drawn out into a rope of water from
// the sea to its tip. `fat` how far it opens; `len` seconds it goes on for.
static void jetOf(long n, F mass, F bx, F bz, F br, F az, F tilt, F V, F Vlow, F start, F len, F fat, F coarse) {
  int s0 = 1000 * rnd(); F ax = sinf(az), azz = cosf(az), bend = (rnd() - 0.5f) * 0.10f, seedp = rnd() * 50;
  for (long i = 0; i < n && np < capP; i++) {
    F s, a, r; int tries = 0;
    // In lumps and strings, never evenly: that is what tears it.
    do { s = rnd(); a = 6.2831853f * rnd(); r = fminf(2.6f, 0.62f * sqrtf(-2 * logf(rnd() + 1e-9f))); } while (tries++ < 12 && rnd() > 0.02f + 2.6f * powf(cl(fbm(s * 15 + seedp, a * 1.3f + s * 3, r * 3.0f, s0) * 1.9f - 0.60f, 0, 1), 1.6f));
    F sp = Vlow + (V - Vlow) * powf(1 - s, 0.85f); sp *= 1 + 0.10f * (vn(a * 1.6f, r * 3, s * 5 + seedp, s0 + 9) - 0.5f) + 0.015f * gauss();
    // Its tip runs to a point; lower down it is as thick as it is going to be.
    F open = fat * (0.25f + 0.75f * sst(0, 0.45f, s)) * r;
    F tx = sinf(tilt) * ax + open * cosf(a) + bend * s + 0.008f * gauss(), tz = sinf(tilt) * azz + open * sinf(a) + 0.008f * gauss(), ty = cosf(tilt), l = 1 / sqrtf(tx * tx + ty * ty + tz * tz);
    Par *p = &P[np++];
    p->x = bx + br * r * cosf(a); p->z = bz + br * r * sinf(a); p->y = 0.02f;
    p->vx = sp * tx * l; p->vy = sp * ty * l; p->vz = sp * tz * l;
    // The size of it, told by how fast it would fall: a rope of solid water at
    // first, and by degrees drops of all sizes, a few big, a great many fine.
    F q = rnd(); p->vt = 70 * coarse * (0.7f + 0.6f * rnd()); p->v1 = rnd() < 0.24f ? 1.2f + 2.5f * rnd() : 4.0f + 13.0f * powf(q, 1.4f);
    p->tb = (0.25f + 1.5f * rnd() * rnd()) * (0.6f + 0.5f * coarse); p->t0 = start + len * s + 0.01f * rnd();
    p->m = mass / n; p->st = 0;
  }
}
// The sea lifting in a dome, the middle of it fastest.
static void dome(long n, F mass, F R, F V, F start, F len) {
  int s0 = 1000 * rnd();
  for (long i = 0; i < n && np < capP; i++) {
    F r, a, k; int tries = 0;
    do { r = sqrtf(rnd()); a = 6.2831853f * rnd(); k = fbm(r * cosf(a) * 5 + 9, r * sinf(a) * 5 + 9, 1, s0); } while (tries++ < 10 && rnd() > 0.05f + 2.2f * cl(k * 1.5f - 0.4f, 0, 1));
    F sp = V * (1 - r * r * 0.85f) * (0.55f + 0.75f * k) * (0.45f + 0.55f * rnd()), lean = 0.55f * r + 0.05f * gauss();
    Par *p = &P[np++]; p->x = R * r * cosf(a); p->z = R * r * sinf(a); p->y = 0.02f;
    p->vx = sp * sinf(lean) * cosf(a); p->vz = sp * sinf(lean) * sinf(a); p->vy = sp * cosf(lean);
    F q = rnd(); p->vt = 22 + 20 * rnd(); p->v1 = 2.5f + 11 * powf(q, 1.5f); p->tb = 0.12f + 0.6f * rnd() * rnd();
    p->t0 = start + len * rnd() * (0.4f + 0.6f * r); p->m = mass / n; p->st = 0;
  }
}
// The sea off a ship's flare: a sheet `L` long, leaving at `tilt` off the upright.
// Fast and thin at first, then slower and thicker, and never even along its
// length: where more was caught it goes higher, and between it is torn in ropes.
#define SIDE_X (-4.5f)
static void sheetOf(long n, F mass, F L, F tilt, F V, F Vlow, F start, F len, F thick, F coarse, F sweep) {
  int s0 = 1000 * rnd(), side = KIND >= 6; F sd = rnd() * 60;
  for (long i = 0; i < n && np < capP; i++) {
    F s, a, k; int tries = 0;
    // Ropes run up it the way it is going, so they are fine along her and long in the time.
    do { a = 2 * rnd() - 1; s = rnd(); k = 0.55f * fbm(a * L * 0.9f + sd, s * 1.3f, 2.0f, s0) + 0.45f * fbm(a * L * 3.1f + sd, s * 3.0f + a * 2, 7.0f, s0 + 3); } while (tries++ < 14 && rnd() > (0.015f + 3.0f * powf(cl(k * 1.9f - 0.62f, 0, 1), 1.5f)) * (1 - 0.8f * a * a));
    F end = 0.12f + 0.88f * powf(1 - a * a, 0.75f), hi = end * (0.62f + 0.62f * vn(a * 1.7f + sd, 3.3f, 1, s0 + 5)) * (0.86f + 0.3f * vn(a * L * 1.1f + sd, 9.1f, 1, s0 + 6));
    F sp = (Vlow + (V - Vlow) * powf(1 - s, 0.8f)) * hi * (1 + 0.02f * gauss());
    F tl = tilt + 0.16f * (vn(a * 2.3f + sd, s * 2, 5, s0 + 8) - 0.5f) + 0.20f * s + 0.035f * gauss(), al = 0.34f * a + 0.22f * (vn(a * 3.0f + sd, s * 2.0f, 11, s0 + 9) - 0.5f) + 0.02f * gauss();
    F along = a * L, out = thick * fabsf(gauss()) + 0.1f, va = sp * al, vo = sp * sinf(tl);
    Par *p = &P[np++];
    p->x = side ? SIDE_X + out : along; p->z = side ? along : out - 1.5f; p->y = 0.02f + 0.9f * rnd();
    p->vx = side ? vo : va; p->vz = side ? va : vo; p->vy = sp * cosf(tl);
    F q = rnd(); p->vt = 46 * coarse * (0.6f + 0.8f * rnd()); p->v1 = rnd() < 0.30f ? 0.8f + 2.0f * rnd() : 3.0f + 9.0f * powf(q, 1.5f);
    p->tb = (0.12f + 0.75f * rnd() * rnd()) * (0.6f + 0.5f * coarse); p->t0 = start + sweep * (0.5f + 0.5f * a) + len * s + 0.01f * rnd();
    p->m = mass / n; p->st = 0;
  }
}
static void throwUp(long N) {
  F T2 = 6.2831853f;
  if (KIND >= 4) {
    F V = KIND & 1 ? 18.5f : 20.0f, sw = 0.16f;
    // From the flung lip of it down to the skirt that runs out low, each lying over the next.
    static const F tl[7] = {0.34f, 0.46f, 0.58f, 0.70f, 0.84f, 1.00f, 1.16f}, vv[7] = {0.90f, 1.0f, 0.92f, 0.80f, 0.68f, 0.56f, 0.46f}, mm[7] = {180, 300, 280, 260, 260, 300, 340};
    for (int i = 0; i < 7; i++) sheetOf(N * 0.88f / 7, mm[i], 4.0f + 1.4f * rnd(), tl[i], V * vv[i], 2.5f, 0.05f * rnd(), 0.36f + 0.16f * rnd(), 0.16f + 0.03f * i, 0.95f - 0.05f * i, sw);
    // And gouts that get away on their own.
    for (int i = 0; i < 26; i++) { F a = 1.7f * rnd() - 0.85f, t1 = 0.25f + 0.6f * rnd(), h = 0.55f + 0.55f * rnd(); int side = KIND >= 6;
      jetOf(N * 0.12f / 26, 330.0f / 26, side ? SIDE_X + 0.3f : a * 4.6f, side ? a * 4.6f : -1.2f, 0.16f, (side ? T2 / 4 : 0) + 0.7f * (rnd() - 0.5f), t1, V * h, 3, 0.3f * rnd() * (0.5f + 0.5f * a), 0.22f, 0.03f + 0.04f * rnd(), 0.6f); }
    return;
  }
  if (KIND <= 1) {
    F V = KIND ? 41 : 44;
    // The crown.
    int c = 54; for (int i = 0; i < c; i++) { F a = T2 * (i + 0.8f * rnd()) / c; jetOf(N * 0.16f / c, 9.0f / c * 1000, 2.2f * sinf(a), 2.2f * cosf(a), 0.7f, a, 0.30f + 0.75f * rnd(), 9 + 15 * rnd() * rnd() + 3 * rnd(), 2, 0.03f * rnd(), 0.20f, 0.05f, 0.45f); }
    // The sheaf: one great jet and those round it, no two of a height.
    int m = KIND ? 27 : 32; jetOf(N * 0.20f, 24000, 0, 0, 2.2f, T2 * rnd(), 0.02f, V * 0.72f, 2, 0.05f, 0.70f, 0.05f, 1.0f);
    for (int i = 0; i < m; i++) { F a = T2 * (i + 0.9f * rnd()) / m, o = 0.6f + 2.6f * rnd(), h = 0.40f + 0.66f * powf(rnd(), 1.5f); jetOf(N * 0.44f / m, 42000.0f / m, o * sinf(a), o * cosf(a), 0.5f + 0.6f * rnd(), a, 0.01f + 0.09f * rnd() + 0.10f * (1 - h), V * h, 2.0f, 0.02f + 0.14f * rnd(), 0.65f, 0.022f + 0.03f * rnd(), 0.9f); }
    // And a loose skirt between.
    for (int i = 0; i < 34; i++) { F a = T2 * rnd(); jetOf(N * 0.10f / 34, 330, 2 * sinf(a), 2 * cosf(a), 1.0f, a, 0.12f + 0.25f * rnd(), 14 + 14 * rnd(), 2, 0.05f + 0.1f * rnd(), 0.45f, 0.05f, 0.6f); }
  } else if (KIND == 2) {
    int m = 38; for (int i = 0; i < m; i++) { F a = T2 * (i * 0.382f + 0.15f * rnd()), q = (i + 0.5f) / m, tl = 0.03f + 0.36f * sqrtf(q) * (0.8f + 0.4f * rnd()), h = (0.48f + 0.56f * rnd()) * (1 - 0.25f * q); jetOf(N * 0.70f / m, 62000.0f / m, 2.0f * sqrtf(q) * sinf(a), 2.0f * sqrtf(q) * cosf(a), 0.9f, a, tl, 50 * h, 2, 0.05f * rnd(), 0.40f, 0.022f + 0.035f * rnd(), 0.9f); }
    int c = 50; for (int i = 0; i < c; i++) { F a = T2 * (i + 0.8f * rnd()) / c; jetOf(N * 0.20f / c, 12000.0f / c, 3 * sinf(a), 3 * cosf(a), 1.0f, a, 0.4f + 0.80f * rnd(), 9 + 20 * rnd() * rnd(), 2, 0.03f * rnd(), 0.2f, 0.05f, 0.45f); }
  } else {
    dome(N * 0.40f, 60000, 13, 17, 0, 0.30f);
    int m = 46; for (int i = 0; i < m; i++) { F a = T2 * (i * 0.382f + 0.1f * rnd()), q = (i + 0.5f) / m, tl = 0.03f + 0.50f * sqrtf(q) * (0.8f + 0.4f * rnd()), h = (0.45f + 0.55f * rnd()) * (1 - 0.35f * q); jetOf(N * 0.52f / m, 80000.0f / m, 5.5f * sqrtf(q) * sinf(a), 5.5f * sqrtf(q) * cosf(a), 1.2f, a, tl, 40 * h, 3, 0.50f + 0.22f * rnd(), 0.60f, 0.03f + 0.04f * rnd(), 0.8f); }
  }
}

static F QK = 1;       // coarser steps, for a quick look
static F *Sk, *Sx, *Sy, *Sz;   // what the water asks of the air, by the cell
static void water(F t, F dt) {
  memset(Sk, 0, NC * 4); memset(Sx, 0, NC * 4); memset(Sy, 0, NC * 4); memset(Sz, 0, NC * 4);
  F amp = 1.0f / (H * H * H * 1.2f), L1 = 14, L2 = 4.5f;
#pragma omp parallel
  {
    unsigned long long r_ = 88172645463325252ull * (omp_get_thread_num() + 3) + (unsigned long long)(t * 1e6);
#define R01 (r_ ^= r_ << 13, r_ ^= r_ >> 7, r_ ^= r_ << 17, (F)((r_ >> 11) * (1.0 / 9007199254740992.0)))
#pragma omp for schedule(static)
    for (long n = 0; n < np; n++) {
      Par *p = &P[n]; if (p->st == 2) continue;
      if (p->st == 0) { if (p->t0 > t) continue; p->st = 1; }
      F gx = p->x / H + NX * 0.5f - 0.5f, gy = (p->y - Y0) / H - 0.5f, gz = p->z / H + NZ * 0.5f - 0.5f, a, b, c;
      if (gx < 1 || gz < 1 || gx > NX - 3 || gz > NZ - 3 || gy > NY - 3) { p->st = 2; continue; }
      vel(u, v, w, gx, gy, gz, &a, &b, &c);
      // The eddies too small for the grid, as strong as the water is fast.
      F rx = a - p->vx, ry = b - p->vy, rz = c - p->vz, rel = sqrtf(rx * rx + ry * ry + rz * rz) + 1e-3f;
      F e1[3], e2[3], sw = 0.055f * cl(rel, 2, 30); eddy(p->x / L1, p->y / L1 - t * 0.10f, p->z / L1, e1); eddy(p->x / L2 + t * 0.1f, p->y / L2, p->z / L2, e2);
      rx += sw * (e1[0] + 0.7f * e2[0]); ry += sw * (e1[1] + 0.7f * e2[1]); rz += sw * (e1[2] + 0.7f * e2[2]);
      F age = t - p->t0, vt = p->v1 + (p->vt - p->v1) * expf(-age / p->tb), k = G * rel / (vt * vt), q = 1 - expf(-k * dt);
      p->vx += q * rx; p->vy += q * ry - G * dt; p->vz += q * rz;
      p->x += p->vx * dt; p->y += p->vy * dt; p->z += p->vz * dt;
      size_t id = ID((int)(gx + 0.5f), (int)cl(gy + 0.5f, 0, NY - 1), (int)(gz + 0.5f)); F f = p->m * q * amp;
#pragma omp atomic
      Sk[id] += f;
#pragma omp atomic
      Sx[id] += f * p->vx;
#pragma omp atomic
      Sy[id] += f * p->vy;
#pragma omp atomic
      Sz[id] += f * p->vz;
      if (p->y < 0) {
        // Back in the sea; some of it is thrown up again, small, and low.
        F hit = -p->vy;
        if (hit > 3 && R01 < (KIND >= 4 ? 0.22f : 0.55f)) {
          F s2 = hit * (0.10f + 0.30f * R01 * R01), an = 6.2831853f * R01, ti = 0.2f + 1.0f * R01, o = sqrtf(p->x * p->x + p->z * p->z) + 1e-3f;
          p->vx = s2 * sinf(ti) * cosf(an) + 0.10f * hit * p->x / o; p->vz = s2 * sinf(ti) * sinf(an) + 0.10f * hit * p->z / o; p->vy = s2 * cosf(ti);
          p->y = 0.02f; p->t0 = t; p->vt = 9; p->v1 = 0.7f + 3.0f * R01 * R01; p->tb = 0.25f; p->m *= 0.45f;
        } else p->st = 2;
      }
    }
  }
  // The air takes up what the water lost.
  F *x = t0, *y = t1, *z = t2;
  FORK {
    size_t id = ID(i, j, k); F s = Sk[id], d = 1 / (1 + s);
    F a = 0.5f * (u[id] + (i < NX - 1 ? u[id + 1] : u[id])), b = 0.5f * (v[id] + (j < NY - 1 ? v[id + NX] : v[id])), c = 0.5f * (w[id] + (k < NZ - 1 ? w[id + (size_t)NX * NY] : w[id]));
    x[id] = (Sx[id] - s * a) * d; y[id] = (Sy[id] - s * b) * d; z[id] = (Sz[id] - s * c) * d;
  }
  FORK {
    size_t id = ID(i, j, k);
    if (i) u[id] += 0.5f * (x[id] + x[id - 1]); if (j) v[id] += 0.5f * (y[id] + y[id - NX]); if (k) w[id] += 0.5f * (z[id] + z[id - (size_t)NX * NY]);
  }
  project(3);
  memcpy(Us, u, NC * 4); memcpy(Vs, v, NC * 4); memcpy(Ws, w, NC * 4); F *o;
  advect(u, prs, t0, dt, -0.5f, 0, 0, 0); o = u; u = prs; prs = o;
  advect(v, prs, t0, dt, 0, -0.5f, 0, 0); o = v; v = prs; prs = o;
  advect(w, prs, t0, dt, 0, 0, -0.5f, 0); o = w; w = prs; prs = o;
}

// ---- the picture -----------------------------------------------------------
static F *R, *C, *Ar, *Al, *At; static int W2, H2, AS;   // AS: how many times as high as wide a picture is
#define RI(i,j,k) ((size_t)(k)*H2*W2 + (size_t)(j)*W2 + (i))
static inline F white(F tau) { return 0.52f * expf(-tau) + 0.48f * expf(-tau * 0.13f); }   // water takes hardly any of the light it scatters
static int byF(const void *a, const void *b) { F x = *(F *)a, y = *(F *)b; return (x > y) - (x < y); }
// How far out and up all but the last stray drops of it are.
static void reach(F t, F *hw, F *hi) {
  static F *a, *b; if (!a) { a = malloc(4 * 400000); b = malloc(4 * 400000); } long c = 0, s = np / 300000 + 1;
  for (long n = 0; n < np; n += s) if (P[n].st == 1) { a[c] = fmaxf(fabsf(P[n].x), fabsf(P[n].z)); b[c++] = P[n].y; }
  if (c < 50) { *hw = *hi = 0; return; }
  qsort(a, c, 4, byF); qsort(b, c, 4, byF); *hw = a[(long)(c * (KIND >= 4 ? 0.975f : 0.996f))]; *hi = b[(long)(c * (KIND >= 4 ? 0.995f : 0.9985f))];
}
static void film(const char *dir, int f, int Px, F E, F t) {
  size_t RC = (size_t)W2 * H2 * W2; memset(R, 0, RC * 4); memset(C, 0, RC * 4);
  F h = 2 * E / W2; int VW = Px / 5, VH = AS * VW; double *mv = calloc((size_t)VW * VH * 3, 8);
  F K = 0.16f / (h * h);     // optical depth of a cell, per kilogram of middling drops, across it
#pragma omp parallel for schedule(static)
  for (long n = 0; n < np; n++) {
    Par *p = &P[n]; if (p->st != 1 || p->y < 0) continue;
    F x = (p->x + E) / h - 0.5f, y = p->y / h - 0.5f, z = (p->z + E) / h - 0.5f; int i = floorf(x), j = floorf(y), k = floorf(z);
    if (i < 0 || k < 0 || i >= W2 - 1 || k >= W2 - 1 || j < -1 || j >= H2 - 1) continue;
    F age = t - p->t0, vt = p->v1 + (p->vt - p->v1) * expf(-age / p->tb), o = p->m * K * powf(5 / vt, 0.8f), a = x - i, b = y - j, c = z - k, co = cl((vt - 3) / 9, 0, 1);
    for (int q = 0; q < 8; q++) { int J = j + ((q >> 1) & 1); if (J < 0) J = 0; F g = o * ((q & 1) ? a : 1 - a) * ((q & 2) ? b : 1 - b) * ((q & 4) ? c : 1 - c); size_t id = RI(i + (q & 1), J, k + (q >> 2));
#pragma omp atomic
      R[id] += g;
#pragma omp atomic
      C[id] += g * co; }
    int X = cl((p->x / E * 0.5f + 0.5f) * VW, 0, VW - 1), Y = cl((1 - p->y / (2 * AS * E)) * VH, 0, VH - 1); size_t m = ((size_t)Y * VW + X) * 3;
#pragma omp atomic
    mv[m] += o * p->vx;
#pragma omp atomic
    mv[m + 1] += o * p->vy;
#pragma omp atomic
    mv[m + 2] += o;
  }
  // How much there is between each place and the light on each side of it.
#pragma omp parallel for schedule(static)
  for (int k = 0; k < W2; k++) {
    for (int j = 0; j < H2; j++) { F s = 0; for (int i = W2 - 1; i >= 0; i--) { size_t id = RI(i, j, k); Ar[id] = s + 0.5f * R[id]; s += R[id]; } s = 0; for (int i = 0; i < W2; i++) { size_t id = RI(i, j, k); Al[id] = s + 0.5f * R[id]; s += R[id]; } }
    for (int i = 0; i < W2; i++) { F s = 0; for (int j = H2 - 1; j >= 0; j--) { size_t id = RI(i, j, k); At[id] = s + 0.5f * R[id]; s += R[id]; } }
  }
  int Py = AS * Px, S = W2 / Px; F *im = calloc((size_t)Px * Py * 6, 4), *tp = calloc((size_t)Px * Px * 4, 4);
#pragma omp parallel for schedule(dynamic, 4)
  for (int py = 0; py < Py; py++) for (int px = 0; px < Px; px++) {
    F acc[6] = {0};
    for (int s = 0; s < S * S; s++) {
      int i = px * S + s % S, j = H2 - 1 - (py * S + s / S); F tr = 1, tf = 0;
      for (int k = W2 - 1; k >= 0 && tr > 0.004f; k--) {
        size_t id = RI(i, j, k); F d = R[id]; if (d < 1e-4f) continue; F ab = 1 - expf(-d), g = tr * ab;
        acc[0] += g; acc[1] += g * white(At[id]); acc[2] += g * white(Ar[id]); acc[3] += g * white(Al[id]); acc[4] += g * white(tf + 0.5f * d); acc[5] += g * C[id] / d; tr *= 1 - ab; tf += d;
      }
    }
    for (int c = 0; c < 6; c++) im[((size_t)py * Px + px) * 6 + c] = acc[c] / (S * S);
  }
  // From straight above, the way a masthead or an aeroplane has it: how much, how it takes the light from above and from the right, how high.
#pragma omp parallel for schedule(dynamic, 4)
  for (int py = 0; py < Px; py++) for (int px = 0; px < Px; px++) {
    F acc[4] = {0};
    for (int s = 0; s < S * S; s++) {
      int i = px * S + s % S, k = py * S + s / S; F tr = 1;
      for (int j = H2 - 1; j >= 0 && tr > 0.004f; j--) { size_t id = RI(i, j, k); F d = R[id]; if (d < 1e-4f) continue; F ab = 1 - expf(-d), g = tr * ab; acc[0] += g; acc[1] += g * white(At[id]); acc[2] += g * white(Ar[id]); acc[3] += g * white(Al[id]); tr *= 1 - ab; }
    }
    for (int c = 0; c < 4; c++) tp[((size_t)py * Px + px) * 4 + c] = acc[c] / (S * S);
  }
  char nm[512]; FILE *o; F *vo = calloc((size_t)VW * VH * 2, 4);
  for (size_t n = 0; n < (size_t)VW * VH; n++) if (mv[n * 3 + 2] > 0) { vo[n * 2] = mv[n * 3] / mv[n * 3 + 2]; vo[n * 2 + 1] = mv[n * 3 + 1] / mv[n * 3 + 2]; } else vo[n * 2] = 1e9f;
  snprintf(nm, 512, "%s/s%03d.raw", dir, f); o = fopen(nm, "wb"); fwrite(im, 4, (size_t)Px * Py * 6, o); fclose(o);
  snprintf(nm, 512, "%s/t%03d.raw", dir, f); o = fopen(nm, "wb"); fwrite(tp, 4, (size_t)Px * Px * 4, o); fclose(o);
  snprintf(nm, 512, "%s/m%03d.raw", dir, f); o = fopen(nm, "wb"); fwrite(vo, 4, (size_t)VW * VH * 2, o); fclose(o);
  free(im); free(tp); free(mv); free(vo);
}

int main(int c, char **a) {
  KIND = atoi(a[1]); long N = atof(a[2]) * 1e6; int Fr = atoi(a[3]), Px = atoi(a[4]); rs = 88172645463325252ull + 7919ull * (atoi(a[5]) + 31 * KIND); const char *dir = a[6];
  for (int n = 0; n < 20; n++) rnd();
  if (getenv("QUICK")) QK = atof(getenv("QUICK"));
  int g = getenv("GRID") ? atoi(getenv("GRID")) : 80;
  GROUND = 1; NX = NZ = g; NY = 2 * g; NC = (size_t)NX * NY * NZ;
  u = al(); v = al(); w = al(); t0 = al(); t1 = al(); t2 = al(); dv = al(); prs = al(); Us = al(); Vs = al(); Ws = al(); rho = al(); T = al(); fuel = al(); Sk = al(); Sx = al(); Sy = al(); Sz = al();
  mgInit(); eddies(); capP = N * 1.1; P = calloc(capP, sizeof(Par)); throwUp(N);
  W2 = Px * 2; AS = KIND < 2 ? 2 : 1; H2 = W2 * AS; size_t RC = (size_t)W2 * H2 * W2; R = malloc(RC * 4); C = malloc(RC * 4); Ar = malloc(RC * 4); Al = malloc(RC * 4); At = malloc(RC * 4);
  H = (KIND >= 4 ? 25.0f : 46.0f) / g; Y0 = 0;
  F Tend = KIND >= 4 ? 4.4f : KIND == 3 ? 10.5f : 10.0f, pw = KIND >= 4 ? 1.25f : 1.45f, t = 0, E = 0; char nm[512]; snprintf(nm, 512, "%s/frames.txt", dir); FILE *log = fopen(nm, "w"); fprintf(log, "%g %g %d\n", Tend, pw, Fr);
  for (int f = 0; f < Fr; f++) {
    F at = Tend * powf((f + 0.6f) / Fr, pw);
    while (t < at - 1e-5f) { F dt = fminf((t < 1.2f ? 0.008f : KIND >= 4 ? 0.014f : 0.02f) * QK, at - t); water(t, dt); t += dt;
      F hw, hi; if (((int)(t / 0.02f)) % 5 == 0) { reach(t, &hw, &hi); if (hw > 0.40f * NX * H || hi > 0.86f * NY * H) regrid(H * 1.08f, 0); } }
    F hw, hi; reach(t, &hw, &hi); F e = fmaxf(fmaxf(hw * 1.06f, hi * 1.05f / (2 * AS)), 1.5f); E = fmaxf(E, e); if (KIND >= 4) E = cl(fmaxf(E, fmaxf(hw * 1.22f, hi * 0.56f)), 3, 13);
    film(dir, f, Px, E, t); fprintf(log, "%g %g %g\n", at, E, hi); fflush(log);
    printf("kind %d frame %d t %.2f E %.1f high %.1f wide %.1f H %.2f\n", KIND, f, at, E, hi, hw, H); fflush(stdout);
  }
  return 0;
}

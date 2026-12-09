/*
 * mu2.c -- fast C port of mu_explorer.py (p = 2).  See next_phase/STRATEGY_PIVOT_MO.md.
 *
 *   mu(f) = min{ ord_t x_1 : x in F_2[[t]]^n, f(x) = 0, x_1 != 0 }
 *
 * Rigour (same as the Python version):
 *   - "dead at c": the tree of approximate solutions x mod t^k with f = 0 mod t^k,
 *     pruned once k >= c+1 and x_1 = 0 mod t^{c+1}, is finite  ==>  mu > c  (proof).
 *   - "cert at c": a polynomial point x~ with x_1(x~) != 0 mod t^{c+1} and, for some i,
 *     ord f(x~) > 2 ord d_i f(x~) and ord f(x~) - ord d_i f(x~) > c  ==>  Hensel gives an
 *     R-point x == x~ mod t^{c+1}, so mu <= c.  Orders are computed mod t^128 and
 *     capped, which only makes the certificate test more conservative.
 *   - Since c runs 0,1,2,... and every earlier c was "dead", a cert at c gives mu == c.
 *   - Budget / depth exhaustion => INCONCLUSIVE, reported as the proved lower bound.
 *
 * Usage:
 *   mu2 sanity
 *   mu2 exhaust n d h [budget]         all f of degree <= d, coefficients of t-degree <= h
 *   mu2 climb n d h iters seed [budget] hill-climb for large finite mu
 *   mu2 eval n "e11 e12 .. c1 ; e21 .. c2 ; ..."   (exponent vectors + coefficient bitmask)
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <smmintrin.h>
#include <wmmintrin.h>

typedef unsigned __int128 u128;
#define MAXN 6
#define MAXT 64
#define CAP 128
#define STACK 400000

static inline uint64_t lo(u128 a) { return (uint64_t)a; }
static inline uint64_t hi(u128 a) { return (uint64_t)(a >> 64); }

static inline u128 clmul64(uint64_t a, uint64_t b) {
    __m128i r = _mm_clmulepi64_si128(_mm_set_epi64x(0, (long long)a), _mm_set_epi64x(0, (long long)b), 0);
    return ((u128)(uint64_t)_mm_extract_epi64(r, 1) << 64) | (uint64_t)_mm_extract_epi64(r, 0);
}
/* product mod t^128 */
static inline u128 mul(u128 a, u128 b) {
    u128 r = clmul64(lo(a), lo(b));
    uint64_t c = lo(clmul64(lo(a), hi(b))) ^ lo(clmul64(hi(a), lo(b)));
    return r ^ ((u128)c << 64);
}
static inline u128 maskM(int M) { return M >= 128 ? ~(u128)0 : (((u128)1 << M) - 1); }
static inline int ordt(u128 a) {
    if (!a) return 1000;
    if (lo(a)) return __builtin_ctzll(lo(a));
    return 64 + __builtin_ctzll(hi(a));
}
static inline int tdeg(u128 a) { /* degree in t of a nonzero element */
    if (hi(a)) return 127 - __builtin_clzll(hi(a));
    return 63 - __builtin_clzll(lo(a));
}

typedef struct {
    int n, nt;
    int e[MAXT][MAXN];
    u128 c[MAXT];
    int maxe[MAXN];
} Poly;

static void finalize(Poly *f) {
    int k = 0;
    for (int j = 0; j < f->nt; j++)
        if (f->c[j]) {
            if (k != j) { memcpy(f->e[k], f->e[j], sizeof f->e[j]); f->c[k] = f->c[j]; }
            k++;
        }
    f->nt = k;
    for (int i = 0; i < f->n; i++) f->maxe[i] = 0;
    for (int j = 0; j < f->nt; j++)
        for (int i = 0; i < f->n; i++)
            if (f->e[j][i] > f->maxe[i]) f->maxe[i] = f->e[j][i];
}

static u128 peval(const Poly *f, const u128 *xs, int M) {
    u128 pw[MAXN][16];
    u128 m = maskM(M);
    for (int i = 0; i < f->n; i++) {
        pw[i][0] = 1;
        for (int k = 1; k <= f->maxe[i]; k++) pw[i][k] = mul(pw[i][k - 1], xs[i]) & m;
    }
    u128 tot = 0;
    for (int j = 0; j < f->nt; j++) {
        u128 v = f->c[j] & m;
        for (int i = 0; i < f->n && v; i++)
            if (f->e[j][i]) v = mul(v, pw[i][f->e[j][i]]) & m;
        tot ^= v;
    }
    return tot;
}

static void deriv(const Poly *f, int i, Poly *d) {
    d->n = f->n; d->nt = 0;
    for (int j = 0; j < f->nt; j++)
        if (f->e[j][i] & 1) {
            int ex[MAXN];
            memcpy(ex, f->e[j], sizeof ex);
            ex[i]--;
            int found = -1;
            for (int k = 0; k < d->nt; k++)
                if (!memcmp(d->e[k], ex, sizeof ex)) { found = k; break; }
            if (found >= 0) d->c[found] ^= f->c[j];
            else { memcpy(d->e[d->nt], ex, sizeof ex); d->c[d->nt++] = f->c[j]; }
        }
    finalize(d);
}

typedef struct { int k; u128 x[MAXN]; } Node;
static Node *stk;

/* returns 1 = cert, 0 = dead, -1 = inconclusive */
static int search(const Poly *f, const Poly *ds, int nd, int c, int D, long budget, long *used) {
    int n = f->n, sp = 0, incon = 0;
    stk[sp].k = 0;
    memset(stk[sp].x, 0, sizeof stk[sp].x);
    sp++;
    while (sp) {
        Node nd0 = stk[--sp];
        if (++(*used) > budget) return -1;
        int k = nd0.k;
        if (k >= c + 1) {
            u128 sv = nd0.x[0] & maskM(c + 1);
            if (!sv) continue;
            int of = ordt(peval(f, nd0.x, CAP));
            if (of > CAP) of = CAP;
            for (int q = 0; q < nd; q++) {
                int od = ordt(peval(&ds[q], nd0.x, CAP));
                if (od < 1000 && of > 2 * od && of - od > c) return 1;
            }
        }
        if (k >= D) { incon = 1; continue; }
        for (int b = 0; b < (1 << n); b++) {
            Node ch;
            ch.k = k + 1;
            for (int i = 0; i < n; i++) ch.x[i] = nd0.x[i] | ((u128)((b >> i) & 1) << k);
            if (!(peval(f, ch.x, k + 1))) {
                if (sp >= STACK) return -1;
                stk[sp++] = ch;
            }
        }
    }
    return incon ? -1 : 0;
}

/* result: >=0 exact mu; or -(lb+1) if only lower bound lb proved */
static int mu(const Poly *f, int cmax, int Dmax, long budget) {
    Poly ds[MAXN];
    int nd = 0;
    for (int i = 0; i < f->n; i++) {
        deriv(f, i, &ds[nd]);
        if (ds[nd].nt) nd++;
    }
    for (int c = 0; c <= cmax; c++) {
        int r = -1;
        long used = 0;
        /* iterative deepening on the depth bound */
        for (int D = c + 2; D <= Dmax; D += 2) {
            used = 0;
            r = search(f, ds, nd, c, D, budget, &used);
            if (r >= 0) break;
            if (used > budget) break;
        }
        if (r == 1) return c;
        if (r == -1) return -(c + 1);
    }
    return -(cmax + 2);
}

/* ---- unit-substitution search for SYSTEMS: R-point with ord x_1 == c exactly? ----
 * Each equation: g_j(u, y) = t^{-e_j} f_j(t^c u, y), e_j its t-content; search R-points
 * with u(0) = 1.  Purely inseparable equations (all partials 0, p = 2) are split by
 * Cartier descent g = A^2 + t B^2  ->  {A = 0, B = 0}  (valid on R-points: t is not a square).
 * Certificate: for some m-subset of variables with Jacobian minor Delta,
 *     min_j ord g_j(a) > 2 ord Delta(a)       (Tougeron / multivariate Newton)
 * gives an R-point b == a mod t^{ord Delta + 1}; in particular u(0) = 1 survives.
 * Dead tree => no such point (proof).  returns 1 exists, 0 none, -1 inconclusive. */
#define MAXM 8
typedef struct { int m; Poly f[MAXM]; } Sys;

static u128 sqrt_bits(u128 c, int odd) { /* coefficients of t^{2i+odd} -> t^i */
    u128 r = 0;
    for (int i = 0; 2 * i + odd < 128; i++)
        if ((c >> (2 * i + odd)) & 1) r |= (u128)1 << i;
    return r;
}
static int content_divide(Poly *g) {
    int e = 1000;
    for (int j = 0; j < g->nt; j++) { int o = ordt(g->c[j]); if (o < e) e = o; }
    if (e < 1000 && e > 0) for (int j = 0; j < g->nt; j++) g->c[j] >>= e;
    finalize(g);
    return g->nt;
}
static int all_even(const Poly *g) {
    for (int j = 0; j < g->nt; j++)
        for (int i = 0; i < g->n; i++)
            if (g->e[j][i] & 1) return 0;
    return 1;
}
/* is g a nonzero constant (unit or not)? then no solutions */
static int is_const(const Poly *g) {
    if (g->nt != 1) return 0;
    for (int i = 0; i < g->n; i++) if (g->e[0][i]) return 0;
    return 1;
}
static u128 det(u128 M[MAXM][MAXM], int m) { /* char 2: determinant = permanent mod 2 */
    if (m == 1) return M[0][0];
    if (m == 2) return mul(M[0][0], M[1][1]) ^ mul(M[0][1], M[1][0]);
    u128 tot = 0, S[MAXM][MAXM];
    for (int c = 0; c < m; c++) {
        if (!M[0][c]) continue;
        for (int r = 1; r < m; r++)
            for (int q = 0, cc = 0; q < m; q++) if (q != c) S[r - 1][cc++] = M[r][q];
        tot ^= mul(M[0][c], det(S, m - 1));
    }
    return tot;
}

static int prepare(const Sys *S0, int c, Sys *S) {
    S->m = 0;
    for (int q = 0; q < S0->m; q++) {
        Poly g = S0->f[q];
        int e = 1 << 30;
        for (int j = 0; j < g.nt; j++)
            if (g.c[j]) { int v = c * g.e[j][0] + ordt(g.c[j]); if (v < e) e = v; }
        for (int j = 0; j < g.nt; j++) {
            if (!g.c[j]) continue;
            int sh = c * g.e[j][0] - e; /* net shift; c_j has ord >= -sh when sh < 0 */
            if (sh >= 0) {
                if (tdeg(g.c[j]) + sh >= 120) return -1;
                g.c[j] <<= sh;
            } else g.c[j] >>= -sh;
        }
        if (!content_divide(&g)) continue;
        if (S->m >= MAXM) return -1;
        S->f[S->m++] = g;
    }
    /* Cartier descent until no purely inseparable non-constant equation remains */
    for (int it = 0; it < 64; it++) {
        int changed = 0;
        for (int q = 0; q < S->m; q++) {
            Poly *g = &S->f[q];
            if (is_const(g) || !all_even(g)) continue;
            Poly A = {.n = g->n, .nt = g->nt}, B = {.n = g->n, .nt = g->nt};
            for (int j = 0; j < g->nt; j++) {
                for (int i = 0; i < g->n; i++) A.e[j][i] = B.e[j][i] = g->e[j][i] / 2;
                A.c[j] = sqrt_bits(g->c[j], 0);
                B.c[j] = sqrt_bits(g->c[j], 1);
            }
            int na = content_divide(&A), nb = content_divide(&B);
            if (na) *g = A; else if (nb) { *g = B; nb = 0; }
            if (nb) { if (S->m >= MAXM) return -1; S->f[S->m++] = B; }
            changed = 1;
        }
        if (!changed) break;
    }
    for (int q = 0; q < S->m; q++) if (is_const(&S->f[q])) return 0; /* unit or t^0 const: no point */
    return 1;
}

static int sys_eval_zero(const Sys *S, const u128 *x, int M) {
    for (int q = 0; q < S->m; q++) if (peval(&S->f[q], x, M)) return 0;
    return 1;
}

static int sys_exists_exact(const Sys *S0, int c, int Dmax, long budget) {
    Sys S;
    int pr = prepare(S0, c, &S);
    if (pr <= 0) return pr;
    int n = S.f[0].n, m = S.m;
    if (m == 0) return 1; /* no equations: x_1 = t^c works */
    static Poly J[MAXM][MAXN];
    for (int q = 0; q < m; q++) for (int i = 0; i < n; i++) deriv(&S.f[q], i, &J[q][i]);
    /* m-subsets of variables */
    int subs[64][MAXM], ns = 0;
    for (int mask = 0; mask < (1 << n) && ns < 64; mask++)
        if (__builtin_popcount(mask) == m) {
            int k = 0;
            for (int i = 0; i < n; i++) if (mask >> i & 1) subs[ns][k++] = i;
            ns++;
        }
    for (int D = 4; D <= Dmax; D += 4) {
        long used = 0;
        int sp = 0, incon = 0;
        for (int b = 0; b < (1 << (n - 1)); b++) {
            Node ch; ch.k = 1; memset(ch.x, 0, sizeof ch.x); ch.x[0] = 1;
            for (int i = 1; i < n; i++) ch.x[i] = (b >> (i - 1)) & 1;
            if (sys_eval_zero(&S, ch.x, 1)) stk[sp++] = ch;
        }
        while (sp) {
            Node nd0 = stk[--sp];
            if (++used > budget) return -1;
            int of = 1000;
            for (int q = 0; q < m; q++) { int o = ordt(peval(&S.f[q], nd0.x, CAP)); if (o < of) of = o; }
            if (of > CAP) of = CAP;
            if (ns) {
                u128 P[MAXM][MAXN];
                for (int q = 0; q < m; q++) for (int i = 0; i < n; i++) P[q][i] = J[q][i].nt ? peval(&J[q][i], nd0.x, CAP) : 0;
                for (int s = 0; s < ns; s++) {
                    u128 Mx[MAXM][MAXM];
                    for (int q = 0; q < m; q++) for (int r = 0; r < m; r++) Mx[q][r] = P[q][subs[s][r]];
                    int od = ordt(det(Mx, m));
                    if (od < 60 && of > 2 * od) return 1;
                }
            }
            int k = nd0.k;
            if (k >= D) { incon = 1; continue; }
            for (int b = 0; b < (1 << n); b++) {
                Node ch; ch.k = k + 1;
                for (int i = 0; i < n; i++) ch.x[i] = nd0.x[i] | ((u128)((b >> i) & 1) << k);
                if (sys_eval_zero(&S, ch.x, k + 1)) {
                    if (sp >= STACK) return -1;
                    stk[sp++] = ch;
                }
            }
        }
        if (!incon) return 0;
    }
    return -1;
}

static int exists_exact(const Poly *f, int c, int Dmax, long budget) {
    static Sys S;
    S.m = 1; S.f[0] = *f;
    return sys_exists_exact(&S, c, Dmax, budget);
}

/* >= 0 exact mu; -(c+1) if the exact-order test at c was inconclusive (mu >= c proved);
 * -(cmax+2) if every c <= cmax was refuted (consistent with mu = infinity). */
static int mu_sub(const Poly *f, int cmax, int Dmax, long budget) {
    for (int c = 0; c <= cmax; c++) {
        int r = exists_exact(f, c, Dmax, budget);
        if (r == 1) return c;
        if (r == -1) return -(c + 1);
    }
    return -(cmax + 2);
}
static int mu_sys(const Sys *S, int cmax, int Dmax, long budget) {
    for (int c = 0; c <= cmax; c++) {
        int r = sys_exists_exact(S, c, Dmax, budget);
        if (r == 1) return c;
        if (r == -1) return -(c + 1);
    }
    return -(cmax + 2);
}
static int USE_SUB = 1;
static int MU(const Poly *f, int cmax, int Dmax, long budget) {
    return USE_SUB ? mu_sub(f, cmax, Dmax, budget) : mu(f, cmax, Dmax, budget);
}

static void print_poly(const Poly *f) {
    const char *v = "xyzwuv";
    for (int j = 0; j < f->nt; j++) {
        printf(j ? " + (" : "(");
        int first = 1;
        for (int b = 0; b < 128; b++)
            if ((f->c[j] >> b) & 1) { printf(first ? "t^%d" : "+t^%d", b); first = 0; }
        printf(")");
        for (int i = 0; i < f->n; i++)
            if (f->e[j][i]) printf("%c^%d", v[i], f->e[j][i]);
    }
}

static int mons[200][MAXN], nmons;
static void gen_mons(int n, int d) {
    nmons = 0;
    int e[MAXN] = {0};
    for (;;) {
        int s = 0;
        for (int i = 0; i < n; i++) s += e[i];
        if (s <= d) { memcpy(mons[nmons++], e, sizeof e); }
        int i = 0;
        while (i < n) { if (++e[i] <= d) break; e[i] = 0; i++; }
        if (i == n) break;
    }
}

static int CMAX(int h) { return 8 * (h + 1) + 8; }
static int DMAX(int h) { return 10 * (h + 2) + 20 > 110 ? 110 : 10 * (h + 2) + 20; }

static void sanity(void) {
    for (int h = 0; h <= 8; h++) {
        Poly f = {.n = 2, .nt = 2};
        f.e[0][0] = 1; f.c[0] = 1;
        f.e[1][1] = 2; f.c[1] = (u128)1 << h;
        finalize(&f);
        int r = mu(&f, 30, 80, 200000);
        if (r != h) { printf("sanity FAIL h=%d r=%d\n", h, r); exit(1); }
    }
    /* x^2 + t y^2 : only the zero point, mu = infinity */
    Poly g = {.n = 2, .nt = 2};
    g.e[0][0] = 2; g.c[0] = 1; g.e[1][1] = 2; g.c[1] = 2;
    finalize(&g);
    int r = mu(&g, 10, 40, 200000);
    if (r >= 0) { printf("sanity FAIL aniso r=%d\n", r); exit(1); }
    /* chain x = y^2, y = z^2, z = t  ->  as hypersurfaces we test x = t^4 w^4 (mu=4) */
    Poly k = {.n = 2, .nt = 2};
    k.e[0][0] = 1; k.c[0] = 1; k.e[1][1] = 4; k.c[1] = 16;
    finalize(&k);
    r = mu(&k, 30, 80, 200000);
    if (r != 4) { printf("sanity FAIL x=t^4y^4 r=%d\n", r); exit(1); }
    printf("sanity OK\n");
}

static uint64_t rs = 88172645463325252ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

int main(int argc, char **argv) {
    stk = malloc(sizeof(Node) * STACK);
    if (argc < 2) { fprintf(stderr, "usage: see source\n"); return 1; }
    if (getenv("MU_OLD")) USE_SUB = 0;
    if (!strcmp(argv[1], "evalsys")) {
        int n = atoi(argv[2]);
        static Sys S;
        S.m = 0;
        char *s = strdup(argv[3]);
        char *save1;
        for (char *eq = strtok_r(s, "|", &save1); eq; eq = strtok_r(NULL, "|", &save1)) {
            Poly *f = &S.f[S.m++];
            f->n = n; f->nt = 0;
            char *save2;
            for (char *tok = strtok_r(eq, ";", &save2); tok; tok = strtok_r(NULL, ";", &save2)) {
                char *p = tok;
                for (int i = 0; i < n; i++) f->e[f->nt][i] = (int)strtol(p, &p, 10);
                f->c[f->nt] = (u128)strtoull(p, &p, 10);
                f->nt++;
            }
            finalize(f);
        }
        long budget = argc > 4 ? atol(argv[4]) : 2000000;
        int cmax = argc > 5 ? atoi(argv[5]) : 60;
        int r = mu_sys(&S, cmax, 110, budget);
        if (r >= 0) printf("mu = %d (exact)\n", r);
        else if (-r - 1 > cmax) printf("no point with ord x1 <= %d (refuted; consistent with mu = infinity)\n", cmax);
        else printf("mu >= %d (lower bound only)\n", -r - 1);
        return 0;
    }
    if (!strcmp(argv[1], "sanity")) { sanity(); USE_SUB = 1; return 0; }
    if (!strcmp(argv[1], "sparse")) {
        /* mu2 sparse n d h K [budget] [binom]: f = sum of <= K monomials, coefficient t^a (a <= h);
           if binom=1 also allow coefficients t^a + t^b. f must involve x_1 (else mu in {0, inf}). */
        int n = atoi(argv[2]), d = atoi(argv[3]), h = atoi(argv[4]), K = atoi(argv[5]);
        long budget = argc > 6 ? atol(argv[6]) : 20000;
        int binom = argc > 7 ? atoi(argv[7]) : 0;
        gen_mons(n, d);
        u128 coefs[400]; int nc = 0;
        for (int a = 0; a <= h; a++) coefs[nc++] = (u128)1 << a;
        if (binom) for (int a = 0; a <= h; a++) for (int b = a + 1; b <= h; b++) coefs[nc++] = ((u128)1 << a) | ((u128)1 << b);
        int cm = CMAX(h);
        long hist[400] = {0}, total = 0, refuted = 0, incon = 0;
        int best = -1, bestlb = -1; Poly bestf, bestlbf;
        int idx[8], ci[8];
        for (int k = 1; k <= K; k++) {
            for (int i = 0; i < k; i++) idx[i] = i;
            for (;;) {
                int hasx = 0;
                for (int i = 0; i < k; i++) if (mons[idx[i]][0]) hasx = 1;
                if (hasx) {
                    for (int i = 0; i < k; i++) ci[i] = 0;
                    for (;;) {
                        Poly f = {.n = n, .nt = k};
                        for (int i = 0; i < k; i++) { memcpy(f.e[i], mons[idx[i]], sizeof mons[0]); f.c[i] = coefs[ci[i]]; }
                        finalize(&f);
                        total++;
                        int r = MU(&f, cm, DMAX(h), budget);
                        if (r >= 0) { hist[r]++; if (r > best) { best = r; bestf = f; } }
                        else if (-r - 1 >= cm + 1) refuted++;
                        else { incon++; if (-r - 1 > bestlb) { bestlb = -r - 1; bestlbf = f; } }
                        int i = 0;
                        while (i < k && ++ci[i] == nc) ci[i++] = 0;
                        if (i == k) break;
                    }
                }
                int i = k - 1;
                while (i >= 0 && idx[i] == nmons - k + i) i--;
                if (i < 0) break;
                idx[i]++;
                for (int j = i + 1; j < k; j++) idx[j] = idx[j - 1] + 1;
            }
        }
        printf("sparse n=%d d=%d h=%d K=%d binom=%d: total=%ld refuted=%ld inconclusive=%ld max exact mu=%d\n", n, d, h, K, binom, total, refuted, incon, best);
        printf("  exact histogram (tail):");
        for (int i = 0; i < 400; i++) if (hist[i] && i >= h - 2) printf(" %d:%ld", i, hist[i]);
        printf("\n  argmax f = "); if (best >= 0) print_poly(&bestf);
        if (bestlb >= 0) { printf("\n  largest inconclusive lb=%d f = ", bestlb); print_poly(&bestlbf); }
        printf("\n");
        return 0;
    }
    if (!strcmp(argv[1], "exhaust")) {
        int n = atoi(argv[2]), d = atoi(argv[3]), h = atoi(argv[4]);
        long budget = argc > 5 ? atol(argv[5]) : 20000;
        gen_mons(n, d);
        int bits = nmons * (h + 1);
        if (bits > 30) { fprintf(stderr, "too many (%d bits)\n", bits); return 1; }
        long hist[400] = {0}, lbhist[400] = {0}, refuted = 0, total = 0;
        int best = -1, bestlb = -1;
        Poly bestf, bestlbf;
        int cm = CMAX(h);
        for (uint64_t code = 1; code < (1ULL << bits); code++) {
            Poly f = {.n = n, .nt = nmons};
            for (int j = 0; j < nmons; j++) {
                memcpy(f.e[j], mons[j], sizeof mons[j]);
                f.c[j] = (code >> (j * (h + 1))) & ((1ULL << (h + 1)) - 1);
            }
            finalize(&f);
            total++;
            int r = MU(&f, cm, DMAX(h), budget);
            if (r >= 0) { hist[r]++; if (r > best) { best = r; bestf = f; } }
            else if (-r - 1 >= cm + 1) refuted++;
            else { int lb = -r - 1; lbhist[lb]++; if (lb > bestlb) { bestlb = lb; bestlbf = f; }
                   if (getenv("MU_LIST") && lbhist[lb] <= 3) { printf("  [inconclusive lb=%d] ", lb); print_poly(&f); printf("\n"); } }
        }
        printf("exhaust n=%d d=%d h=%d (sub=%d): total=%ld  refuted-up-to-%d=%ld  max exact mu=%d\n", n, d, h, USE_SUB, total, cm, refuted, best);
        printf("  exact histogram:");
        for (int i = 0; i < 400; i++) if (hist[i]) printf(" %d:%ld", i, hist[i]);
        printf("\n  inconclusive (mu>=lb) histogram:");
        for (int i = 0; i < 400; i++) if (lbhist[i]) printf(" %d:%ld", i, lbhist[i]);
        printf("\n  argmax exact f = ");
        if (best >= 0) print_poly(&bestf);
        if (bestlb >= 0) { printf("\n  largest inconclusive lb=%d f = ", bestlb); print_poly(&bestlbf); }
        printf("\n");
        return 0;
    }
    if (!strcmp(argv[1], "climb")) {
        int n = atoi(argv[2]), d = atoi(argv[3]), h = atoi(argv[4]);
        long iters = atol(argv[5]);
        rs ^= (uint64_t)atol(argv[6]) * 0x9E3779B97F4A7C15ULL;
        long budget = argc > 7 ? atol(argv[7]) : 20000;
        gen_mons(n, d);
        Poly cur = {.n = n, .nt = nmons};
        for (int j = 0; j < nmons; j++) { memcpy(cur.e[j], mons[j], sizeof mons[j]); cur.c[j] = (rnd() % 3 == 0) ? rnd() & ((1ULL << (h + 1)) - 1) : 0; }
        int curv = -1, best = -1;
        Poly bestf = cur;
        for (long it = 0; it < iters; it++) {
            Poly cand = {.n = n, .nt = nmons};
            /* cur may have been compacted; rebuild full table */
            for (int j = 0; j < nmons; j++) { memcpy(cand.e[j], mons[j], sizeof mons[j]); cand.c[j] = 0; }
            for (int j = 0; j < cur.nt; j++)
                for (int q = 0; q < nmons; q++)
                    if (!memcmp(cur.e[j], mons[q], sizeof(int) * MAXN)) cand.c[q] = cur.c[j];
            int nm = 1 + rnd() % 2;
            for (int z = 0; z < nm; z++) {
                int q = rnd() % nmons;
                if (rnd() % 2) cand.c[q] ^= (u128)1 << (rnd() % (h + 1));
                else cand.c[q] = rnd() & ((1ULL << (h + 1)) - 1);
            }
            finalize(&cand);
            if (!cand.nt) continue;
            int r = MU(&cand, CMAX(h), DMAX(h), budget);
            int v = r >= 0 ? r : -1;
            if (v >= curv || rnd() % 50 == 0) { cur = cand; curv = v; }
            if (v > best) { best = v; bestf = cand; }
        }
        printf("climb n=%d d=%d h=%d: max exact mu = %d   f = ", n, d, h, best);
        print_poly(&bestf);
        printf("\n");
        return 0;
    }
    if (!strcmp(argv[1], "eval")) {
        int n = atoi(argv[2]);
        Poly f = {.n = n, .nt = 0};
        char *s = strdup(argv[3]);
        for (char *tok = strtok(s, ";"); tok; tok = strtok(NULL, ";")) {
            char *p = tok;
            for (int i = 0; i < n; i++) f.e[f.nt][i] = (int)strtol(p, &p, 10);
            f.c[f.nt] = (u128)strtoull(p, &p, 10);
            f.nt++;
        }
        finalize(&f);
        long budget = argc > 4 ? atol(argv[4]) : 2000000;
        int r = MU(&f, 60, 110, budget);
        if (r >= 0) printf("mu = %d (exact)\n", r);
        else printf("mu >= %d (lower bound only)\n", -r - 1);
        return 0;
    }
    return 1;
}

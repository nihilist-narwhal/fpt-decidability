/*
 * mu3.c -- renormalising ("lazy Hensel tree") solver for the minimal order problem (p = 2).
 *          See next_phase/STRATEGY_PIVOT_MO.md and next_phase/E1_RESULTS.md.
 *
 *   mu(S) = min{ ord_t x_1 : x in F_2[[t]]^n, all equations of S vanish at x, x_1 != 0 }.
 *
 * For each c = 0, 1, 2, ... we decide whether there is an R-point with ord x_1 == c exactly:
 * substitute x_1 = t^c u (u a unit) and search the tree of residues:
 *
 *   node = system G over R (each equation stored with a known t-adic precision P, or exact);
 *   normalise: divide every equation by its t-content; Cartier descent on purely
 *              inseparable equations (g = A^2 + t B^2  <=>  A = B = 0 on R-points);
 *              drop exact zero equations; dedupe;
 *   residues:  only variables that occur in (G mod t) are branched on (lazy branching);
 *              at the root u is forced to have residue 1;
 *   certify:   (a) a residue a with G(a) == 0 mod t and Jacobian of (G mod t) of full rank m
 *                  at a  ==> Hensel lifts to an R-point  (EXISTS, proof);
 *              (b) every equation exact with zero constant term ==> x' = 0 is a point (EXISTS);
 *   refute:    no residue satisfies G mod t, at every leaf ==> no point (DEAD, proof:
 *              every R-point determines a path in this finitely branching tree);
 *   otherwise: depth / budget / precision exhaustion ==> INCONCLUSIVE (never silently dropped).
 *
 * Precision: coefficients are kept mod t^120; any truncation sets P = 120 and the subsequent
 * content divisions lower P; an equation that becomes 0 mod t^P with P finite is INCONCLUSIVE.
 *
 * Usage:
 *   mu3 sanity
 *   mu3 evalsys n "e.. c; e.. c | ..." [budget] [cmax]
 *   mu3 exhaust n d h [budget]           (all hypersurfaces f, s = x_1)
 *   mu3 sparse n d h K [budget] [binom]  (<= K monomials with coefficients t^a [or t^a + t^b])
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;
#define MAXN 6
#define MAXT 96
#define MAXM 8
#define PREC 120
#define EXACT 100000

static inline int ordt(u128 a) {
    if (!a) return 100000;
    uint64_t l = (uint64_t)a, h = (uint64_t)(a >> 64);
    if (l) return __builtin_ctzll(l);
    return 64 + __builtin_ctzll(h);
}
static inline int tdeg(u128 a) {
    uint64_t l = (uint64_t)a, h = (uint64_t)(a >> 64);
    if (h) return 127 - __builtin_clzll(h);
    if (l) return 63 - __builtin_clzll(l);
    return -1;
}
static inline u128 maskP(int P) { return P >= 128 ? ~(u128)0 : (((u128)1 << P) - 1); }

typedef struct {
    int n, nt, prec; /* prec = number of known t-adic digits of every coefficient, EXACT if exact */
    unsigned char e[MAXT][MAXN];
    u128 c[MAXT];
} Poly;
typedef struct { int m; Poly f[MAXM]; } Sys;

enum { DEAD = 0, EXISTS = 1, INCON = -1 };

static int add_term(Poly *g, const unsigned char *ex, u128 c) {
    for (int j = 0; j < g->nt; j++)
        if (!memcmp(g->e[j], ex, MAXN)) { g->c[j] ^= c; return 0; }
    if (g->nt >= MAXT) return -1;
    memcpy(g->e[g->nt], ex, MAXN);
    g->c[g->nt++] = c;
    return 0;
}
static void compact(Poly *g) {
    int k = 0;
    if (g->prec < EXACT) for (int j = 0; j < g->nt; j++) g->c[j] &= maskP(g->prec);
    for (int j = 0; j < g->nt; j++)
        if (g->c[j]) { if (k != j) { memcpy(g->e[k], g->e[j], MAXN); g->c[k] = g->c[j]; } k++; }
    g->nt = k;
}
/* truncate to PREC digits if needed */
static void cap(Poly *g) {
    for (int j = 0; j < g->nt; j++)
        if (tdeg(g->c[j]) >= PREC) { if (g->prec > PREC) g->prec = PREC; }
    if (g->prec < EXACT) for (int j = 0; j < g->nt; j++) g->c[j] &= maskP(g->prec);
}

/* x_i -> a + t x_i ; returns -1 on term overflow */
static int subst(Poly *g, int i, int a) {
    Poly r = {.n = g->n, .nt = 0, .prec = g->prec};
    for (int j = 0; j < g->nt; j++) {
        int e = g->e[j][i];
        for (int k = 0; k <= e; k++) {
            if ((k & e) != k) continue;          /* binom(e,k) odd (Lucas) */
            if (!a && k != e) continue;          /* a = 0: only t^e x^e */
            unsigned char ex[MAXN];
            memcpy(ex, g->e[j], MAXN);
            ex[i] = (unsigned char)k;
            u128 cc = g->c[j];
            if (k) {
                if (tdeg(cc) + k >= 127) { cc = (cc << k); if (r.prec > PREC) r.prec = PREC; }
                else cc <<= k;
            }
            if (add_term(&r, ex, cc)) return -1;
        }
    }
    cap(&r);
    compact(&r);
    *g = r;
    return 0;
}

/* divide by t-content; returns 1 ok, 0 exact zero (drop), -1 unknown (zero mod t^P) */
static int content_div(Poly *g) {
    compact(g);
    if (!g->nt) return g->prec >= EXACT ? 0 : -1;
    int e = 100000;
    for (int j = 0; j < g->nt; j++) { int o = ordt(g->c[j]); if (o < e) e = o; }
    if (e) {
        for (int j = 0; j < g->nt; j++) g->c[j] >>= e;
        if (g->prec < EXACT) g->prec -= e;
    }
    if (g->prec <= 0) return -1;
    return 1;
}
static int all_even(const Poly *g) {
    for (int j = 0; j < g->nt; j++)
        for (int i = 0; i < g->n; i++) if (g->e[j][i] & 1) return 0;
    return 1;
}
static int is_constant(const Poly *g) {
    for (int j = 0; j < g->nt; j++)
        for (int i = 0; i < g->n; i++) if (g->e[j][i]) return 0;
    return 1;
}
static u128 half_bits(u128 c, int odd) {
    u128 r = 0;
    for (int i = 0; 2 * i + odd < 128; i++) if ((c >> (2 * i + odd)) & 1) r |= (u128)1 << i;
    return r;
}
static int same_poly(const Poly *a, const Poly *b) {
    if (a->nt != b->nt || a->prec != b->prec) return 0;
    for (int j = 0; j < a->nt; j++) {
        int found = 0;
        for (int k = 0; k < b->nt; k++)
            if (!memcmp(a->e[j], b->e[k], MAXN)) { found = (a->c[j] == b->c[k]); break; }
        if (!found) return 0;
    }
    return 1;
}

/* returns DEAD if the system is visibly inconsistent, INCON on precision loss, EXISTS if no equations remain, else 2 */
static int normalise(Sys *S) {
    for (int it = 0; it < 200; it++) {
        int changed = 0;
        for (int q = 0; q < S->m; q++) {
            Poly *g = &S->f[q];
            int r = content_div(g);
            if (r < 0) return INCON;
            if (r == 0) { S->f[q] = S->f[--S->m]; q--; changed = 1; continue; }
            if (is_constant(g)) return DEAD; /* nonzero constant with unit content */
            if (all_even(g)) {
                Poly A = {.n = g->n, .nt = 0}, B = {.n = g->n, .nt = 0};
                A.prec = g->prec >= EXACT ? EXACT : (g->prec + 1) / 2;
                B.prec = g->prec >= EXACT ? EXACT : g->prec / 2;
                for (int j = 0; j < g->nt; j++) {
                    unsigned char ex[MAXN];
                    for (int i = 0; i < MAXN; i++) ex[i] = g->e[j][i] / 2;
                    add_term(&A, ex, half_bits(g->c[j], 0));
                    add_term(&B, ex, half_bits(g->c[j], 1));
                }
                if (B.prec <= 0 || A.prec <= 0) return INCON;
                *g = A;
                if (S->m >= MAXM) return INCON;
                S->f[S->m++] = B;
                changed = 1;
            }
        }
        /* dedupe */
        for (int q = 0; q < S->m; q++)
            for (int r = q + 1; r < S->m; r++)
                if (same_poly(&S->f[q], &S->f[r])) { S->f[r] = S->f[--S->m]; r--; changed = 1; }
        if (!changed) break;
    }
    return S->m ? 2 : EXISTS;
}

static long g_used, g_budget;

static int node(const Sys *S0, int depth, int D, int root) {
    if (++g_used > g_budget) return INCON;
    Sys *S = malloc(sizeof(Sys));
    *S = *S0;
    int r = normalise(S);
    if (r != 2) { free(S); return r; }
    int n = S->f[0].n, m = S->m;
    /* (b) exact point x' = 0 */
    if (!root) {
        int ok = 1;
        for (int q = 0; q < m && ok; q++) {
            if (S->f[q].prec < EXACT) { ok = 0; break; }
            for (int j = 0; j < S->f[q].nt; j++) {
                int cst = 1;
                for (int i = 0; i < n; i++) if (S->f[q].e[j][i]) cst = 0;
                if (cst) { ok = 0; break; }
            }
        }
        if (ok) { free(S); return EXISTS; }
    }
    /* variables visible mod t */
    int vis[MAXN] = {0}, V[MAXN], nv = 0;
    for (int q = 0; q < m; q++)
        for (int j = 0; j < S->f[q].nt; j++)
            if (S->f[q].c[j] & 1)
                for (int i = 0; i < n; i++) if (S->f[q].e[j][i]) vis[i] = 1;
    if (root) vis[0] = 1;
    for (int i = 0; i < n; i++) if (vis[i]) V[nv++] = i;
    int any_incon = 0;
    for (int b = 0; b < (1 << nv); b++) {
        int a[MAXN] = {0};
        for (int k = 0; k < nv; k++) a[V[k]] = (b >> k) & 1;
        if (root && a[0] != 1) continue;
        /* residues of equations and Jacobian mod t */
        int ok = 1;
        unsigned rowmask[MAXM] = {0};
        for (int q = 0; q < m && ok; q++) {
            int val = 0;
            for (int j = 0; j < S->f[q].nt; j++) {
                if (!(S->f[q].c[j] & 1)) continue;
                int mv = 1;
                for (int i = 0; i < n; i++) if (S->f[q].e[j][i] && !a[i]) { mv = 0; break; }
                val ^= mv;
                /* d/dx_i of monomial at a: e_i odd and all other factors nonzero, x_i^{e_i-1} nonzero */
                for (int i = 0; i < n; i++) {
                    int ei = S->f[q].e[j][i];
                    if (!(ei & 1)) continue;
                    int dv = 1;
                    for (int k = 0; k < n; k++) {
                        int ek = S->f[q].e[j][k] - (k == i);
                        if (ek && !a[k]) { dv = 0; break; }
                    }
                    if (dv) rowmask[q] ^= 1u << i;
                }
            }
            if (val) ok = 0;
        }
        if (!ok) continue;
        /* rank over F_2 */
        unsigned rows[MAXM];
        memcpy(rows, rowmask, sizeof rows);
        int rank = 0;
        for (int col = 0; col < n && rank < m; col++) {
            int piv = -1;
            for (int q = rank; q < m; q++) if (rows[q] >> col & 1) { piv = q; break; }
            if (piv < 0) continue;
            unsigned tmp = rows[piv]; rows[piv] = rows[rank]; rows[rank] = tmp;
            for (int q = 0; q < m; q++) if (q != rank && (rows[q] >> col & 1)) rows[q] ^= rows[rank];
            rank++;
        }
        if (rank == m) { free(S); return EXISTS; }
        if (depth >= D) { any_incon = 1; continue; }
        Sys *C = malloc(sizeof(Sys));
        *C = *S;
        int bad = 0;
        for (int q = 0; q < m && !bad; q++)
            for (int k = 0; k < nv; k++) if (subst(&C->f[q], V[k], a[V[k]])) { bad = 1; break; }
        int rr = bad ? INCON : node(C, depth + 1, D, 0);
        free(C);
        if (rr == EXISTS) { free(S); return EXISTS; }
        if (rr == INCON) any_incon = 1;
        if (g_used > g_budget) { free(S); return INCON; }
    }
    free(S);
    return any_incon ? INCON : DEAD;
}

/* does S have an R-point with ord x_1 == c exactly? */
static int exists_exact(const Sys *S0, int c, int Dmax, long budget) {
    Sys S = *S0;
    for (int q = 0; q < S.m; q++) {
        Poly *g = &S.f[q];
        int e = 1 << 30;
        for (int j = 0; j < g->nt; j++)
            if (g->c[j]) { int v = c * g->e[j][0] + ordt(g->c[j]); if (v < e) e = v; }
        for (int j = 0; j < g->nt; j++) {
            if (!g->c[j]) continue;
            int sh = c * g->e[j][0] - e;
            if (sh < 0) g->c[j] >>= -sh;
            else if (sh >= 128) { g->c[j] = 0; if (g->prec > PREC) g->prec = PREC; }
            else { if (tdeg(g->c[j]) + sh >= PREC && g->prec > PREC) g->prec = PREC; g->c[j] <<= sh; }
        }
        cap(g);
        compact(g);
    }
    int last = INCON;
    for (int D = 6; D <= Dmax; D = D * 2 > Dmax && D < Dmax ? Dmax : D * 2) {
        g_used = 0; g_budget = budget;
        last = node(&S, 0, D, 1);
        if (last != INCON) return last;
        if (g_used > g_budget) return INCON;
        if (D == Dmax) break;
    }
    return last;
}

/* >= 0 exact; -(c+1): inconclusive at c (mu >= c proved); -(cmax+2): refuted for all c <= cmax */
static int mu(const Sys *S, int cmax, int Dmax, long budget) {
    for (int c = 0; c <= cmax; c++) {
        int r = exists_exact(S, c, Dmax, budget);
        if (r == EXISTS) return c;
        if (r == INCON) return -(c + 1);
    }
    return -(cmax + 2);
}

/* ------------------------------------------------------------------ utilities */
static void print_poly(const Poly *f) {
    const char *v = "xyzwuv";
    for (int j = 0; j < f->nt; j++) {
        printf(j ? " + (" : "(");
        int first = 1;
        for (int b = 0; b < 128; b++)
            if ((f->c[j] >> b) & 1) { printf(first ? "t^%d" : "+t^%d", b); first = 0; }
        printf(")");
        for (int i = 0; i < f->n; i++) if (f->e[j][i]) printf("%c^%d", v[i], f->e[j][i]);
    }
}
static unsigned char mons[400][MAXN];
static int nmons;
static void gen_mons(int n, int d) {
    nmons = 0;
    int e[MAXN] = {0};
    for (;;) {
        int s = 0;
        for (int i = 0; i < n; i++) s += e[i];
        if (s <= d) { for (int i = 0; i < MAXN; i++) mons[nmons][i] = (unsigned char)e[i]; nmons++; }
        int i = 0;
        while (i < n) { if (++e[i] <= d) break; e[i] = 0; i++; }
        if (i == n) break;
    }
}
static int CMAX(int h) { return 4 * (h + 1) + 12; }
static int DMAX(int h) { int v = 8 * (h + 2) + 24; return v > 100 ? 100 : v; }

static Sys parse_sys(int n, const char *spec) {
    Sys S; S.m = 0;
    char *s = strdup(spec), *sv1;
    for (char *eq = strtok_r(s, "|", &sv1); eq; eq = strtok_r(NULL, "|", &sv1)) {
        Poly *f = &S.f[S.m++];
        memset(f, 0, sizeof *f);
        f->n = n; f->prec = EXACT;
        char *sv2;
        for (char *tok = strtok_r(eq, ";", &sv2); tok; tok = strtok_r(NULL, ";", &sv2)) {
            char *p = tok;
            unsigned char ex[MAXN] = {0};
            for (int i = 0; i < n; i++) ex[i] = (unsigned char)strtol(p, &p, 10);
            add_term(f, ex, (u128)strtoull(p, &p, 10));
        }
        compact(f);
    }
    free(s);
    return S;
}
static int run(int n, const char *spec, int cmax) {
    Sys S = parse_sys(n, spec);
    return mu(&S, cmax, 100, 2000000);
}
static void expect(int n, const char *spec, int want, const char *name) {
    int r = run(n, spec, 30);
    int ok = (want >= 0) ? (r == want) : (r == -(30 + 2));
    printf("  %-38s mu=%s%d  %s\n", name, r >= 0 ? "" : (r == -32 ? "refuted<=30:" : "lb "), r >= 0 ? r : -r - 1, ok ? "ok" : "FAIL");
    if (!ok) exit(1);
}
static void sanity(void) {
    char buf[256];
    for (int h = 0; h <= 8; h++) { sprintf(buf, "1 0 1; 0 2 %llu", 1ULL << h); expect(2, buf, h, "x = t^h y^2"); }
    expect(2, "2 0 1; 0 2 2", -1, "x^2 + t y^2 (anisotropic)");
    expect(2, "2 0 1; 1 1 1; 0 2 1", -1, "x^2 + xy + y^2 (anisotropic)");
    expect(2, "2 0 1; 0 2 3", -1, "x^2 + (1+t) y^2");
    expect(2, "0 0 1; 1 1 1; 0 2 1", 2, "1 + xy + y^2  (x = y + 1/y)");
    expect(2, "0 0 3; 2 0 3", 0, "(1+t)(1+x^2)  non-reduced");
    expect(2, "0 0 1; 2 0 1; 0 1 1; 1 1 1; 0 2 1", 0, "isolated singular point");
    expect(2, "0 0 16; 3 0 1", -1, "x^3 = t^4");
    expect(2, "0 0 32; 2 0 1", -1, "x^2 = t^5");
    expect(2, "1 0 1; 0 1 256; 0 2 256", 9, "x = t^8 (y + y^2)");
    expect(5, "1 0 0 0 0 1; 0 2 0 0 0 1|0 1 0 0 0 1; 0 0 2 0 0 1|0 0 1 0 0 1; 0 0 0 2 0 1|0 0 0 1 0 1; 0 0 0 0 2 1|0 0 0 0 1 1; 0 0 0 0 0 2", 16, "chain x1=x2^2,..,x5=t");
    printf("sanity OK\n");
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: see source\n"); return 1; }
    if (!strcmp(argv[1], "sanity")) { sanity(); return 0; }
    if (!strcmp(argv[1], "evalsys")) {
        int n = atoi(argv[2]);
        long budget = argc > 4 ? atol(argv[4]) : 2000000;
        int cmax = argc > 5 ? atoi(argv[5]) : 60;
        Sys S = parse_sys(n, argv[3]);
        int r = mu(&S, cmax, 100, budget);
        if (r >= 0) printf("mu = %d (exact)\n", r);
        else if (-r - 1 > cmax) printf("no point with ord x1 <= %d (refuted)\n", cmax);
        else printf("mu >= %d (inconclusive beyond)\n", -r - 1);
        return 0;
    }
    if (!strcmp(argv[1], "exhaust") || !strcmp(argv[1], "sparse")) {
        int sparse = !strcmp(argv[1], "sparse");
        int n = atoi(argv[2]), d = atoi(argv[3]), h = atoi(argv[4]);
        int K = sparse ? atoi(argv[5]) : 0;
        long budget = argc > 5 + sparse ? atol(argv[5 + sparse]) : 50000;
        int binom = sparse && argc > 7 ? atoi(argv[7]) : 0;
        gen_mons(n, d);
        int cm = CMAX(h), Dm = DMAX(h);
        long hist[400] = {0}, lbh[400] = {0}, total = 0, refuted = 0;
        int best = -1, bestlb = -1;
        Poly bestf, bestlbf;
        int listing = getenv("MU_LIST") != NULL;
        /* enumerators */
        u128 coefs[400]; int nc = 0;
        if (sparse) {
            for (int a = 0; a <= h; a++) coefs[nc++] = (u128)1 << a;
            if (binom) for (int a = 0; a <= h; a++) for (int b2 = a + 1; b2 <= h; b2++) coefs[nc++] = ((u128)1 << a) | ((u128)1 << b2);
        }
        int bits = nmons * (h + 1);
        if (!sparse && bits > 32) { fprintf(stderr, "too many\n"); return 1; }
        uint64_t code = 0;
        int k = 1, idx[8], ci[8];
        for (int i = 0; i < 8; i++) { idx[i] = i; ci[i] = 0; }
        for (;;) {
            Poly f; memset(&f, 0, sizeof f); f.n = n; f.prec = EXACT;
            if (!sparse) {
                if (++code >= (1ULL << bits)) break;
                for (int j = 0; j < nmons; j++) {
                    u128 c = (code >> (j * (h + 1))) & ((1ULL << (h + 1)) - 1);
                    if (c) add_term(&f, mons[j], c);
                }
            } else {
                /* advance (k, idx, ci) */
                static int started = 0;
                if (started) {
                    int i = 0;
                    while (i < k && ++ci[i] == nc) ci[i++] = 0;
                    if (i == k) {
                        int p = k - 1;
                        while (p >= 0 && idx[p] == nmons - k + p) p--;
                        if (p < 0) {
                            if (++k > K) break;
                            for (int q = 0; q < k; q++) idx[q] = q;
                        } else {
                            idx[p]++;
                            for (int q = p + 1; q < k; q++) idx[q] = idx[q - 1] + 1;
                        }
                        for (int q = 0; q < k; q++) ci[q] = 0;
                    }
                }
                started = 1;
                int hasx = 0;
                for (int i = 0; i < k; i++) if (mons[idx[i]][0]) hasx = 1;
                if (!hasx) continue;
                for (int i = 0; i < k; i++) add_term(&f, mons[idx[i]], coefs[ci[i]]);
            }
            int hasx = 0;
            for (int j = 0; j < f.nt; j++) if (f.e[j][0]) hasx = 1;
            if (!hasx && !sparse) continue; /* mu in {0, inf}: not informative */
            total++;
            Sys S; S.m = 1; S.f[0] = f;
            int r = mu(&S, cm, Dm, budget);
            if (r >= 0) { hist[r]++; if (r > best) { best = r; bestf = f; } }
            else if (-r - 1 > cm) refuted++;
            else {
                int lb = -r - 1;
                lbh[lb]++;
                if (lb > bestlb) { bestlb = lb; bestlbf = f; }
                if (listing && lbh[lb] <= 3) { printf("  [inconclusive lb=%d] ", lb); print_poly(&f); printf("\n"); }
            }
        }
        long incon = 0;
        for (int i = 0; i < 400; i++) incon += lbh[i];
        printf("%s n=%d d=%d h=%d%s: total=%ld exact=%ld refuted(<=%d)=%ld inconclusive=%ld  MAX EXACT mu=%d\n",
               sparse ? "sparse" : "exhaust", n, d, h, sparse ? (binom ? " K-binom" : " K-mono") : "", total,
               total - refuted - incon, cm, refuted, incon, best);
        printf("  exact histogram:");
        for (int i = 0; i < 400; i++) if (hist[i]) printf(" %d:%ld", i, hist[i]);
        if (incon) { printf("\n  inconclusive lb histogram:"); for (int i = 0; i < 400; i++) if (lbh[i]) printf(" %d:%ld", i, lbh[i]); }
        printf("\n  argmax: "); if (best >= 0) print_poly(&bestf);
        if (bestlb >= 0) { printf("\n  largest inconclusive (lb=%d): ", bestlb); print_poly(&bestlbf); }
        printf("\n");
        return 0;
    }
    return 1;
}

/* Attempt A1 in C: emits the same canonical tables as seed.py (see CANON.md).
 * Build: cc -O2 -std=c99 -o seed_c seed.c     Run: ./seed_c > tables.bin
 * The algorithm follows seed.py step for step; plain arithmetic stands in for
 * the Python version's equality-only definitions, which the byte comparison checks.
 */
#include <stdio.h>
#include <string.h>

static unsigned char out[8192];
static int n = 0;
static int cnt_pos;

static void put(int b) { out[n++] = (unsigned char)b; }
static void head(int tag, int count, int width) { put(tag); put(count >> 8); put(count & 255); put(width); }

static int cross(int x) { return 1 - x; }
static int call(int a, int b) { return (a || b) ? 1 : 0; }
static int eq(int a, int b) { return a == b; }
static int q(int d, int r) { return eq(cross(d), r); }
static int change(int b, int a) { return cross(eq(b, a)); }
static int direction(int b, int a) { return change(b, a) ? b : 2; }

static const int WIDTH[6] = {2, 2, 2, 2, 4, 2};   /* F S M O R D (ST05) */
static int WEIGHT[6];
static int POS[128][6];

static int index_of(const int *p) { int c = 0; for (int i = 0; i < 6; i++) c += p[i] * WEIGHT[i]; return c; }
static int gen(int g, int c) {                       /* mu: toggle D; nu: toggle O; sigma: clear M */
    int p[6]; memcpy(p, POS[c], sizeof p);
    if (g == 0) p[5] = 1 - p[5];
    else if (g == 1) p[3] = 1 - p[3];
    else p[2] = 0;
    return index_of(p);
}

static unsigned char EL[8][128];
static int nel = 0;
static int find_el(const unsigned char *e) { for (int i = 0; i < nel; i++) if (!memcmp(EL[i], e, 128)) return i; return -1; }

int main(void) {
    int x, y, d, r, i, j, c;
    for (i = 5, WEIGHT[5] = 1; i > 0; i--) WEIGHT[i - 1] = WEIGHT[i] * WIDTH[i];
    for (c = 0; c < 128; c++) { int rest = c; for (i = 0; i < 6; i++) { POS[c][i] = rest / WEIGHT[i]; rest %= WEIGHT[i]; } }

    head(1, 2, 1); for (x = 0; x < 2; x++) put(x);
    head(2, 2, 2); for (x = 0; x < 2; x++) { put(x); put(cross(x)); }
    head(3, 4, 3); for (x = 0; x < 2; x++) for (y = 0; y < 2; y++) { put(x); put(y); put(call(x, y)); }
    head(4, 4, 3); for (x = 0; x < 2; x++) for (y = 0; y < 2; y++) { put(x); put(y); put(eq(x, y)); }
    head(5, 4, 3); for (d = 0; d < 2; d++) for (r = 0; r < 2; r++) { put(d); put(r); put(q(d, r)); }
    head(6, 4, 3); i = 0; for (int cq = 0; cq < 2; cq++) for (d = 0; d < 2; d++) { put(i++); put(d); put(cross(cq)); }
    head(7, 4, 4); for (x = 0; x < 2; x++) for (y = 0; y < 2; y++) { put(x); put(y); put(change(x, y)); put(direction(x, y)); }
    head(8, 8, 3); for (i = 0; i < 4; i++) for (x = 0; x < 2; x++) { put(i); put(x); put(x ? (i & 1) : (i >> 1)); }
    head(9, 6, 3); for (i = 0; i < 6; i++) { put(i); put(WIDTH[i]); put(WEIGHT[i]); }
    head(10, 4, 3); for (i = 0; i < 4; i++) { put(i); put(i >> 1); put(i & 1); }
    head(11, 128, 7); for (c = 0; c < 128; c++) { put(c); for (i = 0; i < 6; i++) put(POS[c][i]); }
    head(12, 512, 0);
    head(13, 128, 4); for (c = 0; c < 128; c++) { put(c); put(gen(0, c)); put(gen(1, c)); put(gen(2, c)); }

    /* monoid: breadth-first closure from the identity, generators in order mu, nu, sigma */
    for (c = 0; c < 128; c++) EL[0][c] = (unsigned char)c;
    nel = 1;
    for (int qi = 0; qi < nel; qi++)
        for (int g = 0; g < 3; g++) {
            unsigned char e[128];
            for (c = 0; c < 128; c++) e[c] = (unsigned char)gen(g, EL[qi][c]);
            if (find_el(e) < 0) memcpy(EL[nel++], e, 128);
        }
    head(14, nel * nel, 3);
    for (i = 0; i < nel; i++) for (j = 0; j < nel; j++) {
        unsigned char e[128];
        for (c = 0; c < 128; c++) e[c] = EL[j][EL[i][c]];
        put(i); put(j); put(find_el(e));
    }
    static unsigned char pair[128][128];
    int npairs = 0;
    for (i = 0; i < nel; i++) for (c = 0; c < 128; c++) if (!pair[c][EL[i][c]]) { pair[c][EL[i][c]] = 1; npairs++; }
    head(15, npairs, 2);
    for (c = 0; c < 128; c++) for (x = 0; x < 128; x++) if (pair[c][x]) { put(c); put(x); }

    head(16, 8, 4); i = 0;
    for (r = 0; r < 4; r++) for (d = 0; d < 2; d++) {
        int m = 0; for (c = 0; c < 128; c++) if (POS[c][4] == r && POS[c][5] == d) m++;
        put(i++); put(r); put(d); put(m);
    }
    int label[128], changed = 1;
    for (c = 0; c < 128; c++) label[c] = c;
    while (changed) {
        changed = 0;
        for (c = 0; c < 128; c++) for (int g = 0; g < 3; g++) {
            int t = gen(g, c), m = label[c] < label[t] ? label[c] : label[t];
            if (label[c] != m || label[t] != m) { label[c] = label[t] = m; changed = 1; }
        }
    }
    int nst = 0; for (c = 0; c < 128; c++) if (label[c] == c) nst++;
    head(17, nst, 9); i = 0;
    for (int k = 0; k < 128; k++) if (label[k] == k) { put(i++); for (c = 0; c < 128; c++) if (label[c] == k) put(c); }
    head(18, 4, 2); for (i = 0; i < 4; i++) { put(i); put(1); }
    put(0);
    fwrite(out, 1, (size_t)n, stdout);
    (void)cnt_pos;
    return 0;
}

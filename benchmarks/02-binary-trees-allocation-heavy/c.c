// Allocation-heavy: builds and frees millions of small tree nodes (malloc/free).
#include <stdio.h>
#include <stdlib.h>
typedef struct node { struct node *l, *r; } node;
static node *make(int d) { node *n = malloc(sizeof *n); if (d > 0) { n->l = make(d - 1); n->r = make(d - 1); } else n->l = n->r = NULL; return n; }
static long check(node *n) { return 1 + (n->l ? check(n->l) + check(n->r) : 0); }
static void del(node *n) { if (n->l) { del(n->l); del(n->r); } free(n); }
int main(int argc, char **argv) {
    int N = argc > 1 ? atoi(argv[1]) : 16;
    node *s = make(N + 1); long stretch = check(s); del(s);
    node *lng = make(N); long total = 0;
    for (int d = 4; d <= N; d += 2) { long it = 1L << (N - d + 4); for (long i = 0; i < it; i++) { node *t = make(d); total += check(t); del(t); } }
    printf("stretch=%ld total=%ld long=%ld\n", stretch, total, check(lng)); del(lng); return 0;
}

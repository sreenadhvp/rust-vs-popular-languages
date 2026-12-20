#include <cstdio>
#include <cstdlib>
#include <memory>
struct Node { std::unique_ptr<Node> l, r; };
static std::unique_ptr<Node> make(int d) { auto n = std::make_unique<Node>(); if (d > 0) { n->l = make(d - 1); n->r = make(d - 1); } return n; }
static long check(const Node &n) { return 1 + (n.l ? check(*n.l) + check(*n.r) : 0); }
int main(int argc, char **argv) {
    int N = argc > 1 ? std::atoi(argv[1]) : 16;
    long stretch = check(*make(N + 1));
    auto lng = make(N); long total = 0;
    for (int d = 4; d <= N; d += 2) { long it = 1L << (N - d + 4); for (long i = 0; i < it; i++) total += check(*make(d)); }
    std::printf("stretch=%ld total=%ld long=%ld\n", stretch, total, check(*lng));
}

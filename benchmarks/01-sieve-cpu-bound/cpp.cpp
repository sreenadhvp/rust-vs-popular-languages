#include <cstdio>
#include <cstdlib>
#include <vector>
int main(int argc, char **argv) {
    long n = argc > 1 ? std::atol(argv[1]) : 50000000;
    std::vector<unsigned char> p(n + 1, 1); p[0] = p[1] = 0;
    for (long i = 2; i * i <= n; i++) if (p[i]) for (long j = i * i; j <= n; j += i) p[j] = 0;
    long c = 0; for (long i = 0; i <= n; i++) c += p[i];
    std::printf("%ld\n", c);
}

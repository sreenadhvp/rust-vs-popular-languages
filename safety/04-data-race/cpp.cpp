#include <cstdio>
#include <thread>
#include <vector>
constexpr int N = 1000000;
long counter = 0;
int main() {
    std::vector<std::thread> ts;
    for (int i = 0; i < 4; i++) ts.emplace_back([] { for (int j = 0; j < N; j++) counter++; });
    for (auto &t : ts) t.join();
    std::printf("C++    : expected 4000000, got %ld%s\n", counter, counter == 4L * N ? "" : "   <- lost updates");
}

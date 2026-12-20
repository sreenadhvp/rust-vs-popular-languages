#include <cstdio>
#include <cstring>
static const char *find_user(const char *n) { return std::strcmp(n, "alice") == 0 ? "alice@example.com" : nullptr; }
int main() {
    const char *email = find_user("bob");
    std::printf("C++    : using result without a check...\n"); std::fflush(stdout);
    std::printf("%zu\n", std::strlen(email));   // segfault
}

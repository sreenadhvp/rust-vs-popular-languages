// C++: classic modern-C++ use-after-free: a reference into a vector that then grows.
// Compiles cleanly. Only a special AddressSanitizer build catches it at runtime.
#include <cstdio>
#include <string>
#include <vector>
int main() {
    std::vector<std::string> roles{"guest"};
    const std::string& first = roles[0];      // reference into the vector's buffer
    for (int i = 0; i < 100; i++) roles.push_back("admin");   // buffer reallocated -> reference dangles
    std::printf("C++    : dangling reference reads \"%.16s\"   <- undefined behaviour\n", first.c_str());
}

// C++: std::array::operator[] is unchecked too; .at() would check, but it is opt-in.
#include <array>
#include <cstdio>
#include <cstring>
struct Account { std::array<char, 8> username; std::array<char, 16> password; };
int main() {
    Account a{};
    std::memcpy(a.username.data(), "alice\0\0\0", 8);
    std::strcpy(a.password.data(), "hunter2-secret");
    std::printf("C++    : ");
    for (int i = 0; i < 24; i++) { char ch = a.username[i]; std::putchar(ch ? ch : '.'); }
    std::printf("   <- password leaked, no error\n");
}

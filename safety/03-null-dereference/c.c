#include <stdio.h>
#include <string.h>
static const char *find_user(const char *n) { return strcmp(n, "alice") == 0 ? "alice@example.com" : NULL; }
int main(void) {
    const char *email = find_user("bob");
    printf("C      : using result without a check...\n"); fflush(stdout);
    printf("%zu\n", strlen(email));   // segfault
    return 0;
}

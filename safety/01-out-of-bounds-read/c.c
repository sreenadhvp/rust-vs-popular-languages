// C: reading past a buffer silently leaks the neighbouring password (CWE-125).
#include <stdio.h>
#include <string.h>
struct account { char username[8]; char password[16]; };
int main(void) {
    struct account a;
    memcpy(a.username, "alice\0\0\0", 8);
    strcpy(a.password, "hunter2-secret");
    printf("C      : ");
    for (int i = 0; i < 24; i++) { char ch = a.username[i]; putchar(ch ? ch : '.'); }
    printf("   <- password leaked, no error\n");
    return 0;
}

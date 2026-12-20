// C: a freed pointer is reused -> "guest" session reads as "admin" (CWE-416).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { char role[16]; } session;
int main(void) {
    session *user = malloc(sizeof *user);
    strcpy(user->role, "guest");
    free(user);
    session *other = malloc(sizeof *other);
    strcpy(other->role, "admin");
    printf("C      : role of freed 'guest' session = \"%s\"%s\n", user->role,
           strcmp(user->role, "admin") == 0 ? "   <- privilege escalation" : "   <- undefined behaviour");
    free(other);
    return 0;
}

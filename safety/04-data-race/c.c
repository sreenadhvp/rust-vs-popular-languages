#include <pthread.h>
#include <stdio.h>
#define N 1000000
static long counter = 0;
static void *work(void *a) { (void)a; for (int i = 0; i < N; i++) counter++; return NULL; }
int main(void) {
    pthread_t t[4];
    for (int i = 0; i < 4; i++) pthread_create(&t[i], NULL, work, NULL);
    for (int i = 0; i < 4; i++) pthread_join(t[i], NULL);
    printf("C      : expected 4000000, got %ld%s\n", counter, counter == 4L * N ? "" : "   <- lost updates");
    return 0;
}

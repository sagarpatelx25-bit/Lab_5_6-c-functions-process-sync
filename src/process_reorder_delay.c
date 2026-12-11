#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <time.h>
#include <unistd.h>
#include <sys/wait.h>

static void sleep_ms(long ms) {
    struct timespec ts;
    ts.tv_sec = ms / 1000;
    ts.tv_nsec = (ms % 1000) * 1000000L;
    nanosleep(&ts, NULL);
}

static void worker(int id, int a, int b, long delay_ms) {
    sleep_ms(delay_ms);
    printf("[Child %d] %d + %d = %d (after %ld ms delay)\n", id, a, b, a + b, delay_ms);
    fflush(stdout);
}

int main(void) {
    long delays[3] = {30, 5, 15};
    int pairs[3][2] = {{10, 5}, {50, 25}, {100, 200}};

    printf("[Parent] Spawning children with staggered delays...\n");
    fflush(stdout);

    for (int i = 0; i < 3; i++) {
        pid_t pid = fork();
        if (pid < 0) {
            perror("fork");
            return 1;
        }
        if (pid == 0) {
            worker(i + 1, pairs[i][0], pairs[i][1], delays[i]);
            _exit(0);
        }
    }

    for (int i = 0; i < 3; i++) {
        wait(NULL);
    }
    printf("[Parent] All delayed children finished.\n");
    return 0;
}

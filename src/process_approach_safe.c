#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

void calculate_sum(int a, int b, int id) {
    int total = a + b;
    printf("[Child Process %d | PID %d] Math: %d + %d = %d\n", id, getpid(), a, b, total);
    fflush(stdout);
}

int main(void) {
    int pairs[3][2] = {{10, 5}, {50, 25}, {100, 200}};
    pid_t pids[3];

    printf("[Parent Process | PID %d] Forking 3 children safely...\n\n", getpid());
    fflush(stdout);

    for (int i = 0; i < 3; i++) {
        pids[i] = fork();
        if (pids[i] < 0) {
            perror("fork failed");
            return 1;
        }
        if (pids[i] == 0) {
            calculate_sum(pairs[i][0], pairs[i][1], i + 1);
            _exit(0);
        }
    }

    for (int i = 0; i < 3; i++) {
        int status = 0;
        pid_t done = waitpid(pids[i], &status, 0);
        if (done > 0 && WIFEXITED(status)) {
            printf("[Parent] Reaped Child %d (PID %d) with exit code %d\n",
                   i + 1, done, WEXITSTATUS(status));
        }
    }

    printf("\n[Parent Process] All children finished and reaped safely. Exiting.\n");
    return 0;
}

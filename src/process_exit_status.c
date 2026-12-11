#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int codes[3] = {0, 2, 0};
    pid_t pids[3];

    for (int i = 0; i < 3; i++) {
        fflush(stdout);
        pids[i] = fork();
        if (pids[i] < 0) {
            perror("fork");
            return 1;
        }
        if (pids[i] == 0) {
            printf("[Child %d] Exiting with status %d\n", i + 1, codes[i]);
            _exit(codes[i]);
        }
    }

    for (int i = 0; i < 3; i++) {
        int status = 0;
        waitpid(pids[i], &status, 0);
        if (WIFEXITED(status)) {
            printf("[Parent] Child %d exited cleanly -> code %d\n", i + 1, WEXITSTATUS(status));
        }
    }
    return 0;
}

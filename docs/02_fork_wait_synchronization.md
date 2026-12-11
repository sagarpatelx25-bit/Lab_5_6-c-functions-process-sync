# Process Creation (`fork`), Isolation and Waiting (`wait`)

## 1. `fork()` Basics
- `fork()` asks the Linux kernel to clone the current process.
- Memory uses Copy-on-Write (CoW): pages are shared read-only until one process writes to them.
- Return values:
  - `0` inside the child process.
  - Child PID (positive integer) inside the parent process.
  - `-1` if `fork()` fails.

## 2. Why Children Must Exit Early
In `process_approach.c`, three `fork()` calls run one after another. Each child runs inside `if (pid == 0)` and returns `0` immediately. Without that early exit, Child 1 would hit the later `fork()` calls too, creating `2^3 = 8` processes instead of `1 + 3 = 4`.

## 3. Why the Parent Calls `wait(NULL)` Three Times
1. It stops the parent from printing `"All children finished their work. Exiting."` before all children are done.
2. It reaps finished children from the process table so no defunct (`Z`) zombie entries stay behind.

## 4. Safer Pattern (`process_approach_safe.c`)
- Check `fork() < 0` and report errors with `perror()`.
- Call `fflush(stdout)` before `fork()` so buffered lines do not print twice when output is piped.
- Use `waitpid(pid, &status, 0)` with `WIFEXITED` and `WEXITSTATUS` to inspect exit codes.
- Exit children with `_exit(0)` to avoid double-flushing inherited stdio buffers.

# Stdio Buffering Issue With `fork()`

- On a normal terminal (TTY), `stdout` is line-buffered, so `\n` flushes right away.
- When output is piped or redirected (for example `./process_approach | cat`), `stdout` becomes block-buffered (4 KB or 8 KB).
- Calling `printf()` before `fork()` without `fflush(stdout)` keeps that text inside the buffer, and every child inherits a copy of it, so the line can print multiple times.
- Fix: call `fflush(stdout)` before `fork()` and exit children with `_exit(0)`.

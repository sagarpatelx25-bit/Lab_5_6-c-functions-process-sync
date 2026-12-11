# Limitations, Reflection and References (Labs 5 and 6)

## Limitations Found
1. Missing `fork() < 0` check in `process_approach.c` (added in `process_approach_safe.c`).
2. Buffered stdout duplication when output is piped across `fork()` (fixed with `fflush(stdout)` and `_exit(0)`).
3. Very short workload finishes too quickly on an idle CPU (shown with staggered delays in `process_reorder_delay.c`).
4. `wait(NULL)` ignores each child's exit code (checked with `waitpid()` and `WEXITSTATUS()` in `process_exit_status.c` and `process_approach_safe.c`).

## References
- Arpaci-Dusseau, R.H. & Arpaci-Dusseau, A.C. (2018) *Operating Systems: Three Easy Pieces*. https://pages.cs.wisc.edu/~remzi/OSTEP/
- GNU Project (2026) *Using the GNU Compiler Collection (GCC)*. https://gcc.gnu.org/onlinedocs/gcc.pdf
- Kernighan, B.W. & Ritchie, D.M. (1988) *The C Programming Language*, 2nd edn.
- Kerrisk, M. (2026a) `fork(2)`: https://man7.org/linux/man-pages/man2/fork.2.html
- Kerrisk, M. (2026b) `wait(2) / waitpid(2)`: https://man7.org/linux/man-pages/man2/waitpid.2.html

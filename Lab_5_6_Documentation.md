# ST5039CMD Lab 5 and Lab 6 Notes

Course: ST5039CMD Programming and Operating Systems
Student: Sagar Patel (250415)
Lecturer: Rupak Rajbanshi
Date: 11 December 2026
Files: [PDF Report](ST5039CMD_Lab5_Lab6_Report_Sagar_Patel_250415.pdf) | [HTML Version](Lab_5_6_Documentation.html)

## Summary

| Lab | Files | Topic | Main Finding |
|---|---|---|---|
| Lab 5 | `type1.c` to `type4.c` | 4 C function signatures | `void` blocks unexpected arguments or return values; Type 4 (`int add(int a, int b)`) is easiest to reuse because it keeps math separate from `printf()`. |
| Lab 6 | `process_approach.c`, `process_approach_safe.c` | `fork()` and `wait()` / `waitpid()` | Children can finish in any order (`21x 1->2->3`, `3x 1->3->2`, `1x 2->1->3` on WSL), and the parent always prints last (`25/25`). |

## Lab 5: C Function Types

| Type | Signature | Output | How It Works |
|---|---|---|---|
| Type 1 | `void print_something(void)` | `No arguments and No return!` | Takes nothing and returns nothing; just prints text. |
| Type 2 | `int get_fixed_number(void)` | `Got: 42` | Takes nothing and returns `42` in `%eax/%rax`. |
| Type 3 | `void print_sum(int a, int b)` | `Sum is: 8` | Receives copies of `5` and `3` in `%edi, %esi` and prints directly. |
| Type 4 | `int add(int a, int b)` | `Result: 8` | Receives copies of `5` and `3` and returns `8` to `main()`. |

## Lab 6: Process Creation and Synchronization

![Process Pipeline and Synchronization Model](assets/process_pipeline_diagram.jpg)

1. `fork()` makes 3 child processes (copy-on-write memory pages).
2. Each child runs inside `if (pid == 0)` and returns `0` right away, so it does not run the later `fork()` calls. That keeps the total at 4 processes (1 parent + 3 children).
3. Three `wait(NULL)` calls make the parent wait until all 3 children finish and clean up their process table entries (no zombie processes).
4. Running 25 times in WSL gave `1->2->3` (21 runs), `1->3->2` (3 runs), and `2->1->3` (1 run). The parent printed last in all 25 runs.

## Limitations and Fixes
- `process_approach.c` does not check `fork() < 0` (`process_approach_safe.c` adds `perror`).
- Redirecting stdout without `fflush(stdout)` can duplicate the header line across forked children (`process_approach_safe.c` calls `fflush(stdout)` and `_exit(0)`).
- A single addition finishes very fast on an idle CPU (`process_reorder_delay.c` adds small delays to show reordering clearly).
- `wait(NULL)` drops child exit codes (`process_approach_safe.c` and `process_exit_status.c` use `waitpid()` with `WIFEXITED` and `WEXITSTATUS`).

## References
- Arpaci-Dusseau, R.H. & Arpaci-Dusseau, A.C. (2018) *Operating Systems: Three Easy Pieces*. https://pages.cs.wisc.edu/~remzi/OSTEP/
- GNU Project (2026) *Using the GNU Compiler Collection (GCC)*. https://gcc.gnu.org/onlinedocs/gcc.pdf
- Kernighan, B.W. & Ritchie, D.M. (1988) *The C Programming Language*, 2nd edn.
- Kerrisk, M. (2026a) `fork(2)` Linux Manual Page. https://man7.org/linux/man-pages/man2/fork.2.html
- Kerrisk, M. (2026b) `wait(2) / waitpid(2)` Linux Manual Page. https://man7.org/linux/man-pages/man2/waitpid.2.html

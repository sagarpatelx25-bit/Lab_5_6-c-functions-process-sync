# Lab 5 and Lab 6 Report: C Functions, Process Creation and Synchronization

Module: ST5039CMD Programming and Operating Systems
Student: Sagar Patel (250415)
Lecturer: Rupak Rajbanshi
Date: 11 December 2026
Related Files: [README.md](README.md) | [ST5039CMD_Lab5_Lab6_Report_Sagar_Patel_250415.pdf](ST5039CMD_Lab5_Lab6_Report_Sagar_Patel_250415.pdf) | [Lab_5_6_Documentation.html](Lab_5_6_Documentation.html)

## 1. Introduction and Objectives
Lab 5 tests all four C function categories based on whether they take arguments and return a value. Lab 6 extends function calls to multi-processing by using POSIX `fork()` to run `calculate_sum()` in three separate child processes and synchronizing them with three `wait(NULL)` calls.

## 2. Environment
- OS: Linux x86-64 (Debian 12 GCC 12.2.0 in PDF report; Kali WSL GCC for repo screenshots)
- Headers: `<stdio.h>`, `<unistd.h>`, `<sys/wait.h>`, `<time.h>`

## 3. Procedure and Observations
### Lab 5 (`type1.c` to `type4.c`)
- Type 1 (`void print_something(void)`) printed `No arguments and No return!` with no inputs or outputs.
- Type 2 (`int get_fixed_number(void)`) returned `42` to `main()`, which printed `Got: 42`.
- Type 3 (`void print_sum(int a, int b)`) received copies of `5` and `3` and printed `Sum is: 8` inside the callee.
- Type 4 (`int add(int a, int b)`) returned `8` to `main()`, making it the most reusable design.

### Lab 6 (`process_approach.c`)
- Each child ran inside `if (pid == 0)` and returned `0` immediately so it would not execute later `fork()` calls (keeping total processes at 4 instead of 8).
- Running 25 times in WSL showed non-deterministic child ordering: `1 -> 2 -> 3` (21 runs), `1 -> 3 -> 2` (3 runs), `2 -> 1 -> 3` (1 run). The single screenshot capture printed `Child 2 -> Child 1 -> Child 3`.
- In all 25/25 runs, the parent printed its exit line last thanks to the three `wait(NULL)` calls.

Terminal captures and the process pipeline diagram are in `assets/` and linked in [README.md](README.md).

## 4. Limitations and Fixes
- Baseline `process_approach.c` does not check `fork() < 0`, does not call `fflush(stdout)` before `fork()`, and discards child exit codes with `wait(NULL)`.
- `src/process_approach_safe.c` fixes all three using error checking, `fflush(stdout)`, `_exit(0)`, and `waitpid()`.
- `src/process_exit_status.c` demonstrates reading non-zero exit codes, and `src/process_reorder_delay.c` adds small delays to show out-of-order completion clearly.

## 5. Conclusion
Lab 5 clarified how C function signatures control data flow and reuse, and Lab 6 showed how `fork()` runs tasks concurrently while `wait()` / `waitpid()` synchronizes termination and cleans up child processes.

## 6. References
- Arpaci-Dusseau, R.H. & Arpaci-Dusseau, A.C. (2018) *Operating Systems: Three Easy Pieces*. https://pages.cs.wisc.edu/~remzi/OSTEP/
- GNU Project (2026) *Using the GNU Compiler Collection (GCC)*. https://gcc.gnu.org/onlinedocs/gcc.pdf
- Kernighan, B.W. & Ritchie, D.M. (1988) *The C Programming Language*, 2nd edn.
- Kerrisk, M. (2026a) `fork(2)`: https://man7.org/linux/man-pages/man2/fork.2.html
- Kerrisk, M. (2026b) `wait(2) / waitpid(2)`: https://man7.org/linux/man-pages/man2/waitpid.2.html

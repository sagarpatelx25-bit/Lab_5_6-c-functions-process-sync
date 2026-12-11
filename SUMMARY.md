# Summary: Lab 5 and Lab 6 - C Functions, `fork()` and `wait()`

Module: ST5039CMD Programming and Operating Systems
Student: Sagar Patel (250415)
Lecturer: Rupak Rajbanshi
Date: 11 December 2026

## What This Lab Covers
- **Lab 5:** The four combinations of C function arguments and return values (`type1.c` to `type4.c`).
- **Lab 6:** Cloning processes with `fork()`, running a helper function concurrently across 3 child processes, and waiting with `wait(NULL)` (`process_approach.c`).

## Results at a Glance

| File | Signature / Syscalls | Output / Result |
|---|---|---|
| `src/type1.c` | `void print_something(void)` | `No arguments and No return!` |
| `src/type2.c` | `int get_fixed_number(void)` | `Got: 42` |
| `src/type3.c` | `void print_sum(int a, int b)` | `Sum is: 8` |
| `src/type4.c` | `int add(int a, int b)` | `Result: 8` |
| `src/process_approach.c` | `fork()` x 3, `wait(NULL)` x 3 | 3 child sums + parent exits last in 25/25 runs |
| `src/process_approach_safe.c` | `fork()`, `fflush()`, `waitpid()` | Checks `fork() < 0` and prints each child's exit code |

## 25-Run Order Check (Lab 6)
- WSL Kali Linux: `1 -> 2 -> 3` (21 runs), `1 -> 3 -> 2` (3 runs), `2 -> 1 -> 3` (1 run). Parent last: 25/25.
- Debian 12 PDF report run: `1 -> 2 -> 3` (25 idle runs). Parent last: 25/25.

## Key Takeaway
Type 4 functions are the easiest to reuse because they separate calculation from printing. With `fork()`, the OS scheduler controls child finish order, while `wait()` / `waitpid()` keeps the parent waiting and prevents zombie processes.

# Lab 5 and Lab 6: C Functions, Process Creation and Synchronization

Module: ST5039CMD Programming and Operating Systems
Student: Sagar Patel (250415)
Lecturer: Rupak Rajbanshi
Date: 11 December 2026

This repo has my C programs, GCC terminal outputs, notes, and submitted report for Lab 5 (four types of C functions) and Lab 6 (creating parallel child processes with `fork()` and waiting with `wait()`).

## Files and Reports
- PDF report (11 pages): [ST5039CMD_Lab5_Lab6_Report_Sagar_Patel_250415.pdf](ST5039CMD_Lab5_Lab6_Report_Sagar_Patel_250415.pdf)
- HTML version: [Lab_5_6_Documentation.html](Lab_5_6_Documentation.html)
- Markdown notes: [Lab_5_6_Documentation.md](Lab_5_6_Documentation.md)

## Quick Summary

### Lab 5: Four Types of C Functions

| Type | File | Function Signature | Arguments | Return Value | Output | When to Use |
|---|---|---|---|---|---|---|
| Type 1 | `src/type1.c` | `void print_something(void)` | No | No | `No arguments and No return!` | Printing fixed text, menus, banners |
| Type 2 | `src/type2.c` | `int get_fixed_number(void)` | No | Yes (`int`) | `Got: 42` | Returning constants or simple values |
| Type 3 | `src/type3.c` | `void print_sum(int a, int b)` | Yes | No | `Sum is: 8` | Taking input and printing directly |
| Type 4 | `src/type4.c` | `int add(int a, int b)` | Yes | Yes (`int`) | `Result: 8` | Calculations you want to reuse in `main()` |

### Lab 6: `fork()` and `wait()`

| File | System Calls Used | What It Does | Notes |
|---|---|---|---|
| `src/process_approach.c` | `fork()`, `wait(NULL)` | Spawns 3 child processes to calculate `10+5`, `50+25`, and `100+200`, then waits for all 3 | Original lab code from `OS_6_lab.pdf` |
| `src/process_approach_safe.c` | `fork()`, `waitpid()`, `_exit()` | Same 3 calculations, plus checks `fork() < 0`, calls `fflush(stdout)`, and prints each child's exit code | Safer version based on lab limitations |
| `src/process_exit_status.c` | `fork()`, `waitpid()` | Shows reading non-zero child exit status with `WIFEXITED` and `WEXITSTATUS` | Extra test |
| `src/process_reorder_delay.c` | `fork()`, `nanosleep()`, `wait()` | Adds small delays (`30ms`, `5ms`, `15ms`) so out-of-order finishing is easy to see | Extra test |

## Flow Diagram (Lab 6)

![Process Pipeline and Synchronization Model](assets/process_pipeline_diagram.jpg)

```
                     [ Parent: main() ]
                             |
              printf("Forking children...")
                             |
                     fork() x 3 calls
         +-------------------+-------------------+
         |                   |                   |
   [pid1 == 0]         [pid2 == 0]         [pid3 == 0]
calculate_sum(10,5,1) calculate_sum(50,25,2) calculate_sum(100,200,3)
   10 + 5 = 15         50 + 25 = 75       100 + 200 = 300
    return 0            return 0            return 0
         |                   |                   |
         +-------------------+-------------------+
                             |
                   wait(NULL) x 3 calls
                             |
           printf("All children finished...")
                             |
                         return 0
```

## Terminal Outputs

### Lab 5 Type 1: No Arguments, No Return (`src/type1.c`)
![Lab 5 Type 1](assets/screenshots/raw/01_lab5_type1.png)

### Lab 5 Type 2: No Arguments, With Return (`src/type2.c`)
![Lab 5 Type 2](assets/screenshots/raw/02_lab5_type2.png)

### Lab 5 Type 3: With Arguments, No Return (`src/type3.c`)
![Lab 5 Type 3](assets/screenshots/raw/03_lab5_type3.png)

### Lab 5 Type 4: With Arguments, With Return (`src/type4.c`)
![Lab 5 Type 4](assets/screenshots/raw/04_lab5_type4.png)

### Lab 6: `src/process_approach.c`
![Lab 6 process_approach](assets/screenshots/raw/05_lab6_process_approach.png)

In this run, the children printed in the order `Child 2 -> Child 1 -> Child 3`, and the parent still printed last because of the three `wait(NULL)` calls.

### Lab 6: `src/process_approach_safe.c`
![Lab 6 process_approach_safe](assets/screenshots/raw/06_lab6_process_approach_safe.png)

### Lab 6: 25-Run Order Check
![Lab 6 25-Run Check](assets/screenshots/raw/07_lab6_reordering_25runs.png)

- On WSL Kali Linux (25 runs): `1 -> 2 -> 3` happened 21 times, `1 -> 3 -> 2` happened 3 times, `2 -> 1 -> 3` happened 1 time. Parent exited last in 25/25 runs.
- On Debian 12 in the PDF report (25 runs): all 25 idle runs printed `1 -> 2 -> 3`, and the parent exited last in 25/25 runs.

## How to Build and Run

```bash
make all
make run
make test_reorder
make clean
```

You can also run the helper scripts:

```bash
chmod +x scripts/run_all.sh scripts/benchmark_reorder.sh scripts/check_zombies.sh
./scripts/run_all.sh
./scripts/benchmark_reorder.sh 25
./scripts/check_zombies.sh
```

## Notes
- [Lab_5_6_Documentation.md](Lab_5_6_Documentation.md)
- [docs/01_c_function_classification.md](docs/01_c_function_classification.md)
- [docs/02_fork_wait_synchronization.md](docs/02_fork_wait_synchronization.md)
- [docs/03_observation_questions_qa.md](docs/03_observation_questions_qa.md)
- [docs/04_stdio_buffering_fork.md](docs/04_stdio_buffering_fork.md)
- [docs/05_abi_calling_conventions.md](docs/05_abi_calling_conventions.md)
- [docs/06_limitations_and_reflection.md](docs/06_limitations_and_reflection.md)

## License
MIT License. See [LICENSE](LICENSE).

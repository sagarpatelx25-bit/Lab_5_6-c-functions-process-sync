# Observation Questions and Answers (Labs 5 and 6)

## Lab 5: Summary of Observations
1. A `void` return type means the function does not send any value back to the caller.
2. Writing `(void)` in the parameter list tells GCC that the function takes zero arguments (empty `()` in older C did not check argument count).
3. C passes integers by value: copies of `5` and `3` go into `%edi` and `%esi` on x86-64 Linux, so the caller's variables are not touched.
4. `return expr;` puts the result into `%eax/%rax`, pops the stack frame, and goes back to `main()`.
5. Type 4 (`int add(int a, int b)`) is the easiest to reuse because it returns the answer instead of tying the function to `printf()`.

## Lab 6: Output Reordering and CPU Scheduling
**Question:** Does the output of Child 1, Child 2, and Child 3 always print in strict `1 -> 2 -> 3` order? How does the OS CPU scheduler handle them?

**Answer:** No, the OS does not guarantee `1 -> 2 -> 3` order.
- After `fork()`, each child enters the kernel ready queue and the CPU scheduler decides which process runs next.
- Because `calculate_sum()` only does one addition and one `printf()`, an idle CPU often finishes Child 1 before Child 2 is even created (in the Debian 12 PDF test, all 25 runs printed `1 -> 2 -> 3`).
- In the 25-run test on WSL Kali Linux (`07_lab6_reordering_25runs.png`), the children reordered directly:
  - `1 -> 2 -> 3`: 21 runs
  - `1 -> 3 -> 2`: 3 runs
  - `2 -> 1 -> 3`: 1 run
- The separate single capture (`05_lab6_process_approach.png`) printed `Child 2 -> Child 1 -> Child 3`.
- In every single run (25/25), the parent printed its exit line last because of the three `wait(NULL)` calls.

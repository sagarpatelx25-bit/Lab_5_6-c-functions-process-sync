# System V AMD64 ABI Calling Conventions (Lab 5)

| Role | Register (64-bit / 32-bit) | Lab 5 Example |
|---|---|---|
| 1st integer argument | `%rdi` / `%edi` | `a = 5` in `print_sum(5, 3)` and `add(5, 3)` |
| 2nd integer argument | `%rsi` / `%esi` | `b = 3` in `print_sum(5, 3)` and `add(5, 3)` |
| Integer return value | `%rax` / `%eax` | `42` in `get_fixed_number()`, `8` in `add()` |
| Stack frame pointer | `%rbp` / `%rsp` | Holds local variables and return address |

Inspect compiled assembly yourself with `gcc -S -O0 src/type4.c -o -`.

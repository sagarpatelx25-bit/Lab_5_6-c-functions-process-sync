# Lab 5 and Lab 6: Function Classification and `fork()` / `wait()`

## Key Points
- Type 1 (`void f(void)`) takes no input and returns nothing.
- Type 2 (`int f(void)`) takes no input and returns a value.
- Type 3 (`void f(int a, int b)`) takes input and prints inside the function.
- Type 4 (`int f(int a, int b)`) takes input and returns a result for reuse.

| Type | Signature | Arguments | Return Value | ABI Registers | Common Use |
|---|---|---|---|---|---|
| Type 1 | `void print_something(void)` | None | None | None | Fixed banners, menus, status text |
| Type 2 | `int get_fixed_number(void)` | None | `int` | `%eax/%rax` | Returning constants or config values |
| Type 3 | `void print_sum(int a, int b)` | `int, int` | None | `%edi, %esi` | Formatted printing, logging |
| Type 4 | `int add(int a, int b)` | `int, int` | `int` | `%edi, %esi -> %eax` | Reusable math and logic |

## Notes
- Using `(void)` makes GCC reject unexpected arguments at compile time.
- C passes integers by value, so modifying a parameter does not change the caller's variable.
- Returning a value keeps computation separate from `printf()`.

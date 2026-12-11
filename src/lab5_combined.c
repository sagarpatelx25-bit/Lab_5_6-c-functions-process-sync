#include <stdio.h>

void print_banner(void) {
    printf("=== Lab 5: All Four C Function Categories ===\n");
}

int get_constant(void) {
    return 42;
}

void display_sum(int a, int b) {
    printf("[Type 3] %d + %d = %d (printed inside callee)\n", a, b, a + b);
}

int compute_sum(int a, int b) {
    return a + b;
}

int main(void) {
    print_banner();
    printf("[Type 1] Executed void print_banner(void)\n");
    printf("[Type 2] Returned constant: %d\n", get_constant());
    display_sum(5, 3);
    printf("[Type 4] Returned sum: %d\n", compute_sum(5, 3));
    return 0;
}

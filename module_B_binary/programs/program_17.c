// program_17: power
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int base, int exponent) {
    int result = 1;
    for (int i = 0; i < exponent; i++) {
        result = result * base;
    }
    return result;
}

int main(void) {
    printf("%d\n", target(2, 8));
    return 0;
}

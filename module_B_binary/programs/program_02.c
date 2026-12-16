// program_02: celsius_to_fahrenheit
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int c) {
    return c * 9 / 5 + 32;
}

int main(void) {
    printf("%d\n", target(100));
    return 0;
}

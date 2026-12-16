// program_01: greatest_common_divisor
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int a, int b) {
    if (b == 0) {
        return a;
    }
    return target(b, a % b);
}

int main(void) {
    printf("%d\n", target(24, 36));
    return 0;
}

// program_16: is_even
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int n) {
    return n % 2 == 0;
}

int main(void) {
    printf("%d\n", target(10));
    return 0;
}

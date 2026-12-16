// program_18: absolute_value
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int n) {
    if (n < 0) {
        return -n;
    }
    return n;
}

int main(void) {
    printf("%d\n", target(-5));
    return 0;
}

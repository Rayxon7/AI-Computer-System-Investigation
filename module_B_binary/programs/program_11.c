// program_11: fibonacci
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int n) {
    if (n <= 1) {
        return n;
    }
    return target(n - 1) + target(n - 2);
}

int main(void) {
    printf("%d\n", target(10));
    return 0;
}

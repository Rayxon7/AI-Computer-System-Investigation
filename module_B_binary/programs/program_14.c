// program_14: is_prime
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int n) {
    if (n < 2) {
        return 0;
    }
    for (int i = 2; i < n; i++) {
        if (n % i == 0) {
            return 0;
        }
    }
    return 1;
}

int main(void) {
    printf("%d\n", target(17));
    return 0;
}

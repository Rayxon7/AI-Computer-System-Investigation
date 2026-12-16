// program_05: factorial
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int n) {
    if (n <= 1) {
        return 1;
    }
    return n * target(n - 1);
}

int main(void) {
    printf("%d\n", target(5));
    return 0;
}

// program_08: larger_of_two
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int a, int b) {
    if (a > b) {
        return a;
    }
    return b;
}

int main(void) {
    printf("%d\n", target(3, 9));
    return 0;
}

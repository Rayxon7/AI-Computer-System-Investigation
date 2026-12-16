// program_20: average_of_three
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int a, int b, int c) {
    return (a + b + c) / 3;
}

int main(void) {
    printf("%d\n", target(3, 6, 9));
    return 0;
}

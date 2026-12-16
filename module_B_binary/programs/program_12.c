// program_12: count_digits
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int n) {
    int count = 0;
    while (n > 0) {
        n = n / 10;
        count++;
    }
    return count;
}

int main(void) {
    printf("%d\n", target(12345));
    return 0;
}

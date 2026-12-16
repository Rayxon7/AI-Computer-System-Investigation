// program_15: sum_one_to_n
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int n) {
    int sum = 0;
    for (int i = 1; i <= n; i++) {
        sum = sum + i;
    }
    return sum;
}

int main(void) {
    printf("%d\n", target(10));
    return 0;
}

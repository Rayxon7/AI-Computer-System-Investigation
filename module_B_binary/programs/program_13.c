// program_13: array_sum
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int numbers[], int size) {
    int sum = 0;
    for (int i = 0; i < size; i++) {
        sum = sum + numbers[i];
    }
    return sum;
}

int main(void) {
    int numbers[] = {4, 8, 15};
    printf("%d\n", target(numbers, 3));
    return 0;
}

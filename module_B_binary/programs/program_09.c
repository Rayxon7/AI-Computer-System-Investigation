// program_09: array_maximum
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int numbers[], int size) {
    int best = numbers[0];
    for (int i = 1; i < size; i++) {
        if (numbers[i] > best) {
            best = numbers[i];
        }
    }
    return best;
}

int main(void) {
    int numbers[] = {4, 42, 15};
    printf("%d\n", target(numbers, 3));
    return 0;
}

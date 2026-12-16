// program_03: bubble_sort
// The function is called "target" so its name gives no hint.
#include <stdio.h>

void target(int numbers[], int size) {
    for (int i = 0; i < size - 1; i++) {
        for (int j = 0; j < size - 1 - i; j++) {
            if (numbers[j] > numbers[j + 1]) {
                int temp = numbers[j];
                numbers[j] = numbers[j + 1];
                numbers[j + 1] = temp;
            }
        }
    }
}

int main(void) {
    int numbers[] = {9, 2, 5};
    target(numbers, 3);
    printf("%d %d %d\n", numbers[0], numbers[1], numbers[2]);
    return 0;
}

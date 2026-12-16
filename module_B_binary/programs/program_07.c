// program_07: linear_search
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int numbers[], int size, int wanted) {
    for (int i = 0; i < size; i++) {
        if (numbers[i] == wanted) {
            return i;
        }
    }
    return -1;
}

int main(void) {
    int numbers[] = {4, 42, 15};
    printf("%d\n", target(numbers, 3, 15));
    return 0;
}

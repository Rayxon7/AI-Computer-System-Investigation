// program_19: string_length
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(char text[]) {
    int length = 0;
    while (text[length] != 0) {
        length++;
    }
    return length;
}

int main(void) {
    printf("%d\n", target("hello"));
    return 0;
}

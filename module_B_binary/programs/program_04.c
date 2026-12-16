// program_04: count_vowels
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(char text[]) {
    int count = 0;
    for (int i = 0; text[i] != 0; i++) {
        char c = text[i];
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') {
            count++;
        }
    }
    return count;
}

int main(void) {
    printf("%d\n", target("education"));
    return 0;
}

// program_10: leap_year
// The function is called "target" so its name gives no hint.
#include <stdio.h>

int target(int year) {
    if (year % 400 == 0) {
        return 1;
    }
    if (year % 100 == 0) {
        return 0;
    }
    return year % 4 == 0;
}

int main(void) {
    printf("%d\n", target(2028));
    return 0;
}

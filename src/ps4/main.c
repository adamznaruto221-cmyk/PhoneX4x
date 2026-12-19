#include <stdio.h>
#include "launcher.h"

int main(void) {
    LauncherConfig cfg;
    if (launcher_init(&cfg, "PhoneX4", "PHNX00001", "UP9000-PHNX00001_00-PHONEX4000000000") != 0) {
        return 1;
    }
    printf("PhoneX4 PS4 entry ready: %s\n", launcher_status_text(&cfg));
    return 0;
}

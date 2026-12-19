#include <assert.h>
#include <string.h>
#include "launcher.h"

int main(void) {
    LauncherConfig cfg;
    assert(launcher_init(NULL, "PhoneX4", "PHNX00001", "UP9000-PHNX00001_00-PHONEX4000000000") == -1);
    assert(launcher_init(&cfg, "", "PHNX00001", "UP9000-PHNX00001_00-PHONEX4000000000") == -2);
    assert(launcher_init(&cfg, "PhoneX4", "PHNX00001", "UP9000-PHNX00001_00-PHONEX4000000000") == 0);
    assert(strcmp(launcher_status_text(&cfg), "READY") == 0);
    return 0;
}

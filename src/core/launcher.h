#ifndef PHONEX4_LAUNCHER_H
#define PHONEX4_LAUNCHER_H

#include <stddef.h>

typedef struct {
    const char *title;
    const char *title_id;
    const char *content_id;
    int ready;
} LauncherConfig;

int launcher_init(LauncherConfig *cfg, const char *title, const char *title_id, const char *content_id);
const char *launcher_status_text(const LauncherConfig *cfg);

#endif

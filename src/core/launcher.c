#include "launcher.h"

int launcher_init(LauncherConfig *cfg, const char *title, const char *title_id, const char *content_id) {
    if (!cfg || !title || !title_id || !content_id) {
        return -1;
    }
    if (title[0] == '\0' || title_id[0] == '\0' || content_id[0] == '\0') {
        return -2;
    }
    cfg->title = title;
    cfg->title_id = title_id;
    cfg->content_id = content_id;
    cfg->ready = 1;
    return 0;
}

const char *launcher_status_text(const LauncherConfig *cfg) {
    if (!cfg || !cfg->ready) {
        return "NOT_READY";
    }
    return "READY";
}

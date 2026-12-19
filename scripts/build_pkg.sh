#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PKG_ENV="$ROOT_DIR/pkg/pkg.env"

if [ ! -f "$PKG_ENV" ]; then
  echo "Missing pkg/pkg.env" >&2
  exit 1
fi

# shellcheck disable=SC1090
source "$PKG_ENV"

: "${TITLE_ID:?TITLE_ID is required}"
: "${CONTENT_ID:?CONTENT_ID is required}"

test -f "$ROOT_DIR/sce_sys/param.sfo"
test -f "$ROOT_DIR/sce_sys/icon0.png"

echo "Verified pkg inputs for $TITLE_ID ($CONTENT_ID)"

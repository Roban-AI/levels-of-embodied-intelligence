#!/bin/sh
# Use a real CSV parser; quoted commas and Unicode annotations are valid data.
set -eu
cd "$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
exec python3 scripts/validate.py "$@"

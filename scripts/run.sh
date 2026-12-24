#!/usr/bin/env bash
# Fetch today's public inputs and run the oversight checks.
set -euo pipefail
cd "$(dirname "$0")/.."
PYTHON="${PYTHON:-python3}"
DAY="${1:-$(date +%F)}"
"$PYTHON" -m sfdrx.fetch "$DAY"
"$PYTHON" -m sfdrx.pipeline "data/raw/$DAY"

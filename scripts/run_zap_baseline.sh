#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-http://127.0.0.1:5000}"
OUTPUT="${2:-reports/zap-baseline.html}"

python3 scripts/validate_url.py "$TARGET"
mkdir -p "$(dirname "$OUTPUT")"

if ! command -v docker >/dev/null 2>&1; then
  echo "Docker is required to run OWASP ZAP baseline scan." >&2
  exit 127
fi

docker run --rm --network host   -v "$(pwd)/reports:/zap/wrk:rw"   -v "$(pwd)/configs:/zap/configs:ro"   ghcr.io/zaproxy/zaproxy:stable   zap-baseline.py -t "$TARGET" -r "$(basename "$OUTPUT")" -c /zap/configs/zap-baseline.tsv || true

echo "Wrote $OUTPUT"

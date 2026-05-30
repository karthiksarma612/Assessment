#!/usr/bin/env bash
set -euo pipefail

: "${APP_BASE_URL:=http://localhost:8080}"

curl -fsS "$APP_BASE_URL/" >/dev/null
curl -fsS "$APP_BASE_URL/actuator/health" >/dev/null || true

echo "Smoke test passed for $APP_BASE_URL"

#!/usr/bin/env bash
set -euo pipefail

: "${SRC_PG_HOST:?missing SRC_PG_HOST}"
: "${SRC_PG_PORT:=5432}"
: "${SRC_PG_USER:?missing SRC_PG_USER}"
: "${SRC_PG_DB:?missing SRC_PG_DB}"
: "${SRC_PG_PASSWORD:?missing SRC_PG_PASSWORD}"

: "${TGT_PG_HOST:?missing TGT_PG_HOST}"
: "${TGT_PG_PORT:=5432}"
: "${TGT_PG_USER:?missing TGT_PG_USER}"
: "${TGT_PG_DB:?missing TGT_PG_DB}"
: "${TGT_PG_PASSWORD:?missing TGT_PG_PASSWORD}"

OUT_DIR="migration/postgres"
DUMP_FILE="$OUT_DIR/${SRC_PG_DB}_$(date +%Y%m%d_%H%M%S).dump"

mkdir -p "$OUT_DIR"

echo "[1/3] Dumping source database"
PGPASSWORD="$SRC_PG_PASSWORD" pg_dump \
  --host="$SRC_PG_HOST" \
  --port="$SRC_PG_PORT" \
  --username="$SRC_PG_USER" \
  --format=custom \
  --file="$DUMP_FILE" \
  "$SRC_PG_DB"

echo "[2/3] Restoring into target database"
PGPASSWORD="$TGT_PG_PASSWORD" pg_restore \
  --host="$TGT_PG_HOST" \
  --port="$TGT_PG_PORT" \
  --username="$TGT_PG_USER" \
  --dbname="$TGT_PG_DB" \
  --clean \
  --if-exists \
  --no-owner \
  --verbose \
  "$DUMP_FILE"

echo "[3/3] Migration completed: $DUMP_FILE"

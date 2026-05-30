#!/usr/bin/env bash
set -euo pipefail

: "${SRC_MYSQL_HOST:?missing SRC_MYSQL_HOST}"
: "${SRC_MYSQL_PORT:=3306}"
: "${SRC_MYSQL_USER:?missing SRC_MYSQL_USER}"
: "${SRC_MYSQL_PASSWORD:?missing SRC_MYSQL_PASSWORD}"
: "${SRC_MYSQL_DB:?missing SRC_MYSQL_DB}"

: "${TGT_MYSQL_HOST:?missing TGT_MYSQL_HOST}"
: "${TGT_MYSQL_PORT:=3306}"
: "${TGT_MYSQL_USER:?missing TGT_MYSQL_USER}"
: "${TGT_MYSQL_PASSWORD:?missing TGT_MYSQL_PASSWORD}"
: "${TGT_MYSQL_DB:?missing TGT_MYSQL_DB}"

OUT_DIR="migration/mysql"
DUMP_FILE="$OUT_DIR/${SRC_MYSQL_DB}_$(date +%Y%m%d_%H%M%S).sql"

mkdir -p "$OUT_DIR"

echo "[1/3] Dumping source database"
mysqldump \
  --host="$SRC_MYSQL_HOST" \
  --port="$SRC_MYSQL_PORT" \
  --user="$SRC_MYSQL_USER" \
  --password="$SRC_MYSQL_PASSWORD" \
  --single-transaction \
  --routines \
  --triggers \
  --events \
  --databases "$SRC_MYSQL_DB" > "$DUMP_FILE"

echo "[2/3] Restoring into target database"
mysql \
  --host="$TGT_MYSQL_HOST" \
  --port="$TGT_MYSQL_PORT" \
  --user="$TGT_MYSQL_USER" \
  --password="$TGT_MYSQL_PASSWORD" \
  --ssl-mode=REQUIRED \
  "$TGT_MYSQL_DB" < "$DUMP_FILE"

echo "[3/3] Migration completed: $DUMP_FILE"

#!/usr/bin/env bash
set -euo pipefail

DB_NAME=${1:-gossip_tea}
USER=${2:-gossip}
HOST=${3:-127.0.0.1}
OUT_FILE=${4:-"mysql_${DB_NAME}_$(date +%Y%m%d).sql"}

mysqldump -h "$HOST" -u "$USER" -p "$DB_NAME" > "$OUT_FILE"
echo "MySQL backup written to $OUT_FILE"

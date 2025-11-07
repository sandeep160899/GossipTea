#!/usr/bin/env bash
set -euo pipefail

DB_FILE=${1:-"../backend/gossip_tea.db"}
OUT_FILE=${2:-"gossip_tea_$(date +%Y%m%d).db"}

cp "$DB_FILE" "$OUT_FILE"
echo "SQLite backup written to $OUT_FILE"

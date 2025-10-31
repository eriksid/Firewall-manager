#!/usr/bin/env bash
set -euo pipefail

until pg_isready -h "${DB_HOST:-db}" -U "${DB_USER:-fw}" -d "${DB_NAME:-fw}"; do
  echo "Waiting for database..."
  sleep 2
done

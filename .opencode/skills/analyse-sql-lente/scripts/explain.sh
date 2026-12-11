#!/usr/bin/env bash
# Usage : explain.sh "SELECT ..."
docker compose exec -T db \
  psql -U shop -d shop \
  -c "EXPLAIN ANALYZE $1"

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

command=${1:-run}
if (($#)); then shift; fi

case "$command" in
  up) docker compose up -d --build --wait --wait-timeout 120 ;;
  status) docker compose exec -T node0 python3 src/distributed/cluster_status.py ;;
  run) docker compose exec -T node0 python3 src/serial/train.py "$@" ;;
  down) docker compose down ;;
  *) printf 'Usage: bash run.sh [up|status|run|down]\n' >&2; exit 2 ;;
esac

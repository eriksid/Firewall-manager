#!/usr/bin/env bash
set -euo pipefail
RULE_JSON='{"chain":"INPUT","action":"ACCEPT","proto":"tcp","dport":22,"comment":"allow-ssh"}'
sudo python -c "from agent.runner import apply; import json; ok,out=apply(json.loads('''$RULE_JSON'''), dry_run=${DRY_RUN:-True}); print(out); import sys; sys.exit(0 if ok else 1)"

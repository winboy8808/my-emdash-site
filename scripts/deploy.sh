#!/usr/bin/env bash
# Workers Builds 部署命令：先迁移 D1，再发布 Worker
set -euo pipefail
LOG=$(mktemp)
npx emdash migrate --check --wrangler-config wrangler.jsonc >"$LOG" 2>&1 || true   # check 在有待迁移时返回非 0，属正常
cat "$LOG"
FP=$(grep -oE 'Target fingerprint: [0-9a-f]{64}' "$LOG" | head -1 | awk '{print $3}')
if [ -z "$FP" ]; then echo "无法取得迁移目标指纹" >&2; exit 1; fi
npx emdash migrate --wrangler-config wrangler.jsonc --expected-target-fingerprint "$FP"
npx wrangler deploy

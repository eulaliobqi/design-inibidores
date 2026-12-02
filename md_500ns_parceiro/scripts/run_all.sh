#!/usr/bin/env bash
# Roda as 12 replicas de jobs.txt (4 peptideos x 3 sementes). JOBS = quantas simultaneas (padrao 1).
# Dica: com 1 GPU, JOBS=2 costuma dar mais vazao total; ajustar NTOMP em config.env (NTOMP x JOBS <= nucleos).
# Uso: JOBS=1 scripts/run_all.sh [arquivo_de_jobs]      (rodar dentro de screen/tmux)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
JOBS="${JOBS:-1}"; LIST="${1:-jobs.txt}"
mkdir -p logs
# prepara os 4 sistemas antes (nao concorrente: o pdb2gmx e' sequencial e leve)
cut -d' ' -f1 "$LIST" | sort -u | while read -r id; do scripts/prepare_system.sh "$id" 2>&1 | tee -a "logs/prepare_$id.log"; done
xargs -P "$JOBS" -L1 bash -c 'scripts/run_replicate.sh "$0" "$1" >> "logs/$0_seed$1.log" 2>&1' < "$LIST"

#!/usr/bin/env bash
set -euo pipefail

LOG_FILE="test/test_locally.log"
JOB_INPUT_FILE="test/job_input.json"

# helper – log to stdout *and* file
log() {
  echo -e "$*" | tee -a "$LOG_FILE"
}

log "\n========== LOCAL TEST RUN: $(date '+%Y-%m-%d %H:%M:%S') ==========\n"

# -------------------------------------------------------------------
# 1) create venv only if missing
# -------------------------------------------------------------------
if [[ ! -d .venv ]]; then
  log "🛠️  Creating Python virtual-env (.venv)…"
  t0=$(date +%s)
  python3 -m venv .venv
  source .venv/bin/activate
  pip install --upgrade pip >/dev/null
  pip install -r requirements.txt 2>&1 | tee -a "$LOG_FILE"
  t1=$(date +%s)
  log "✅ .venv ready"
  SETUP_SEC=$((t1 - t0))
else
  log "🔄 Re-using existing .venv"
  source .venv/bin/activate
  SETUP_SEC=0
fi

# -------------------------------------------------------------------
# 2) export JOB_INPUT and run pipeline
# -------------------------------------------------------------------
if [[ ! -f $JOB_INPUT_FILE ]]; then
  log "❌  $JOB_INPUT_FILE not found"; exit 1
fi
export JOB_INPUT="$(< "$JOB_INPUT_FILE")"

log "\n▶ Running pipeline …"
t0=$(date +%s)
python entrypoint.py 2>&1 | tee -a "$LOG_FILE"
t1=$(date +%s)
PIPE_SEC=$((t1 - t0))

# -------------------------------------------------------------------
# 3) final summary
# -------------------------------------------------------------------
log "\n──────── SUMMARY ────────"
printf "SETUP TIME    : %02dm %02ds\n" $((SETUP_SEC/60)) $((SETUP_SEC%60)) | tee -a "$LOG_FILE"
printf "PIPELINE TIME : %02dm %02ds\n" $((PIPE_SEC/60)) $((PIPE_SEC%60)) | tee -a "$LOG_FILE"
log "Log written to $LOG_FILE\n"

#!/usr/bin/env bash
set -euo pipefail

# ───────────── config ─────────────
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
REPO_ROOT=$(cd "$SCRIPT_DIR/.." && pwd)
LOG_FILE="$REPO_ROOT/test/test_locally.log"
JOB_INPUT_FILE="$REPO_ROOT/test/job_input.json"
EXTRAS_SCRIPT="$REPO_ROOT/lib/extras_gpu.sh"
REQ_HASH_FILE=".venv/.req_hash"
# ──────────────────────────────────

# ───────────── flags ──────────────
FORCE_REINSTALL=false
FORCE_EXTRAS=false
for arg in "$@"; do
  case "$arg" in
    --reinstall) FORCE_REINSTALL=true ;;
    --extras)    FORCE_EXTRAS=true    ;;
    *) echo "Unknown flag $arg" ; exit 1 ;;
  esac
done
# ──────────────────────────────────

log(){ echo -e "$*" | tee -a "$LOG_FILE" ; }

log "\n========== LOCAL TEST RUN: $(date '+%Y-%m-%d %T') ==========\n"

# ───── 1) ensure venv exists ─────
[[ -d .venv ]] || { log "🛠️  Creating .venv"; python3 -m venv .venv; }
source .venv/bin/activate

# ───── 2) install / update deps ──
if $FORCE_REINSTALL; then
    log "📦  Forced reinstall of requirements …"
    SETUP_START=$(date +%s)
    pip install --upgrade pip
    pip install --force-reinstall --no-deps -r requirements.txt
    echo "forced" > "$REQ_HASH_FILE"
    SETUP_SEC=$(( $(date +%s) - SETUP_START ))
else
    CUR_HASH=$(sha1sum requirements.txt)
    if [[ -f "$REQ_HASH_FILE" && "$(cat "$REQ_HASH_FILE")" == "$CUR_HASH" ]]; then
        log "📦  requirements unchanged – skipping reinstall"
        SETUP_SEC=0
    else
        log "📦  Installing / updating requirements …"
        SETUP_START=$(date +%s)
        pip install --upgrade pip
        pip install -r requirements.txt
        echo "$CUR_HASH" > "$REQ_HASH_FILE"
        SETUP_SEC=$(( $(date +%s) - SETUP_START ))
    fi
fi

# ───────────── 3) optional GPU extras ────────────
EXTRAS_SEC=0
if [[ -f "$EXTRAS_SCRIPT" ]]; then
  chmod +x "$EXTRAS_SCRIPT"
  log "\n⏩  GPU accelerators check …"
  EXTRAS_START=$(date +%s)
  if $FORCE_EXTRAS; then
      bash "$EXTRAS_SCRIPT" --force | tee -a "$LOG_FILE"
  else
      bash "$EXTRAS_SCRIPT"          | tee -a "$LOG_FILE"
  fi
  EXTRAS_SEC=$(( $(date +%s) - EXTRAS_START ))
else
  log "ℹ️  $EXTRAS_SCRIPT not found – skipping accelerators"
fi

# ───── 4) JOB_INPUT env var ───────
[[ -f "$JOB_INPUT_FILE" ]] || { log "❌  $JOB_INPUT_FILE not found"; exit 1; }
export JOB_INPUT="$(jq -c '.' "$JOB_INPUT_FILE")"

# ───── 5) run pipeline ────────────
log "\n▶ Running pipeline …"
PIPE_START=$(date +%s)
python entrypoint.py 2>&1 | tee -a "$LOG_FILE"
PIPE_SEC=$(( $(date +%s) - PIPE_START ))

# ───── 6) summary ─────────────────
log "\n──────── SUMMARY ────────"
printf "SETUP TIME     : %02dm %02ds\n" $((SETUP_SEC/60)) $((SETUP_SEC%60)) | tee -a "$LOG_FILE"
printf "EXTRAS TIME    : %02dm %02ds\n" $((EXTRAS_SEC/60)) $((EXTRAS_SEC%60)) | tee -a "$LOG_FILE"
printf "PIPELINE TIME  : %02dm %02ds\n" $((PIPE_SEC/60))  $((PIPE_SEC%60))  | tee -a "$LOG_FILE"
log "Log written to $LOG_FILE\n"

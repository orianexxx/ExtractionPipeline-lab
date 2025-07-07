#!/bin/bash

# Simple Instagram Video Processor Runner
# =======================================
# Loads environment and runs the simplified processor

set -euo pipefail

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1" >&2
}

# Load environment files
log_info "Loading environment configuration..."

if [[ -f ".env" ]]; then
    log_info "Loading local environment: .env"
    set -a  # Export all variables
    source .env
    set +a  # Stop exporting
else
    log_error "Local .env file not found!"
    exit 1
fi

if [[ -f "../../core/py/pipeline/.env" ]]; then
    log_info "Loading core pipeline environment: ../../core/py/pipeline/.env"
    set -a  # Export all variables
    source ../../core/py/pipeline/.env
    set +a  # Stop exporting
else
    log_error "Core pipeline .env file not found!"
    exit 1
fi

# Check required environment variables
if [[ -z "${ORIANE_ADMIN_DB_URL:-}" ]]; then
    log_error "ORIANE_ADMIN_DB_URL environment variable is required"
    exit 1
fi

log_success "Environment loaded successfully!"

# Default arguments
BATCH_SIZE=1000
MAX_WORKERS=8

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --batch-size)
            BATCH_SIZE="$2"
            shift 2
            ;;
        --max-workers)
            MAX_WORKERS="$2"
            shift 2
            ;;
        --help|-h)
            echo "Usage: $0 [--batch-size N] [--max-workers N]"
            echo "  --batch-size N    Number of videos per batch (default: 1000)"
            echo "  --max-workers N   Number of parallel workers (default: 8)"
            exit 0
            ;;
        *)
            log_error "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Activate virtual environment
if [[ -f ".venv/bin/activate" ]]; then
    log_info "Activating virtual environment..."
    source .venv/bin/activate
    log_info "Virtual environment activated: $VIRTUAL_ENV"
    log_info "Python executable: $(which python)"
    log_info "Python version: $(python --version)"
else
    log_error "Virtual environment not found!"
    log_error "Please run setup_env.py first to create the virtual environment:"
    log_error "  python3 setup_env.py"
    exit 1
fi

# Run the processor
log_info "Starting Instagram Video Processor..."
log_info "Batch size: $BATCH_SIZE"
log_info "Max workers: $MAX_WORKERS"

echo -e "${GREEN}"
echo "🎬 =================================================="
echo "   Simple Instagram Video Processor"
echo "   Batch size: $BATCH_SIZE | Workers: $MAX_WORKERS"
echo "=================================================="
echo -e "${NC}"

python3 simple_processor.py --batch-size "$BATCH_SIZE" --max-workers "$MAX_WORKERS"

exit_code=$?

if [[ $exit_code -eq 0 ]]; then
    log_success "Processing completed successfully!"
else
    log_error "Processing failed with exit code: $exit_code"
fi

exit $exit_code

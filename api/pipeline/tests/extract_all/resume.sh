#!/bin/bash

# Resume Extract All Pipeline
# Author: Alex Colls
# Description: Bash script to resume the extraction pipeline from last checkpoint

set -euo pipefail

# Get the directory of this script
SCRIPT_DIR="/home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/tests/extract_all"
cd "$SCRIPT_DIR"

# Default values
LIMIT=""
INTERVAL=""
TIMEOUT=""
LOG_LEVEL=""
ENV_FILE=""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to display usage
usage() {
    echo "Usage: $0 [OPTIONS]"
    echo ""
    echo "Resume the extraction pipeline from the last checkpoint."
    echo ""
    echo "Options:"
    echo "  --limit LIMIT         Limit number of files to process"
    echo "  --interval INTERVAL   Polling interval in seconds (default: 10)"
    echo "  --timeout TIMEOUT     Timeout in seconds (default: 300)"
    echo "  --log-level LEVEL     Logging level (DEBUG, INFO, WARNING, ERROR)"
    echo "  --env-file FILE       Path to .env file"
    echo "  --status              Show current status and statistics"
    echo "  --reset               Reset state before resuming (clears all progress)"
    echo "  --help                Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0                                    # Resume with default settings"
    echo "  $0 --limit 100 --log-level DEBUG     # Resume processing 100 files with debug logging"
    echo "  $0 --status                          # Show current status"
    echo "  $0 --reset                           # Reset state and start fresh"
    echo ""
}

# Function to log messages
log() {
    local level="$1"
    shift
    local message="$*"
    local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
    
    case "$level" in
        "INFO")
            echo -e "${GREEN}[${timestamp}] INFO: ${message}${NC}"
            ;;
        "WARN")
            echo -e "${YELLOW}[${timestamp}] WARN: ${message}${NC}"
            ;;
        "ERROR")
            echo -e "${RED}[${timestamp}] ERROR: ${message}${NC}"
            ;;
        "STATUS")
            echo -e "${BLUE}[${timestamp}] STATUS: ${message}${NC}"
            ;;
        *)
            echo "[${timestamp}] ${message}"
            ;;
    esac
}

# Function to check if state file exists
check_state_file() {
    local state_file="$SCRIPT_DIR/state.json"
    
    if [[ ! -f "$state_file" ]]; then
        log "WARN" "No state file found: $state_file"
        log "INFO" "This appears to be a fresh start, not a resume"
        return 1
    else
        log "INFO" "State file found: $state_file"
        return 0
    fi
}

# Function to display current status
show_status() {
    local state_file="$SCRIPT_DIR/state.json"
    
    if [[ ! -f "$state_file" ]]; then
        log "STATUS" "No state file found - no previous runs detected"
        return 0
    fi
    
    log "STATUS" "Current pipeline status:"
    echo ""
    
    # Use Python to parse and display the state
    python3 -c "
import json
import sys
from datetime import datetime

try:
    with open('$state_file', 'r') as f:
        state = json.load(f)
    
    processed = state.get('processed_files', {})
    failed = state.get('failed_files', {})
    jobs = state.get('job_history', {})
    
    print(f'  Processed files: {len(processed)}')
    print(f'  Failed files: {len(failed)}')
    print(f'  Total jobs: {len(jobs)}')
    
    if len(processed) + len(failed) > 0:
        success_rate = (len(processed) / (len(processed) + len(failed))) * 100
        print(f'  Success rate: {success_rate:.1f}%')
    
    last_updated = state.get('last_updated', '')
    if last_updated:
        print(f'  Last updated: {last_updated}')
    
    # Show recent activity
    recent_count = 0
    for file_info in processed.values():
        try:
            file_time = datetime.fromisoformat(file_info['timestamp'])
            if (datetime.utcnow() - file_time).total_seconds() < 3600:
                recent_count += 1
        except:
            pass
    
    print(f'  Recent activity (last hour): {recent_count} files processed')
    
    # Show some recent files
    if processed:
        print(f'  Recent processed files:')
        recent_files = list(processed.keys())[-5:]
        for file_key in recent_files:
            print(f'    - {file_key}')
    
    if failed:
        print(f'  Recent failed files:')
        recent_failed = list(failed.keys())[-3:]
        for file_key in recent_failed:
            error = failed[file_key].get('error', 'Unknown error')
            print(f'    - {file_key}: {error}')

except Exception as e:
    print(f'Error reading state file: {e}')
    sys.exit(1)
"
    
    echo ""
}

# Function to reset state
reset_state() {
    local state_file="$SCRIPT_DIR/state.json"
    local backup_file="$SCRIPT_DIR/state_backup_$(date +%Y%m%d_%H%M%S).json"
    
    if [[ -f "$state_file" ]]; then
        log "INFO" "Backing up current state to: $backup_file"
        cp "$state_file" "$backup_file"
        
        log "INFO" "Removing state file: $state_file"
        rm "$state_file"
        
        log "INFO" "State reset complete"
    else
        log "INFO" "No state file to reset"
    fi
}

# Function to handle script interruption
cleanup() {
    log "WARN" "Resume script interrupted by user"
    exit 130
}

# Main function
main() {
    local action="resume"
    
    # Handle special actions
    if [[ "$action" == "status" ]]; then
        show_status
        return 0
    fi
    
    if [[ "$action" == "reset" ]]; then
        read -p "Are you sure you want to reset all progress? (y/N): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            reset_state
            log "INFO" "State reset. You can now run the pipeline fresh."
        else
            log "INFO" "Reset cancelled"
        fi
        return 0
    fi
    
    log "INFO" "Starting Extract All Pipeline Resume"
    log "INFO" "Script directory: $SCRIPT_DIR"
    
    # Check if we have a state to resume from
    if ! check_state_file; then
        log "INFO" "No previous state found. Starting fresh pipeline..."
    else
        log "INFO" "Resuming from previous state"
        show_status
        echo ""
    fi
    
    # Build command arguments
    local cmd_args=("--resume")
    
    if [[ -n "$LIMIT" ]]; then
        cmd_args+=("--limit" "$LIMIT")
    fi
    
    if [[ -n "$INTERVAL" ]]; then
        cmd_args+=("--interval" "$INTERVAL")
    fi
    
    if [[ -n "$TIMEOUT" ]]; then
        cmd_args+=("--timeout" "$TIMEOUT")
    fi
    
    if [[ -n "$LOG_LEVEL" ]]; then
        cmd_args+=("--log-level" "$LOG_LEVEL")
    fi
    
    if [[ -n "$ENV_FILE" ]]; then
        cmd_args+=("--env-file" "$ENV_FILE")
    fi
    
    # Execute the run script with resume flag
    log "INFO" "Executing: ./run.sh ${cmd_args[*]}"
    
    if ./run.sh "${cmd_args[@]}"; then
        log "INFO" "Pipeline resume completed successfully"
        exit 0
    else
        local exit_code=$?
        log "ERROR" "Pipeline resume failed with exit code: $exit_code"
        exit $exit_code
    fi
}

# Parse command line arguments
action="resume"
while [[ $# -gt 0 ]]; do
    case $1 in
        --limit)
            LIMIT="$2"
            shift 2
            ;;
        --interval)
            INTERVAL="$2"
            shift 2
            ;;
        --timeout)
            TIMEOUT="$2"
            shift 2
            ;;
        --log-level)
            LOG_LEVEL="$2"
            shift 2
            ;;
        --env-file)
            ENV_FILE="$2"
            shift 2
            ;;
        --status)
            action="status"
            shift
            ;;
        --reset)
            action="reset"
            shift
            ;;
        --help)
            usage
            exit 0
            ;;
        *)
            log "ERROR" "Unknown option: $1"
            usage
            exit 1
            ;;
    esac
done

# Set up signal handling
trap cleanup SIGINT SIGTERM

# Handle special actions
if [[ "$action" == "status" ]]; then
    show_status
    exit 0
fi

if [[ "$action" == "reset" ]]; then
    read -p "Are you sure you want to reset all progress? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        reset_state
        log "INFO" "State reset. You can now run the pipeline fresh."
    else
        log "INFO" "Reset cancelled"
    fi
    exit 0
fi

# Run the main function
main

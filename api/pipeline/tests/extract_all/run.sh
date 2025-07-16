#!/bin/bash

# Extract All Pipeline Runner
# Author: Alex Colls
# Description: Bash script to run the extraction pipeline test suite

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
RESUME=false

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to display usage
usage() {
    echo "Usage: $0 [OPTIONS]"
    echo ""
    echo "Options:"
    echo "  --limit LIMIT         Limit number of files to process"
    echo "  --interval INTERVAL   Polling interval in seconds (default: 10)"
    echo "  --timeout TIMEOUT     Timeout in seconds (default: 300)"
    echo "  --log-level LEVEL     Logging level (DEBUG, INFO, WARNING, ERROR)"
    echo "  --env-file FILE       Path to .env file"
    echo "  --resume              Resume from last checkpoint"
    echo "  --help                Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0                                    # Run with default settings"
    echo "  $0 --limit 50 --log-level DEBUG      # Process 50 files with debug logging"
    echo "  $0 --resume                          # Resume from last checkpoint"
    echo "  $0 --env-file /path/to/.env          # Use custom .env file"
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
        *)
            echo "[${timestamp}] ${message}"
            ;;
    esac
}

# Function to check if python3 is available
check_python() {
    if ! command -v python3 &> /dev/null; then
        log "ERROR" "python3 is not installed or not in PATH"
        exit 1
    fi
    
    log "INFO" "Using Python: $(python3 --version)"
}

# Function to check if required Python packages are installed
check_dependencies() {
    log "INFO" "Checking Python dependencies..."
    
    local required_packages=("asyncio" "aiohttp" "aiofiles" "boto3" "python-dotenv")
    local missing_packages=()
    
    for package in "${required_packages[@]}"; do
        if ! python3 -c "import $package" &> /dev/null; then
            missing_packages+=("$package")
        fi
    done
    
    if [[ ${#missing_packages[@]} -gt 0 ]]; then
        log "ERROR" "Missing required Python packages: ${missing_packages[*]}"
        log "INFO" "Install them with: pip3 install ${missing_packages[*]}"
        exit 1
    fi
    
    log "INFO" "All dependencies are installed"
}

# Function to check if .env file exists
check_env_file() {
    local env_file="${ENV_FILE:-../../../.env}"
    
    if [[ ! -f "$env_file" ]]; then
        log "WARN" "Environment file not found: $env_file"
        log "INFO" "Make sure to set required environment variables or create the .env file"
    else
        log "INFO" "Using environment file: $env_file"
    fi
}

# Function to handle script interruption
cleanup() {
    log "WARN" "Script interrupted by user"
    exit 130
}

# Function to monitor logs in real-time
monitor_logs() {
    local log_file="$SCRIPT_DIR/logs/extract_all.log"
    
    if [[ -f "$log_file" ]]; then
        log "INFO" "Monitoring log file: $log_file"
        log "INFO" "Press Ctrl+C to stop monitoring"
        tail -f "$log_file"
    else
        log "WARN" "Log file not found: $log_file"
    fi
}

# Main function
main() {
    log "INFO" "Starting Extract All Pipeline Runner"
    log "INFO" "Script directory: $SCRIPT_DIR"
    
    # Check prerequisites
    check_python
    check_dependencies
    check_env_file
    
    # Build command arguments
    local cmd_args=()
    
    if [[ "$RESUME" == true ]]; then
        cmd_args+=("--resume")
    fi
    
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
    
    # Execute the main Python script
    log "INFO" "Executing: python3 main.py ${cmd_args[*]}"
    
    if python3 main.py "${cmd_args[@]}"; then
        log "INFO" "Pipeline completed successfully"
        exit 0
    else
        local exit_code=$?
        log "ERROR" "Pipeline failed with exit code: $exit_code"
        exit $exit_code
    fi
}

# Parse command line arguments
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
        --resume)
            RESUME=true
            shift
            ;;
        --help)
            usage
            exit 0
            ;;
        --monitor-logs)
            monitor_logs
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

# Run the main function
main

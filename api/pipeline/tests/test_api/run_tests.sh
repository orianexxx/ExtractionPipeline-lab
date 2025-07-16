#!/bin/bash
# API Test Runner Script
# Author: Alex Colls

set -e  # Exit on any error

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

echo "=== API Test Runner ==="
echo "Script directory: $SCRIPT_DIR"
echo "Project root: $PROJECT_ROOT"

# Load test environment
if [ -f "$SCRIPT_DIR/.env" ]; then
    echo "Loading test environment..."
    while IFS='=' read -r key value; do
        if [[ ! $key =~ ^# ]] && [[ -n $key ]]; then
            export "$key=$value"
        fi
    done < "$SCRIPT_DIR/.env"
fi

# Set up Python path
export PYTHONPATH="$PROJECT_ROOT/src:$PYTHONPATH"

# Change to project root
cd "$PROJECT_ROOT"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Virtual environment not found. Creating one..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install test dependencies
echo "Installing test dependencies..."
pip install -r "$SCRIPT_DIR/requirements-test.txt"

# Install additional FastAPI testing dependencies
echo "Installing FastAPI testing dependencies..."
pip install httpx pytest-asyncio

# Install project dependencies
if [ -f "requirements.txt" ]; then
    echo "Installing project dependencies..."
    pip install -r requirements.txt
fi

# Run the tests
echo "Running API tests..."
python3 -m pytest "$SCRIPT_DIR" -v --tb=short --cov=src/api --cov-report=term-missing

# Check test results
TEST_EXIT_CODE=$?

if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo "✅ All API tests passed!"
else
    echo "❌ Some tests failed. Exit code: $TEST_EXIT_CODE"
fi

# Deactivate virtual environment
deactivate

exit $TEST_EXIT_CODE

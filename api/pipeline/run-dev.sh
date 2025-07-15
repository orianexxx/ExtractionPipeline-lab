#!/bin/bash

# Get the script directory and project root
SCRIPT_DIR="$(dirname "$(realpath "$0")")" 
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# Change to project root directory
cd "$PROJECT_ROOT"

# Activate the virtual environment
source "$PROJECT_ROOT/.venv/bin/activate"

# Run the FastAPI server with hot reload
uvicorn src.api.main:app --reload

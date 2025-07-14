#!/bin/bash
# WARNING: This script should be SOURCED from the `api/pipeline` directory.
# Usage: source install.sh

# Exit immediately if a command exits with a non-zero status.
set -e

# --- Configuration ---
VENV_DIR=".venv"
# Use python3.12 if available, otherwise fall back.
PYTHON_CMD="python3.12"
CORE_REQS_PATH="../../core/py/pipeline/requirements.txt"
API_REQS_PATH="./requirements.txt"

# --- Helper functions for cleaner output ---
info() {
    echo "🚀 [INFO] $1"
}

success() {
    echo "✅ [SUCCESS] $1"
}

warn() {
    echo "⚠️  [WARNING] $1"
}

error() {
    echo "❌ [ERROR] $1"
}

# --- Check if requirements files exist ---
if [ ! -f "$API_REQS_PATH" ]; then
    error "API requirements file not found: $API_REQS_PATH"
    return 1
fi

if [ ! -f "$CORE_REQS_PATH" ]; then
    error "Core requirements file not found: $CORE_REQS_PATH"
    return 1
fi

# --- 1. Virtual Environment Setup ---
info "Checking for virtual environment in '$VENV_DIR'..."
if [ ! -d "$VENV_DIR" ]; then
    info "No virtual environment found. Creating one..."
    # Check if the specified python command exists
    if ! command -v $PYTHON_CMD &> /dev/null; then
        warn "Python command '$PYTHON_CMD' not found. Trying 'python3' as a fallback."
        PYTHON_CMD="python3"
        if ! command -v $PYTHON_CMD &> /dev/null; then
            error "python3 is not installed or not in your PATH. Please install it."
            return 1
        fi
    fi
    $PYTHON_CMD -m venv "$VENV_DIR"
    success "Virtual environment created."
else
    success "Virtual environment already exists."
fi

# --- 2. Activate Virtual Environment ---
info "Activating virtual environment..."
source "$VENV_DIR/bin/activate"
success "Virtual environment activated."

# --- 3. Install/Update Dependencies ---
info "Installing/updating Python packages (this might take a moment)..."
info "Upgrading pip..."
if ! pip install --upgrade pip; then
    error "Failed to upgrade pip"
    return 1
fi

info "Installing API dependencies..."
if ! pip install -r "$API_REQS_PATH"; then
    error "Failed to install API dependencies"
    return 1
fi

info "Installing core dependencies..."
if ! pip install -r "$CORE_REQS_PATH"; then
    error "Failed to install core dependencies"
    return 1
fi

success "All dependencies are installed and up to date."

# --- 4. Verify installation ---
info "Verifying key dependencies..."
if ! python -c "import uvicorn; print('✅ uvicorn available')"; then
    error "uvicorn is not available. Installation may have failed."
    return 1
fi

if ! python -c "import fastapi; print('✅ fastapi available')"; then
    error "fastapi is not available. Installation may have failed."
    return 1
fi

success "Installation verification completed successfully!"
success "Virtual environment is activated and ready to use."
info "To run the development server, use: source run-dev.sh"

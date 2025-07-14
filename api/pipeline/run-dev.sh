#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ [ERROR] Virtual environment not found. Please run 'source install.sh' first."
    exit 1
fi

# Activate the virtual environment
echo "🚀 [INFO] Activating virtual environment..."
source .venv/bin/activate

# Check if uvicorn is available
if ! command -v uvicorn &> /dev/null; then
    echo "❌ [ERROR] uvicorn not found. Please run 'source install.sh' to install dependencies."
    exit 1
fi

# Check if main.py exists
if [ ! -f "main.py" ]; then
    echo "❌ [ERROR] main.py not found in current directory."
    exit 1
fi

echo "✅ [SUCCESS] Starting development server..."
echo "🌐 [INFO] Server will be available at http://localhost:8000"
echo "📚 [INFO] API documentation will be available at http://localhost:8000/api/docs"
echo "🔄 [INFO] Hot reload is enabled - code changes will restart the server"

# Run the FastAPI server with hot reload
uvicorn main:app --reload --host 0.0.0.0 --port 8000

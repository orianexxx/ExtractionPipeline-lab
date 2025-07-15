#!/usr/bin/env python3
"""
Main entry point for the Oriane Pipeline API Docker container.
This file serves as the entry point that imports and runs the actual application.
"""

import sys
import os
from pathlib import Path

# Add the src directory to the Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "api.app:app",
        host="0.0.0.0",
        port=8000,
        reload=False
    )

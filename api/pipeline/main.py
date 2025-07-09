#!/usr/bin/env python3
"""
Main entry point for the Pipeline API
"""

if __name__ == "__main__":
    import sys
    import os
    
    # Add current directory to Python path
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    import uvicorn
    from src.api.app import app
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True
    )

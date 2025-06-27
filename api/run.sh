#!/bin/bash

# Activate the virtual environment
source .venv/bin/activate

# Run the FastAPI server
uvicorn main:app

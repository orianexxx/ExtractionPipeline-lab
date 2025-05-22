#!/usr/bin/env bash
set -euo pipefail

source venv/bin/activate

PLATFORM=instagram python3 entrypoint_local.py

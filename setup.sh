#!/usr/bin/env bash
# setup.sh — bootstrap the Virtual Agent environment

set -euo pipefail

PYTHON=${PYTHON:-python3}

echo "=== Virtual Agent Setup ==="

# 1. Verify Python is available
if ! command -v "$PYTHON" &>/dev/null; then
    echo "ERROR: Python 3 not found. Please install Python 3.9+ and re-run this script."
    exit 1
fi

echo "Using $($PYTHON --version)"

# Detect Termux environment
IS_TERMUX=false
if [ -n "${TERMUX_VERSION:-}" ] || [ -d "/data/data/com.termux" ]; then
    IS_TERMUX=true
fi

if [ "$IS_TERMUX" = false ]; then
    # 2. Create a virtual environment if it doesn't already exist
    if [ ! -d ".venv" ]; then
        echo "Creating virtual environment in .venv ..."
        "$PYTHON" -m venv .venv
    fi

    # 3. Activate the virtual environment
    # shellcheck disable=SC1091
    source .venv/bin/activate

    # 4. Upgrade pip (not allowed in Termux)
    pip install --quiet --upgrade pip
else
    echo "Termux detected — skipping venv creation and pip upgrade."
fi

# 5. Install project dependencies
echo "Installing dependencies from requirements.txt ..."
pip install --quiet -r requirements.txt

# 6. Create .env from example if it doesn't exist yet
if [ ! -f ".env" ] && [ -f ".env.example" ]; then
    cp .env.example .env
    echo "Copied .env.example → .env  (edit it to add your GEMINI_API_KEY)"
fi

echo ""
echo "=== Setup complete ==="
echo "Activate the environment : source .venv/bin/activate"
echo "Start the API server     : python app.py"
echo "Run the agent directly   : python agent.py \"list files in the current directory\""

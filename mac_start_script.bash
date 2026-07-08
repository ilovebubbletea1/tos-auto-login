#!/bin/bash

# Change to the directory where this script is located
cd "$(dirname "$0")"

echo "========================================"
echo "Starting TOS Auto Login Script..."
echo "========================================"

# Check if virtual environment exists, if not, create it
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install required packages quietly
echo "Checking and installing required packages..."
pip install -r requirements.txt -q

# Run the python script
echo "Running the bot..."
python tos_auto_login.py

# Keep terminal open if script exits
echo "Press any key to exit..."
read -n 1
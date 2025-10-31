#!/bin/bash

echo "========================================"
echo "Plant Summary Report Generator"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "Error: Python is not installed or not in PATH"
        echo "Please install Python and try again"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

# Check if required files exist
if [ ! -f "plant_summary_report.py" ]; then
    echo "Error: plant_summary_report.py not found"
    echo "Please make sure the file exists in the current directory"
    exit 1
fi

echo "Python is installed. Starting report generator..."
echo

# Run the report generator
$PYTHON_CMD run_plant_summary_report.py "$@"

echo
echo "Process completed!"


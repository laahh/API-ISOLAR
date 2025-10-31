#!/bin/bash

echo "========================================"
echo "PLANT PERFORMANCE REPORT GENERATOR"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 tidak ditemukan. Pastikan Python3 sudah terinstall."
    exit 1
fi

# Check if required packages are installed
echo "Checking required packages..."
python3 -c "import pandas, openpyxl" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing required packages..."
    pip3 install pandas openpyxl python-dotenv requests
fi

echo
echo "Starting Plant Report Generator..."
echo

# Run the main script
python3 plant_report_main.py

echo
echo "Press Enter to exit..."
read

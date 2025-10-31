#!/bin/bash

echo "========================================"
echo "iSolarCloud API Data Fetcher"
echo "========================================"
echo

echo "Menginstall dependencies..."
pip install -r requirements.txt

echo
echo "Menjalankan aplikasi..."
python main.py

read -p "Tekan Enter untuk keluar..."

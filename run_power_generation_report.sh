#!/bin/bash
# Shell script untuk menjalankan Power Generation Report di Linux/Mac
# Penggunaan:
#   ./run_power_generation_report.sh                    - Semua plant, kemarin
#   ./run_power_generation_report.sh 2025-01-20         - Semua plant, tanggal tertentu
#   ./run_power_generation_report.sh --single 1628944 2025-01-20  - Plant tertentu

echo "============================================================"
echo "Power Generation Report - Linux/Mac Shell Script"
echo "============================================================"
echo "Waktu mulai: $(date)"
echo

# Cek apakah Python tersedia
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "ERROR: Python tidak ditemukan. Pastikan Python sudah terinstall."
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

echo "Menggunakan Python: $PYTHON_CMD"
$PYTHON_CMD --version

# Cek apakah file script ada
if [ ! -f "run_power_generation_report.py" ]; then
    echo "ERROR: File run_power_generation_report.py tidak ditemukan."
    exit 1
fi

# Buat file executable
chmod +x run_power_generation_report.py

# Jalankan script Python
if [ "$1" = "--single" ]; then
    echo "Menjalankan Power Generation Report untuk plant tertentu..."
    $PYTHON_CMD run_power_generation_report.py --single "$2" "$3"
else
    echo "Menjalankan Power Generation Report untuk semua plant..."
    $PYTHON_CMD run_power_generation_report.py "$1"
fi

echo
echo "Waktu selesai: $(date)"
echo "============================================================"

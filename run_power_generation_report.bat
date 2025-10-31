@echo off
REM Batch script untuk menjalankan Power Generation Report di Windows
REM Penggunaan:
REM   run_power_generation_report.bat                    - Semua plant, kemarin
REM   run_power_generation_report.bat 2025-01-20         - Semua plant, tanggal tertentu
REM   run_power_generation_report.bat --single 1628944 2025-01-20  - Plant tertentu

echo ============================================================
echo Power Generation Report - Windows Batch Script
echo ============================================================
echo Waktu mulai: %date% %time%
echo.

REM Cek apakah Python tersedia
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python tidak ditemukan. Pastikan Python sudah terinstall dan ada di PATH.
    pause
    exit /b 1
)

REM Cek apakah file script ada
if not exist "run_power_generation_report.py" (
    echo ERROR: File run_power_generation_report.py tidak ditemukan.
    pause
    exit /b 1
)

REM Jalankan script Python
if "%1"=="--single" (
    echo Menjalankan Power Generation Report untuk plant tertentu...
    python run_power_generation_report.py --single %2 %3
) else (
    echo Menjalankan Power Generation Report untuk semua plant...
    python run_power_generation_report.py %1
)

echo.
echo Waktu selesai: %date% %time%
echo ============================================================
pause

@echo off
echo ========================================
echo PLANT PERFORMANCE REPORT GENERATOR
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python tidak ditemukan. Pastikan Python sudah terinstall.
    pause
    exit /b 1
)

REM Check if required packages are installed
echo Checking required packages...
python -c "import pandas, openpyxl" >nul 2>&1
if errorlevel 1 (
    echo Installing required packages...
    pip install pandas openpyxl python-dotenv requests
)

echo.
echo Starting Plant Report Generator...
echo.

REM Run the main script
python plant_report_main.py

echo.
echo Press any key to exit...
pause >nul

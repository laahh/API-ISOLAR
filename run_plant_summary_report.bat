@echo off
echo ========================================
echo Plant Summary Report Generator
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

REM Check if required files exist
if not exist "plant_summary_report.py" (
    echo Error: plant_summary_report.py not found
    echo Please make sure the file exists in the current directory
    pause
    exit /b 1
)

echo Python is installed. Starting report generator...
echo.

REM Run the report generator
python run_plant_summary_report.py %*

echo.
echo Press any key to exit...
pause >nul


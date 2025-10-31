@echo off
echo ========================================
echo iSolarCloud API Data Fetcher
echo ========================================
echo.

echo Menginstall dependencies...
pip install -r requirements.txt

echo.
echo Pilih opsi:
echo 1. Jalankan aplikasi utama
echo 2. Lihat daftar device
echo 3. Lihat daftar plant/station
echo 4. Test koneksi API
echo 5. Test monitoring endpoints
echo 6. Test endpoint realtime
echo 7. Lihat hasil monitoring
echo 8. Test comprehensive report
echo 9. Test historical data
echo.
set /p choice="Masukkan pilihan (1-9): "

if "%choice%"=="1" (
    echo.
    echo Menjalankan aplikasi utama...
    python main.py
) else if "%choice%"=="2" (
    echo.
    echo Menampilkan daftar device...
    python main.py --list-devices
) else if "%choice%"=="3" (
    echo.
    echo Menampilkan daftar plant/station...
    python main.py --list-plants
) else if "%choice%"=="4" (
    echo.
    echo Testing koneksi API...
    python test_correct_api.py
) else if "%choice%"=="5" (
    echo.
    echo Testing monitoring endpoints...
    python test_monitoring.py
) else if "%choice%"=="6" (
    echo.
    echo Testing endpoint realtime...
    python test_realtime.py
) else if "%choice%"=="7" (
    echo.
    echo Menampilkan hasil monitoring...
    python show_monitoring_results.py
) else if "%choice%"=="8" (
    echo.
    echo Testing comprehensive report...
    python test_comprehensive_report.py
) else if "%choice%"=="9" (
    echo.
    echo Testing historical data...
    python test_historical_data.py
) else (
    echo Pilihan tidak valid
)

echo.
pause

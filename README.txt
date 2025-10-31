iSolarCloud API Data Fetcher
============================

Project ini digunakan untuk menarik data dari API iSolarCloud dan menyimpannya ke file Excel.

INSTALASI
---------
1. Install Python 3.7 atau lebih baru
2. Install dependencies:
   pip install -r requirements.txt

PENGGUNAAN
----------
1. Jalankan script utama:
   python main.py

2. Pilih mode pengambilan data:
   - Mode 1: Ambil semua data dari semua device
   - Mode 2: Ambil data device tertentu
   - Mode 3: Ambil data monitoring semua plant
   - Mode 4: Ambil data monitoring plant tertentu
   - Mode 5: Ambil report komprehensif plant tertentu
   - Mode 6: Ambil data historis per menit plant tertentu
   - Mode 7: Test koneksi saja

3. Untuk melihat daftar device:
   python main.py --list-devices

4. Untuk melihat daftar plant/station:
   python main.py --list-plants

5. Untuk test monitoring endpoints:
   python test_monitoring.py

6. Untuk test endpoint realtime:
   python test_realtime.py

7. Untuk melihat hasil monitoring:
   python show_monitoring_results.py

8. Untuk test comprehensive report:
   python test_comprehensive_report.py

9. Untuk test historical data:
   python test_historical_data.py

FILE OUTPUT
-----------
Data akan disimpan dalam file Excel dengan format:
- isolarcloud_data_YYYYMMDD_HHMMSS.xlsx (untuk data device)
- isolarcloud_monitoring_data_YYYYMMDD_HHMMSS.xlsx (untuk data monitoring plant)
- isolarcloud_comprehensive_report_YYYYMMDD_HHMMSS.xlsx (untuk report komprehensif)
- isolarcloud_historical_minute_data_YYYYMMDD_HHMMSS.xlsx (untuk data historis per menit)

File Excel Device berisi beberapa sheet:
- Device Summary: Ringkasan data semua device
- Realtime Data: Data realtime dari semua device
- Energy Data: Data energi dari semua device
- Alarm Data: Data alarm dari semua device
- Detail Data: Data lengkap per device

File Excel Monitoring Plant berisi beberapa sheet:
- Plant Summary: Ringkasan data semua plant/station
- Monitoring Data: Data monitoring dari semua plant
- Plant Realtime Data: Data realtime dari semua plant
- Plant Energy Data: Data energi dari semua plant
- Plant Income Data: Data pendapatan dari semua plant
- Plant Devices: Data device per plant
- Plant Detail Data: Data lengkap per plant

File Excel Comprehensive Report berisi beberapa sheet:
- Executive Summary: Ringkasan eksekutif dengan total capacity, energy, income, CO2
- Plant Performance: Performance detail per plant
- Device Performance: Performance detail per device
- Realtime Data: Data realtime dengan measuring points
- Daily Energy: Data energi harian
- Monthly Energy: Data energi bulanan
- Yearly Energy: Data energi tahunan
- Minute Power Data: Data power per menit
- Raw Data: Data mentah dari semua endpoint

File Excel Historical Minute Data berisi beberapa sheet:
- Historical Summary: Ringkasan data historis per menit
- Raw Historical Data: Data mentah dengan konversi nama yang mudah dipahami
- Power Data: Data power (Active, Reactive, DC, Apparent)
- Voltage Data: Data tegangan (Phase A/B/C, Line voltages, Bus voltage)
- Current Data: Data arus (Phase A/B/C currents)
- Temperature Data: Data suhu (Internal air, Module temperatures)
- Energy Data: Data energi (Today, Total, Month, Year)
- MPPT Data: Data MPPT (Voltage dan Current untuk setiap MPPT)
- String Data: Data string (Voltage untuk setiap string)

KONFIGURASI
-----------
Kredensial API sudah dikonfigurasi di file config.py:
- Base URL: https://gateway.isolarcloud.com.hk/openapi
- Appkey: 0697F927AC6DD0876443371CD62FCBAC
- Secret key: x4uk2zsjspi7qw7283c0hcksnyi8mqsz
- Token: 625712_0c613a6e5c6b4883b3c89f82a14f6b10
- PS ID: 1628944
- RSA public key: MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCH0Pjj8Gaid7RVkDlySeG1i0iTcL0-hpwlPxUMdZwLH2ilWeu3NojMkRqLc6eMMId9eFFIOPAypVYwplLJ3kM0UJThIc72tv10vjC4LU_3zFwDG4t1nBgt1DkJd3bojsp-SyhaXlTkdAnaYPSc-l7IqW_nzEfh3HLB3CNoO_c3xwIDAQAB

TROUBLESHOOTING
---------------
1. Jika terjadi error koneksi, periksa:
   - Koneksi internet
   - Kredensial API
   - Status server iSolarCloud

2. Jika error import module:
   - Pastikan semua dependencies terinstall
   - Jalankan: pip install -r requirements.txt

3. Jika error export Excel:
   - Pastikan folder memiliki permission write
   - Pastikan tidak ada file Excel yang sedang dibuka

SUPPORT
-------
Untuk bantuan lebih lanjut, hubungi developer atau lihat dokumentasi API di:
https://developer-api.isolarcloud.com/

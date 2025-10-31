PLANT PERFORMANCE REPORT GENERATOR
=====================================

Generator untuk membuat report performa plant dengan filter harian, mingguan, dan bulanan.

FITUR UTAMA
-----------
- Report harian dengan data yield dan power realtime
- Report mingguan dengan agregasi data harian
- Report bulanan dengan agregasi data bulanan
- Export ke Excel dengan format yang sesuai
- Filter berdasarkan periode custom
- Support untuk semua plant yang tersedia

CARA MENJALANKAN
----------------

1. Windows:
   - Double-click file `run_plant_report.bat`
   - Atau jalankan: `python plant_report_main.py`

2. Linux/Mac:
   - Jalankan: `chmod +x run_plant_report.sh`
   - Kemudian: `./run_plant_report.sh`
   - Atau jalankan: `python3 plant_report_main.py`

3. Manual:
   ```bash
   python plant_report_main.py
   ```

PILIHAN MENU
------------

1. Pilih Plant:
   - SDP PT PAS (1628944)
   - PH2 PT PAS (1628837)
   - PH3 PT PAS (1628814)
   - PH1 PT PAS (1628806)
   - PH4 PT PAS (1616916)
   - Custom Plant ID

2. Pilih Filter:
   - Harian (Daily): Data per hari
   - Mingguan (Weekly): Data per minggu
   - Bulanan (Monthly): Data per bulan

3. Pilih Periode:
   - Default: Periode otomatis berdasarkan filter
   - Custom: Masukkan tanggal mulai dan akhir

OUTPUT
------
Report akan diekspor ke file Excel dengan format:
- `plant_performance_[filter_type]_report_[timestamp].xlsx`

File Excel berisi beberapa sheet:
- Plant Performance: Data utama report
- Summary: Ringkasan statistik
- Plant Info: Informasi plant

KOLOM REPORT
------------
- Plant name: Nama plant
- Time: Waktu/tanggal data
- Installed power(kWp): Kapasitas terpasang
- Real-time power(kW): Daya realtime
- Daily yield(kWh): Yield harian
- Total yield(kWh): Total yield
- Daily equivalent hours(h): Jam ekuivalen harian
- Daily consumption(kWh): Konsumsi harian (tidak tersedia di API)
- Total power consumption(kW): Total konsumsi daya (tidak tersedia di API)
- Daily feed-in(kWh): Feed-in harian (tidak tersedia di API)
- Total feed-in(kWh): Total feed-in (tidak tersedia di API)
- Energy purchased today(kWh): Energi yang dibeli hari ini (tidak tersedia di API)
- Total purchased energy(kWh): Total energi yang dibeli (tidak tersedia di API)
- Daily load consumption(kWh): Konsumsi beban harian (tidak tersedia di API)

COMMAND LINE OPTIONS
--------------------

1. Lihat daftar plant:
   ```bash
   python plant_report_main.py --list-plants
   ```

2. Test report generator:
   ```bash
   python plant_report_main.py --test
   ```

CONTOH PENGGUNAAN
-----------------

1. Report harian untuk SDP PT PAS:
   - Pilih plant: 1 (SDP PT PAS)
   - Pilih filter: 1 (Harian)
   - Pilih periode: 1 (Default)

2. Report mingguan untuk PH2 PT PAS dengan periode custom:
   - Pilih plant: 2 (PH2 PT PAS)
   - Pilih filter: 2 (Mingguan)
   - Pilih periode: 2 (Custom)
   - Masukkan tanggal mulai: 2025-10-01
   - Masukkan tanggal akhir: 2025-10-31

3. Report bulanan untuk plant custom:
   - Pilih plant: 6 (Custom Plant ID)
   - Masukkan Plant ID: 1628814
   - Pilih filter: 3 (Bulanan)
   - Pilih periode: 1 (Default)

TROUBLESHOOTING
---------------

1. Error "Python tidak ditemukan":
   - Pastikan Python sudah terinstall
   - Pastikan Python ada di PATH

2. Error "Module not found":
   - Jalankan: `pip install pandas openpyxl python-dotenv requests`

3. Error "API connection failed":
   - Periksa koneksi internet
   - Periksa kredensial API di config.py

4. Error "Plant not found":
   - Pastikan Plant ID benar
   - Gunakan `--list-plants` untuk melihat daftar plant

5. Error "No data found":
   - Plant mungkin tidak memiliki data pada periode tersebut
   - Coba periode yang berbeda
   - Periksa apakah plant aktif

FILE YANG DIBUTUHKAN
--------------------
- plant_report_main.py: Script utama
- report_generator.py: Class generator report
- isolarcloud_api.py: API client
- config.py: Konfigurasi API
- requirements.txt: Dependencies

DEPENDENCIES
------------
- pandas: Untuk manipulasi data
- openpyxl: Untuk export Excel
- python-dotenv: Untuk environment variables
- requests: Untuk HTTP requests

KONFIGURASI API
---------------
Kredensial API sudah dikonfigurasi di config.py:
- Base URL: https://gateway.isolarcloud.com.hk/openapi
- Appkey: 0697F927AC6DD0876443371CD62FCBAC
- Secret key: x4uk2zsjspi7qw7283c0hcksnyi8mqsz
- Token: 625712_0c613a6e5c6b4883b3c89f82a14f6b10

NOTES
-----
- Beberapa kolom report (consumption, feed-in, purchased energy) tidak tersedia di API iSolarCloud
- Data realtime mungkin tidak tersedia jika plant tidak aktif
- Report akan otomatis menghitung jam ekuivalen harian
- File Excel akan tersimpan di direktori yang sama dengan script

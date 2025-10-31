# Power Generation Report - iSolarCloud API

Sistem untuk mengambil data power generation per jam dari API iSolarCloud dan menyimpannya ke database MySQL, sesuai dengan format report yang ditampilkan dalam gambar.

## Fitur

- ✅ Mengambil data power generation per jam dari API iSolarCloud
- ✅ Menyimpan data ke database MySQL dengan struktur yang sesuai
- ✅ Support untuk single plant atau semua plant
- ✅ Export data ke Excel (opsional)
- ✅ Preview data langsung di terminal
- ✅ Script otomatis untuk Windows dan Linux/Mac

## Struktur Data

Report menampilkan data per jam dengan kolom-kolom berikut:

| Kolom | Deskripsi | Unit |
|-------|-----------|------|
| Plant name | Nama plant/station | - |
| Time | Waktu per jam | YYYY-MM-DD HH:MM |
| Installed power | Daya terpasang | kWp |
| Real-time power | Daya real-time | kW |
| Daily yield | Energi harian | kWh |
| Total yield | Total energi | kWh |
| Daily equivalent hours | Jam equivalent harian | h |
| Daily consumption | Konsumsi harian | kWh |
| Total power consumption | Total daya konsumsi | kW |

## Instalasi

1. Pastikan Python 3.7+ sudah terinstall
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Konfigurasi database MySQL di `config.py`:
```python
class DatabaseConfig:
    DB_HOST = 'localhost'
    DB_PORT = 3306
    DB_NAME = 'pas'
    DB_USER = 'root'
    DB_PASSWORD = 'your_password'
```

4. Konfigurasi API iSolarCloud di `config.py`:
```python
class ISolarCloudConfig:
    APP_KEY = 'your_app_key'
    SECRET_KEY = 'your_secret_key'
    TOKEN = 'your_token'
    PS_ID = 1628944  # Plant ID default
```

## Penggunaan

### 1. Melalui Main Script

Jalankan script utama dan pilih opsi:
```bash
python main.py
```

Pilih opsi:
- **16**: Power Generation Report untuk plant tertentu
- **17**: Power Generation Report untuk semua plant  
- **18**: Lihat data dari database

### 2. Script Otomatis

#### Windows
```cmd
# Semua plant, kemarin
run_power_generation_report.bat

# Semua plant, tanggal tertentu
run_power_generation_report.bat 2025-01-20

# Plant tertentu
run_power_generation_report.bat --single 1628944 2025-01-20
```

#### Linux/Mac
```bash
# Semua plant, kemarin
./run_power_generation_report.sh

# Semua plant, tanggal tertentu
./run_power_generation_report.sh 2025-01-20

# Plant tertentu
./run_power_generation_report.sh --single 1628944 2025-01-20
```

### 3. Script Test

```bash
# Test single plant
python test_power_generation_report.py

# Test semua plant
python test_power_generation_report.py --all-plants
```

## Database Schema

### Tabel `isolar_power_generation_reports`
Menyimpan data per jam:
- `ps_id`: Plant ID
- `plant_name`: Nama plant
- `report_date`: Tanggal report (YYYY-MM-DD)
- `report_hour`: Jam (0-23)
- `installed_power_kwp`: Daya terpasang (kWp)
- `realtime_power_kw`: Daya real-time (kW)
- `daily_yield_kwh`: Energi harian (kWh)
- `total_yield_kwh`: Total energi (kWh)
- `daily_equivalent_hours`: Jam equivalent harian (h)
- `daily_consumption_kwh`: Konsumsi harian (kWh)
- `total_power_consumption_kw`: Total daya konsumsi (kW)

### Tabel `isolar_power_generation_summary`
Menyimpan ringkasan harian:
- `ps_id`: Plant ID
- `plant_name`: Nama plant
- `report_date`: Tanggal report (YYYY-MM-DD)
- `total_daily_yield_kwh`: Total energi harian (kWh)
- `max_realtime_power_kw`: Daya maksimum (kW)
- `avg_realtime_power_kw`: Daya rata-rata (kW)
- `total_daily_equivalent_hours`: Total jam equivalent harian (h)

## API Endpoints yang Digunakan

1. **getPlantList**: Mendapatkan daftar plant
2. **getDeviceList**: Mendapatkan daftar device per plant
3. **getDevicePointMinuteDataList**: Mendapatkan data historis per menit
4. **getDeviceRealTimeData**: Mendapatkan data real-time

## Contoh Output

```
📋 Preview Power Generation Report:
Plant: SDP PT PAS
Tanggal: 2025-01-20
Installed Power: 158.76 kWp

Data per jam (jam 6-18):
------------------------------------------------------------------------------------------------------------------------
Time       Power (kW)   Daily Yield (kWh)  Total Yield (kWh)    Eq. Hours (h)
------------------------------------------------------------------------------------------------------------------------
06:00      0.00         0.00               34602.20            0.00
07:00      15.50        15.50              34617.70            0.10
08:00      45.20        61.00              34678.20            0.38
09:00      78.90        140.50             34758.70            0.88
10:00      95.30        236.20             34854.40            1.49
11:00      102.80       339.50             34957.70            2.14
12:00      91.73        431.80             35049.50            2.72
13:00      88.40        520.70             35138.40            3.28
14:00      75.60        596.80             35214.50            3.76
15:00      58.20        655.50             35273.20            4.13
16:00      35.40        691.40             35309.10            4.35
17:00      18.70        710.60             35328.30            4.48
18:00      0.00         710.60             35328.30            4.48
------------------------------------------------------------------------------------------------------------------------
```

## Troubleshooting

### Error Koneksi Database
- Pastikan MySQL server berjalan
- Periksa konfigurasi database di `config.py`
- Pastikan database `pas` sudah dibuat

### Error Koneksi API
- Periksa kredensial API di `config.py`
- Pastikan token masih valid
- Periksa koneksi internet

### Error Data Kosong
- Pastikan plant memiliki device yang aktif
- Periksa tanggal report (data mungkin belum tersedia)
- Pastikan plant ID benar

## File yang Dibuat

- `isolarcloud_api.py`: API client dengan fungsi power generation report
- `database_exporter.py`: Export data ke database
- `database_models.py`: Model database untuk power generation report
- `main.py`: Script utama dengan opsi baru
- `test_power_generation_report.py`: Script test
- `run_power_generation_report.py`: Script otomatis
- `run_power_generation_report.bat`: Batch script Windows
- `run_power_generation_report.sh`: Shell script Linux/Mac

## Lisensi

Proyek ini menggunakan lisensi yang sama dengan proyek utama.

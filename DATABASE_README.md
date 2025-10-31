# iSolarCloud API dengan Database MySQL

Project ini telah diupdate untuk menggunakan database MySQL sebagai pengganti Excel export. Data dari API iSolarCloud akan disimpan ke database MySQL untuk analisis dan query yang lebih efisien.

## Fitur Baru

### 1. Database MySQL Integration
- **Database Models**: Model SQLAlchemy untuk semua jenis data (Plant, Device, Historical Data, dll)
- **Hybrid Exporter**: Bisa export ke Excel, Database, atau keduanya
- **Connection Pooling**: Optimasi koneksi database dengan pool
- **UTF-8 Support**: Full support untuk karakter Unicode

### 2. Tabel Database
- `plants` - Data plant/station
- `devices` - Data device/inverter
- `plant_monitoring` - Data monitoring plant
- `plant_realtime` - Data realtime plant
- `plant_energy` - Data energi plant
- `plant_income` - Data pendapatan plant
- `device_realtime` - Data realtime device
- `device_energy` - Data energi device
- `device_alarm` - Data alarm device
- `historical_data` - Data historis per menit
- `comprehensive_reports` - Report komprehensif

## Instalasi dan Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database MySQL

#### Opsi A: Menggunakan Setup Script
```bash
python setup_mysql_database.py
```

#### Opsi B: Manual Setup
1. Pastikan MySQL server sudah running
2. Buat database:
```sql
CREATE DATABASE isolarcloud_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

3. Buat user (opsional):
```sql
CREATE USER 'isolarcloud_user'@'localhost' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON isolarcloud_db.* TO 'isolarcloud_user'@'localhost';
FLUSH PRIVILEGES;
```

### 3. Konfigurasi Database
Edit file `config.py` atau buat file `.env`:
```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=isolarcloud_db
DB_USER=root
DB_PASSWORD=your_password
```

## Penggunaan

### 1. Menjalankan Aplikasi Utama
```bash
python main.py
```

Pilih export destination:
- **Excel saja**: Export ke file Excel seperti sebelumnya
- **Database saja**: Simpan ke database MySQL
- **Excel dan Database**: Export ke keduanya

### 2. Test Database
```bash
python test_database_implementation.py
```

### 3. Lihat Data dari Database
Gunakan menu "8. Lihat summary data dari database" di aplikasi utama untuk melihat data yang sudah tersimpan.

## Struktur Data

### Plant Data
- Informasi dasar plant (nama, lokasi, kapasitas)
- Data monitoring, realtime, energi, dan pendapatan
- Relasi dengan devices

### Device Data
- Informasi device (SN, nama, tipe, model)
- Data realtime, energi, dan alarm
- Relasi dengan plant

### Historical Data
- Data historis per menit dengan semua parameter:
  - Power measurements (active, reactive, DC, apparent)
  - Voltage measurements (phase dan line voltages)
  - Current measurements (phase currents)
  - Temperature measurements (internal dan module)
  - Energy measurements (today, total, month, year)
  - MPPT measurements (8 channels)
  - String measurements (10 channels)

## Query Database

### Contoh Query SQL

#### 1. Lihat semua plant
```sql
SELECT ps_id, ps_name, ps_location, total_capacity_value, total_capacity_unit 
FROM plants 
ORDER BY ps_id;
```

#### 2. Lihat device per plant
```sql
SELECT p.ps_name, d.device_sn, d.device_name, d.device_type, d.dev_status
FROM plants p
LEFT JOIN devices d ON p.ps_id = d.ps_id
ORDER BY p.ps_id, d.device_sn;
```

#### 3. Data historis power terbaru
```sql
SELECT ps_key, device_sn, timestamp, active_power, dc_power
FROM historical_data
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 1 HOUR)
ORDER BY timestamp DESC
LIMIT 100;
```

#### 4. Rata-rata power per hari
```sql
SELECT DATE(timestamp) as date, 
       AVG(active_power) as avg_power,
       MAX(active_power) as max_power
FROM historical_data
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 7 DAY)
GROUP BY DATE(timestamp)
ORDER BY date DESC;
```

## File Utama

- `main.py` - Aplikasi utama dengan menu hybrid export
- `database_models.py` - Model SQLAlchemy untuk MySQL
- `database_exporter.py` - Exporter untuk database MySQL
- `hybrid_exporter.py` - Exporter yang bisa ke Excel dan/atau Database
- `config.py` - Konfigurasi API dan Database
- `setup_mysql_database.py` - Script setup database
- `test_database_implementation.py` - Test implementasi database

## Troubleshooting

### Error Koneksi Database
1. Pastikan MySQL server running
2. Cek konfigurasi host, port, user, password
3. Pastikan database sudah dibuat
4. Cek firewall jika menggunakan remote MySQL

### Error Permission
1. Pastikan user memiliki permission CREATE, INSERT, SELECT, UPDATE
2. Untuk root user, pastikan password benar

### Error Charset
1. Database sudah dibuat dengan charset utf8mb4
2. Connection string sudah include charset=utf8mb4

## Keuntungan Database vs Excel

### Database MySQL
- ✅ Query data yang kompleks
- ✅ Analisis data real-time
- ✅ Backup dan recovery mudah
- ✅ Concurrent access
- ✅ Indexing untuk performa
- ✅ Relasi antar tabel
- ✅ Data integrity

### Excel
- ✅ Mudah dibuka dan dilihat
- ✅ Format yang familiar
- ✅ Bisa di-email dan share
- ✅ Chart dan pivot table
- ❌ Tidak bisa query kompleks
- ❌ Tidak ada relasi data
- ❌ File size terbatas

## Next Steps

1. **Dashboard Web**: Buat dashboard web untuk visualisasi data
2. **API REST**: Buat API untuk akses data dari aplikasi lain
3. **Automated Reports**: Generate report otomatis dari database
4. **Data Analytics**: Analisis trend dan performa menggunakan SQL
5. **Alert System**: Sistem notifikasi berdasarkan data real-time

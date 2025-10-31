# Plant Summary Report Generator

Fitur untuk membuat report summary plant dengan format tabel seperti yang ditampilkan dalam gambar.

## Fitur

- **Plant Summary Report**: Report dengan format tabel yang menampilkan:
  - Plant name
  - Installed power(kWp)
  - Grid connection date
  - Yield today (kWh)
  - Total yield(kWh)
  - Equivalent hours(h)
  - Revenue today
  - Total CO2 reduction(kg)
  - Plant address
  - Inverter S/N

- **Export ke Excel**: Report dapat diekspor ke file Excel dengan formatting yang baik
- **Multiple Plants**: Support untuk generate report semua plants sekaligus
- **Real-time Data**: Mengambil data real-time dari API iSolarCloud

## File yang Dibuat

1. `plant_summary_report.py` - Main generator class
2. `run_plant_summary_report.py` - Script untuk menjalankan generator
3. `run_plant_summary_report.bat` - Batch file untuk Windows
4. `run_plant_summary_report.sh` - Shell script untuk Linux/Mac

## Cara Penggunaan

### 1. Menggunakan Python Script

```bash
# Generate report untuk plant default
python run_plant_summary_report.py

# Generate report untuk plant tertentu
python run_plant_summary_report.py --plant-id 1628944

# Generate report untuk semua plants
python run_plant_summary_report.py --all-plants

# Generate dengan nama file output tertentu
python run_plant_summary_report.py --output "my_report.xlsx"
```

### 2. Menggunakan Batch File (Windows)

```cmd
# Generate report untuk plant default
run_plant_summary_report.bat

# Generate report untuk plant tertentu
run_plant_summary_report.bat --plant-id 1628944

# Generate report untuk semua plants
run_plant_summary_report.bat --all-plants
```

### 3. Menggunakan Shell Script (Linux/Mac)

```bash
# Make executable
chmod +x run_plant_summary_report.sh

# Generate report untuk plant default
./run_plant_summary_report.sh

# Generate report untuk plant tertentu
./run_plant_summary_report.sh --plant-id 1628944

# Generate report untuk semua plants
./run_plant_summary_report.sh --all-plants
```

## Output

Report akan menghasilkan file Excel dengan format:
- **Plant Summary**: Sheet utama dengan data summary
- **Plant Info**: Informasi detail plant
- **Device Info**: Informasi device/inverter
- **Data Source**: Informasi sumber data dan metadata

## Contoh Output

File Excel akan berisi tabel dengan kolom:
- Plant name: SDP PT PAS
- Installed power(kWp): 158.760
- Grid connection date: 2025-07-16
- Yield today (kWh): 643.70
- Total yield(kWh): 31174.80
- Equivalent hours(h): 4.05
- Revenue today: 666,731.59(IDR)
- Total CO2 reduction(kg): 641.77
- Plant address: Jl. Kaliabang Dukuh, RT.002/RW.009, Pejuang...
- Inverter S/N: A24A2121840

## Dependencies

- pandas
- openpyxl
- requests
- python-dotenv

## Konfigurasi

Pastikan file `config.py` sudah dikonfigurasi dengan benar:
- APP_KEY
- SECRET_KEY
- TOKEN
- PS_ID (default plant ID)

## Troubleshooting

1. **Error: Plant not found**
   - Pastikan PS_ID yang digunakan benar
   - Cek koneksi ke API

2. **Error: Failed to get devices**
   - Pastikan plant memiliki device yang terdaftar
   - Cek koneksi ke API

3. **Error: Python not found**
   - Install Python 3.6+
   - Pastikan Python ada di PATH

## Contoh Penggunaan Programmatic

```python
from plant_summary_report import PlantSummaryReportGenerator

# Initialize generator
generator = PlantSummaryReportGenerator()

# Generate report untuk plant tertentu
report_data = generator.generate_plant_summary_report(ps_id=1628944)

# Export ke Excel
excel_file = generator.export_to_excel(report_data)

# Generate report untuk semua plants
all_plants_data = generator.generate_all_plants_summary_report()
excel_file = generator.export_all_plants_to_excel(all_plants_data)
```


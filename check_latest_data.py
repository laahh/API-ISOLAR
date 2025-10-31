#!/usr/bin/env python3
"""
Script untuk melihat data terbaru di database
"""

from database_exporter import DatabaseExporter
from datetime import datetime, timedelta

def check_latest_data():
    """Cek data terbaru di database"""
    print("=" * 60)
    print("Check Latest Data in Database")
    print("=" * 60)
    
    db_exporter = DatabaseExporter()
    test_date = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
    
    # Ambil data terbaru
    hourly_data = db_exporter.get_power_generation_hourly_data(ps_id=1628944, report_date=test_date)
    if hourly_data:
        print(f"Data terbaru di database untuk tanggal {test_date}:")
        print("Sample data (jam 6-12):")
        print("-" * 80)
        print("Hour   Power (kW)   Daily Yield (kWh)  Total Yield (kWh)")
        print("-" * 80)
        
        for i, record in enumerate(hourly_data):
            if 6 <= i <= 12:  # Jam 6-12
                hour = record.get('report_hour') or 0
                power = record.get('realtime_power_kw') or 0
                yield_val = record.get('daily_yield_kwh') or 0
                total = record.get('total_yield_kwh') or 0
                print(f"{hour:<6} {power:<12} {yield_val:<18} {total:<18}")
        
        print("-" * 80)
        
        # Tampilkan summary
        summaries = db_exporter.get_power_generation_report_summary(ps_id=1628944, report_date=test_date)
        if summaries:
            latest_summary = summaries[-1]
            print("Latest Summary:")
            print(f"  Max Power: {latest_summary.get('max_realtime_power_kw')} kW")
            print(f"  Daily Yield: {latest_summary.get('total_daily_yield_kwh')} kWh")
            print(f"  Equivalent Hours: {latest_summary.get('total_daily_equivalent_hours')} h")
    else:
        print("Tidak ada data ditemukan")

if __name__ == "__main__":
    check_latest_data()

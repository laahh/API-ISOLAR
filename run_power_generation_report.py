#!/usr/bin/env python3
"""
Script untuk menjalankan Power Generation Report secara otomatis
"""

import sys
import os
from datetime import datetime, timedelta
from isolarcloud_api import ISolarCloudAPI
from database_exporter import DatabaseExporter
from config import ISolarCloudConfig

def run_power_generation_report():
    """Jalankan power generation report untuk semua plant"""
    print("=" * 60)
    print("Power Generation Report - Automated Run")
    print("=" * 60)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Inisialisasi API client
    print("Menginisialisasi API client...")
    api_client = ISolarCloudAPI()
    
    # Inisialisasi Database exporter
    print("Menginisialisasi Database exporter...")
    db_exporter = DatabaseExporter()
    
    try:
        # Test koneksi database
        print("Testing koneksi database...")
        db_connected = db_exporter.test_database_connection()
        if db_connected:
            print("✅ Koneksi database berhasil")
        else:
            print("⚠️ Koneksi database gagal")
            return False
        
        # Test koneksi API
        print("Testing koneksi API...")
        test_response = api_client.get_device_list()
        if "error" in test_response or test_response.get("result_code") != "1":
            print(f"⚠️ API test gagal: {test_response.get('result_msg', test_response.get('error', 'Unknown error'))}")
            return False
        else:
            print("✅ Koneksi API berhasil")
        
        print()
        
        # Tentukan tanggal report
        if len(sys.argv) > 1:
            report_date = sys.argv[1]
            try:
                # Validasi format tanggal
                datetime.strptime(report_date, "%Y-%m-%d")
            except ValueError:
                print("❌ Format tanggal tidak valid. Gunakan format YYYY-MM-DD")
                return False
        else:
            # Default ke kemarin
            report_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        
        print(f"📅 Tanggal report: {report_date}")
        
        # Ambil power generation report untuk semua plant
        print("\n🔄 Mengambil Power Generation Report untuk semua plant...")
        all_plants_report = api_client.get_all_plants_power_generation_report(report_date=report_date)
        
        if all_plants_report.get("result_code") == "1":
            print("✅ Berhasil mengambil power generation report untuk semua plant")
            
            # Simpan ke database
            print("📊 Menyimpan data ke database...")
            success = db_exporter.export_all_plants_power_generation_report(all_plants_report)
            if success:
                print("✅ Berhasil menyimpan ke database")
            else:
                print("❌ Gagal menyimpan ke database")
                return False
            
            # Tampilkan summary
            result_data = all_plants_report.get("result_data", {})
            plants_report = result_data.get("plants_report", [])
            total_plants = result_data.get("total_plants", 0)
            
            print(f"\n📋 Summary:")
            print(f"Tanggal: {result_data.get('report_date', 'Unknown')}")
            print(f"Total Plants: {total_plants}")
            print(f"Plants dengan data: {len(plants_report)}")
            
            print("\nSummary per plant:")
            print("-" * 100)
            print(f"{'Plant ID':<12} {'Plant Name':<20} {'Max Power (kW)':<15} {'Daily Yield (kWh)':<18}")
            print("-" * 100)
            
            total_daily_yield = 0
            total_max_power = 0
            
            for plant_report in plants_report:
                plant_info = plant_report.get("plant_info", {})
                summary = plant_report.get("summary", {})
                
                ps_id = plant_info.get("ps_id", "")
                ps_name = plant_info.get("ps_name", "Unknown")
                max_power = summary.get("max_realtime_power", 0)
                daily_yield = summary.get("total_daily_yield", 0)
                
                total_daily_yield += daily_yield
                total_max_power += max_power
                
                print(f"{ps_id:<12} {ps_name:<20} {max_power:<15} {daily_yield:<18}")
            
            print("-" * 100)
            print(f"{'TOTAL':<12} {'':<20} {total_max_power:<15} {total_daily_yield:<18}")
            print("-" * 100)
            
            print(f"\n✅ Power Generation Report berhasil dijalankan untuk tanggal {report_date}")
            print(f"📊 Total Daily Yield: {total_daily_yield:.2f} kWh")
            print(f"⚡ Total Max Power: {total_max_power:.2f} kW")
            
            return True
            
        else:
            print(f"❌ Gagal mengambil power generation report untuk semua plant: {all_plants_report.get('result_msg', 'Unknown error')}")
            return False
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        print(f"\nWaktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

def run_single_plant_report():
    """Jalankan power generation report untuk plant tertentu"""
    print("=" * 60)
    print("Power Generation Report - Single Plant")
    print("=" * 60)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Inisialisasi API client
    print("Menginisialisasi API client...")
    api_client = ISolarCloudAPI()
    
    # Inisialisasi Database exporter
    print("Menginisialisasi Database exporter...")
    db_exporter = DatabaseExporter()
    
    try:
        # Test koneksi database
        print("Testing koneksi database...")
        db_connected = db_exporter.test_database_connection()
        if db_connected:
            print("✅ Koneksi database berhasil")
        else:
            print("⚠️ Koneksi database gagal")
            return False
        
        # Test koneksi API
        print("Testing koneksi API...")
        test_response = api_client.get_device_list()
        if "error" in test_response or test_response.get("result_code") != "1":
            print(f"⚠️ API test gagal: {test_response.get('result_msg', test_response.get('error', 'Unknown error'))}")
            return False
        else:
            print("✅ Koneksi API berhasil")
        
        print()
        
        # Tentukan plant ID dan tanggal report
        if len(sys.argv) > 2:
            ps_id = int(sys.argv[1])
            report_date = sys.argv[2]
            try:
                # Validasi format tanggal
                datetime.strptime(report_date, "%Y-%m-%d")
            except ValueError:
                print("❌ Format tanggal tidak valid. Gunakan format YYYY-MM-DD")
                return False
        else:
            print("❌ Gunakan: python run_power_generation_report.py <plant_id> <date>")
            print("   Contoh: python run_power_generation_report.py 1628944 2025-01-20")
            return False
        
        print(f"🏭 Plant ID: {ps_id}")
        print(f"📅 Tanggal report: {report_date}")
        
        # Ambil power generation report untuk plant tertentu
        print(f"\n🔄 Mengambil Power Generation Report untuk plant {ps_id}...")
        report_data = api_client.get_power_generation_report(ps_id=ps_id, report_date=report_date)
        
        if report_data.get("result_code") == "1":
            print("✅ Berhasil mengambil power generation report")
            
            # Simpan ke database
            print("📊 Menyimpan data ke database...")
            success = db_exporter.export_power_generation_report(report_data)
            if success:
                print("✅ Berhasil menyimpan ke database")
            else:
                print("❌ Gagal menyimpan ke database")
                return False
            
            # Tampilkan preview data
            result_data = report_data.get("result_data", {})
            hourly_data = result_data.get("hourly_data", [])
            plant_info = result_data.get("plant_info", {})
            summary = result_data.get("summary", {})
            
            print(f"\n📋 Summary:")
            print(f"Plant: {plant_info.get('ps_name', 'Unknown')}")
            print(f"Installed Power: {plant_info.get('installed_power_kwp', 0)} kWp")
            print(f"Max Power: {summary.get('max_realtime_power', 0)} kW")
            print(f"Daily Yield: {summary.get('total_daily_yield', 0)} kWh")
            print(f"Equivalent Hours: {summary.get('total_daily_equivalent_hours', 0)} h")
            
            print("\nData per jam (jam 6-18):")
            print("-" * 120)
            print(f"{'Time':<10} {'Power (kW)':<12} {'Daily Yield (kWh)':<18} {'Total Yield (kWh)':<18} {'Eq. Hours (h)':<15}")
            print("-" * 120)
            
            for hour_data in hourly_data[6:19]:  # Jam 6-18
                time_str = hour_data.get("time", "").split(" ")[1]
                power = hour_data.get("realtime_power_kw", 0)
                daily_yield = hour_data.get("daily_yield_kwh", 0)
                total_yield = hour_data.get("total_yield_kwh", 0)
                eq_hours = hour_data.get("daily_equivalent_hours", 0)
                
                print(f"{time_str:<10} {power:<12} {daily_yield:<18} {total_yield:<18} {eq_hours:<15}")
            
            print("-" * 120)
            
            print(f"\n✅ Power Generation Report berhasil dijalankan untuk plant {ps_id} pada tanggal {report_date}")
            
            return True
            
        else:
            print(f"❌ Gagal mengambil power generation report: {report_data.get('result_msg', 'Unknown error')}")
            return False
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        print(f"\nWaktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--single":
        # Mode single plant
        run_single_plant_report()
    else:
        # Mode semua plant
        run_power_generation_report()

#!/usr/bin/env python3
"""
Script untuk test Power Generation Report dari API iSolarCloud
"""

import sys
import os
from datetime import datetime, timedelta
from isolarcloud_api import ISolarCloudAPI
from database_exporter import DatabaseExporter
from config import ISolarCloudConfig

def test_power_generation_report():
    """Test fungsi power generation report"""
    print("=" * 60)
    print("Test Power Generation Report")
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
            return
        
        # Test koneksi API
        print("Testing koneksi API...")
        test_response = api_client.get_device_list()
        if "error" in test_response or test_response.get("result_code") != "1":
            print(f"⚠️ API test gagal: {test_response.get('result_msg', test_response.get('error', 'Unknown error'))}")
            return
        else:
            print("✅ Koneksi API berhasil")
        
        print()
        
        # Test 1: Ambil power generation report untuk plant tertentu
        print("Test 1: Power Generation Report untuk plant tertentu")
        print("-" * 50)
        
        ps_id = ISolarCloudConfig.PS_ID
        report_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")  # Kemarin
        
        print(f"Plant ID: {ps_id}")
        print(f"Tanggal: {report_date}")
        
        report_data = api_client.get_power_generation_report(ps_id=ps_id, report_date=report_date)
        
        if report_data.get("result_code") == "1":
            print("✅ Berhasil mengambil power generation report")
            
            # Simpan ke database
            success = db_exporter.export_power_generation_report(report_data)
            if success:
                print("✅ Berhasil menyimpan ke database")
            else:
                print("❌ Gagal menyimpan ke database")
            
            # Tampilkan preview data
            result_data = report_data.get("result_data", {})
            hourly_data = result_data.get("hourly_data", [])
            plant_info = result_data.get("plant_info", {})
            
            print(f"\n📋 Preview Data:")
            print(f"Plant: {plant_info.get('ps_name', 'Unknown')}")
            print(f"Installed Power: {plant_info.get('installed_power_kwp', 0)} kWp")
            print(f"Total Records: {len(hourly_data)}")
            
            # Tampilkan beberapa sample data
            print("\nSample data (jam 6-12):")
            print("-" * 100)
            print(f"{'Time':<10} {'Power (kW)':<12} {'Daily Yield (kWh)':<18} {'Eq. Hours (h)':<15}")
            print("-" * 100)
            
            for hour_data in hourly_data[6:13]:  # Jam 6-12
                time_str = hour_data.get("time", "").split(" ")[1]
                power = hour_data.get("realtime_power_kw", 0)
                daily_yield = hour_data.get("daily_yield_kwh", 0)
                eq_hours = hour_data.get("daily_equivalent_hours", 0)
                
                print(f"{time_str:<10} {power:<12} {daily_yield:<18} {eq_hours:<15}")
            
            print("-" * 100)
            
        else:
            print(f"❌ Gagal mengambil power generation report: {report_data.get('result_msg', 'Unknown error')}")
        
        print()
        
        # Test 2: Lihat data dari database
        print("Test 2: Lihat data dari database")
        print("-" * 50)
        
        summaries = db_exporter.get_power_generation_report_summary(ps_id=ps_id, report_date=report_date)
        if summaries:
            print(f"✅ Ditemukan {len(summaries)} summary records di database")
            
            for summary in summaries:
                print(f"Plant: {summary.get('plant_name', 'Unknown')}")
                print(f"Date: {summary.get('report_date', 'Unknown')}")
                print(f"Max Power: {summary.get('max_realtime_power_kw', 0)} kW")
                print(f"Daily Yield: {summary.get('total_daily_yield_kwh', 0)} kWh")
                print(f"Equivalent Hours: {summary.get('total_daily_equivalent_hours', 0)} h")
        else:
            print("❌ Tidak ada data summary di database")
        
        # Test 3: Lihat data per jam dari database
        print("\nTest 3: Data per jam dari database")
        print("-" * 50)
        
        hourly_data = db_exporter.get_power_generation_hourly_data(ps_id=ps_id, report_date=report_date)
        if hourly_data:
            print(f"✅ Ditemukan {len(hourly_data)} hourly records di database")
            
            print("\nSample hourly data (jam 6-12):")
            print("-" * 100)
            print(f"{'Time':<10} {'Power (kW)':<12} {'Daily Yield (kWh)':<18} {'Eq. Hours (h)':<15}")
            print("-" * 100)
            
            for hour_data in hourly_data[6:13]:  # Jam 6-12
                time_str = hour_data.get("time", "").split(" ")[1]
                power = hour_data.get("realtime_power_kw", 0)
                daily_yield = hour_data.get("daily_yield_kwh", 0)
                eq_hours = hour_data.get("daily_equivalent_hours", 0)
                
                print(f"{time_str:<10} {power:<12} {daily_yield:<18} {eq_hours:<15}")
            
            print("-" * 100)
        else:
            print("❌ Tidak ada data hourly di database")
        
        print()
        print("✅ Semua test selesai!")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
    
    finally:
        print(f"\nWaktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

def test_all_plants_power_generation_report():
    """Test fungsi power generation report untuk semua plant"""
    print("=" * 60)
    print("Test Power Generation Report untuk Semua Plant")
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
            return
        
        # Test koneksi API
        print("Testing koneksi API...")
        test_response = api_client.get_device_list()
        if "error" in test_response or test_response.get("result_code") != "1":
            print(f"⚠️ API test gagal: {test_response.get('result_msg', test_response.get('error', 'Unknown error'))}")
            return
        else:
            print("✅ Koneksi API berhasil")
        
        print()
        
        # Test: Ambil power generation report untuk semua plant
        print("Test: Power Generation Report untuk semua plant")
        print("-" * 50)
        
        report_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")  # Kemarin
        print(f"Tanggal: {report_date}")
        
        all_plants_report = api_client.get_all_plants_power_generation_report(report_date=report_date)
        
        if all_plants_report.get("result_code") == "1":
            print("✅ Berhasil mengambil power generation report untuk semua plant")
            
            # Simpan ke database
            success = db_exporter.export_all_plants_power_generation_report(all_plants_report)
            if success:
                print("✅ Berhasil menyimpan ke database")
            else:
                print("❌ Gagal menyimpan ke database")
            
            # Tampilkan summary
            result_data = all_plants_report.get("result_data", {})
            plants_report = result_data.get("plants_report", [])
            total_plants = result_data.get("total_plants", 0)
            
            print(f"\n📋 Summary:")
            print(f"Total Plants: {total_plants}")
            print(f"Plants dengan data: {len(plants_report)}")
            
            print("\nSummary per plant:")
            print("-" * 100)
            print(f"{'Plant ID':<12} {'Plant Name':<20} {'Max Power (kW)':<15} {'Daily Yield (kWh)':<18}")
            print("-" * 100)
            
            for plant_report in plants_report:
                plant_info = plant_report.get("plant_info", {})
                summary = plant_report.get("summary", {})
                
                ps_id = plant_info.get("ps_id", "")
                ps_name = plant_info.get("ps_name", "Unknown")
                max_power = summary.get("max_realtime_power", 0)
                daily_yield = summary.get("total_daily_yield", 0)
                
                print(f"{ps_id:<12} {ps_name:<20} {max_power:<15} {daily_yield:<18}")
            
            print("-" * 100)
            
        else:
            print(f"❌ Gagal mengambil power generation report untuk semua plant: {all_plants_report.get('result_msg', 'Unknown error')}")
        
        print()
        print("✅ Test selesai!")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
    
    finally:
        print(f"\nWaktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--all-plants":
        test_all_plants_power_generation_report()
    else:
        test_power_generation_report()

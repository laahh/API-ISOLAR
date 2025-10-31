#!/usr/bin/env python3
"""
Script untuk debug fungsi alternatif
"""

import sys
import os
from datetime import datetime, timedelta
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig

def debug_alternative_function():
    """Debug fungsi alternatif"""
    print("=" * 60)
    print("Debug Fungsi Alternatif")
    print("=" * 60)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Inisialisasi API client
    print("Menginisialisasi API client...")
    api_client = ISolarCloudAPI()
    
    try:
        # Test koneksi API
        print("Testing koneksi API...")
        test_response = api_client.get_device_list()
        if "error" in test_response or test_response.get("result_code") != "1":
            print(f"⚠️ API test gagal: {test_response.get('result_msg', test_response.get('error', 'Unknown error'))}")
            return
        else:
            print("✅ Koneksi API berhasil")
        
        print()
        
        # Ambil plant info
        test_ps_id = ISolarCloudConfig.PS_ID
        test_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        
        print(f"🔄 Mengambil plant info untuk plant {test_ps_id}")
        
        # Ambil plant info
        plants_response = api_client.get_plant_list()
        if plants_response.get("result_code") == "1":
            plants = plants_response.get("result_data", {}).get("pageList", [])
            plant_info = None
            
            for plant in plants:
                if plant.get("ps_id") == test_ps_id:
                    plant_info = plant
                    break
            
            if plant_info:
                print(f"✅ Plant info ditemukan: {plant_info.get('ps_name')}")
                
                # Test fungsi alternatif
                print(f"\n🔄 Testing fungsi alternatif...")
                result = api_client._process_power_generation_data_alternative(plant_info, test_date)
                
                if result:
                    print(f"✅ Fungsi alternatif berhasil")
                    
                    # Tampilkan data
                    hourly_data = result.get("hourly_data", [])
                    plant_info_result = result.get("plant_info", {})
                    summary = result.get("summary", {})
                    
                    print(f"\n📊 Plant Info Result:")
                    print(f"  Plant Name: {plant_info_result.get('ps_name')}")
                    print(f"  Installed Power: {plant_info_result.get('installed_power_kwp')} kWp")
                    print(f"  Report Date: {plant_info_result.get('report_date')}")
                    
                    print(f"\n📊 Summary:")
                    print(f"  Total Daily Yield: {summary.get('total_daily_yield')} kWh")
                    print(f"  Max Realtime Power: {summary.get('max_realtime_power')} kW")
                    print(f"  Total Daily Equivalent Hours: {summary.get('total_daily_equivalent_hours')} h")
                    
                    print(f"\n📊 Sample Hourly Data (jam 6-12):")
                    print("-" * 80)
                    print(f"{'Hour':<6} {'Power (kW)':<12} {'Daily Yield (kWh)':<18} {'Total Yield (kWh)':<18}")
                    print("-" * 80)
                    
                    for hour_data in hourly_data[6:13]:  # Jam 6-12
                        time_str = hour_data.get("time", "").split(" ")[1]
                        power = hour_data.get("realtime_power_kw", 0)
                        daily_yield = hour_data.get("daily_yield_kwh", 0)
                        total_yield = hour_data.get("total_yield_kwh", 0)
                        print(f"{time_str:<6} {power:<12} {daily_yield:<18} {total_yield:<18}")
                    
                    print("-" * 80)
                else:
                    print(f"❌ Fungsi alternatif gagal")
            else:
                print(f"❌ Plant info tidak ditemukan untuk ps_id {test_ps_id}")
        else:
            print(f"❌ Gagal mengambil plant list: {plants_response.get('result_msg', 'Unknown error')}")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
    
    finally:
        print(f"\nWaktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

if __name__ == "__main__":
    debug_alternative_function()

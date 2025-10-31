#!/usr/bin/env python3
"""
Script untuk test endpoint baru getDevicePointsDayMonthYearDataList
"""

import sys
import os
from datetime import datetime, timedelta
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig

def test_new_endpoint():
    """Test endpoint baru secara langsung"""
    print("=" * 60)
    print("Test Endpoint Baru getDevicePointsDayMonthYearDataList")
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
        
        # Test endpoint baru
        test_ps_id = ISolarCloudConfig.PS_ID
        test_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        
        print(f"🔄 Testing endpoint baru untuk plant {test_ps_id} pada tanggal {test_date}")
        
        # Panggil endpoint baru secara langsung
        result = api_client.get_device_points_day_month_year_data_new(ps_id=test_ps_id, report_date=test_date)
        
        print(f"\n📊 Hasil endpoint baru:")
        print(f"Result Code: {result.get('result_code')}")
        print(f"Result Message: {result.get('result_msg')}")
        
        if result.get("result_code") == "1":
            print("✅ Endpoint baru berhasil!")
            
            # Tampilkan data yang didapat
            result_data = result.get("result_data", {})
            if result_data:
                print(f"\n📋 Data yang didapat:")
                for key, value in result_data.items():
                    print(f"  {key}: {type(value)}")
                    if isinstance(value, dict):
                        for sub_key, sub_value in value.items():
                            print(f"    {sub_key}: {type(sub_value)}")
                            if isinstance(sub_value, list) and sub_value:
                                print(f"      Sample: {sub_value[0]}")
        else:
            print(f"❌ Endpoint baru gagal: {result.get('result_msg', 'Unknown error')}")
        
        print()
        
        # Test dengan parameter yang berbeda
        print("🔄 Testing dengan parameter yang berbeda...")
        
        # Dapatkan device list dulu
        devices_response = api_client.get_device_list(ps_id=test_ps_id)
        if devices_response.get("result_code") == "1":
            devices = devices_response.get("result_data", {}).get("pageList", [])
            print(f"📋 Ditemukan {len(devices)} devices")
            
            # Tampilkan info device
            for i, device in enumerate(devices[:3]):  # Tampilkan 3 device pertama
                print(f"  Device {i+1}:")
                print(f"    PS Key: {device.get('ps_key')}")
                print(f"    Device Type: {device.get('device_type')}")
                print(f"    Device Name: {device.get('device_name')}")
                print(f"    Device SN: {device.get('device_sn')}")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
    
    finally:
        print(f"\nWaktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

if __name__ == "__main__":
    test_new_endpoint()

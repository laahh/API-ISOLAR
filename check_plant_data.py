#!/usr/bin/env python3
"""
Script untuk melihat data plant info yang sebenarnya
"""

import sys
import os
from datetime import datetime, timedelta
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig

def check_plant_data():
    """Cek data plant yang sebenarnya"""
    print("=" * 60)
    print("Check Plant Data")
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
        
        # Ambil data plant list
        print("🔄 Mengambil data plant list...")
        plants_response = api_client.get_plant_list()
        
        if plants_response.get("result_code") == "1":
            plants = plants_response.get("result_data", {}).get("pageList", [])
            
            print(f"📋 Ditemukan {len(plants)} plant:")
            print("-" * 120)
            print(f"{'Plant ID':<12} {'Plant Name':<20} {'Capacity':<15} {'Total Energy':<15} {'Today Energy':<15} {'Current Power':<15}")
            print("-" * 120)
            
            for plant in plants:
                ps_id = plant.get("ps_id", "")
                ps_name = plant.get("ps_name", "")
                
                # Capacity
                capacity_value = plant.get("total_capcity", {}).get("value", 0)
                capacity_unit = plant.get("total_capcity", {}).get("unit", "")
                capacity = f"{capacity_value} {capacity_unit}"
                
                # Total Energy
                total_energy_value = plant.get("total_energy", {}).get("value", 0)
                total_energy_unit = plant.get("total_energy", {}).get("unit", "")
                total_energy = f"{total_energy_value} {total_energy_unit}"
                
                # Today Energy
                today_energy_value = plant.get("today_energy", {}).get("value", 0)
                today_energy_unit = plant.get("today_energy", {}).get("unit", "")
                today_energy = f"{today_energy_value} {today_energy_unit}"
                
                # Current Power
                curr_power_value = plant.get("curr_power", {}).get("value", 0)
                curr_power_unit = plant.get("curr_power", {}).get("unit", "")
                curr_power = f"{curr_power_value} {curr_power_unit}"
                
                print(f"{ps_id:<12} {ps_name:<20} {capacity:<15} {total_energy:<15} {today_energy:<15} {curr_power:<15}")
            
            print("-" * 120)
            
            # Detail untuk plant pertama
            if plants:
                plant = plants[0]
                print(f"\n📊 Detail untuk plant pertama ({plant.get('ps_name', 'Unknown')}):")
                print(f"PS ID: {plant.get('ps_id', 'N/A')}")
                print(f"Plant Name: {plant.get('ps_name', 'N/A')}")
                print(f"Location: {plant.get('ps_location', 'N/A')}")
                print(f"Status: {plant.get('ps_status', 'N/A')}")
                print(f"Install Date: {plant.get('install_date', 'N/A')}")
                
                print(f"\n📈 Data Energi:")
                print(f"Total Capacity: {plant.get('total_capcity', {})}")
                print(f"Total Energy: {plant.get('total_energy', {})}")
                print(f"Today Energy: {plant.get('today_energy', {})}")
                print(f"Current Power: {plant.get('curr_power', {})}")
                
                print(f"\n💰 Data Pendapatan:")
                print(f"Today Income: {plant.get('today_income', {})}")
                print(f"Total Income: {plant.get('total_income', {})}")
                
                print(f"\n🌱 Data CO2:")
                print(f"CO2 Reduce: {plant.get('co2_reduce', {})}")
                
                print(f"\n⚠️ Data Status:")
                print(f"Fault Count: {plant.get('fault_count', 'N/A')}")
                print(f"Alarm Count: {plant.get('alarm_count', 'N/A')}")
                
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
    check_plant_data()

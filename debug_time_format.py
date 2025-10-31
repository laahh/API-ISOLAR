#!/usr/bin/env python3
"""
Script untuk debug format time
"""

from isolarcloud_api import ISolarCloudAPI
from datetime import datetime, timedelta

def debug_time_format():
    """Debug format time dari fungsi alternatif"""
    print("=" * 60)
    print("Debug Time Format")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    test_date = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
    
    # Ambil plant info
    plants_response = api_client.get_plant_list()
    if plants_response.get('result_code') == '1':
        plants = plants_response.get('result_data', {}).get('pageList', [])
        plant_info = None
        
        for plant in plants:
            if plant.get('ps_id') == 1628944:
                plant_info = plant
                break
        
        if plant_info:
            # Buat report data
            report_data = api_client._process_power_generation_data_alternative(plant_info, test_date)
            
            if report_data:
                hourly_data = report_data.get('hourly_data', [])
                print('Sample time format dari fungsi alternatif:')
                for i, hour_data in enumerate(hourly_data[:5]):
                    time_str = hour_data.get('time')
                    print(f'Hour {i}: time = "{time_str}"')
                    
                    # Test parsing
                    try:
                        if ' ' in time_str:
                            hour_part = time_str.split(' ')[1].split(':')[0]
                            print(f'  Parsed hour: {hour_part}')
                        else:
                            print(f'  No space found in time string')
                    except Exception as e:
                        print(f'  Error parsing: {e}')
            else:
                print('Report data gagal dibuat')
        else:
            print('Plant info tidak ditemukan')
    else:
        print('Gagal mengambil plant list')

if __name__ == "__main__":
    debug_time_format()

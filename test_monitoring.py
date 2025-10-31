"""
Script untuk test endpoint monitoring iSolarCloud
"""
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig
import json

def test_monitoring_endpoints():
    """Test endpoint monitoring"""
    print("=" * 60)
    print("TEST MONITORING ENDPOINTS")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    
    # Test 1: Get plant list
    print("Test 1: Mengambil daftar plant...")
    plants_response = api_client.get_plant_list()
    
    if "error" in plants_response:
        print(f"❌ Error: {plants_response['error']}")
    else:
        result_code = plants_response.get("result_code")
        result_msg = plants_response.get("result_msg")
        
        print(f"✅ Response Code: {result_code}")
        print(f"✅ Response Message: {result_msg}")
        
        if result_code == "1":
            result_data = plants_response.get("result_data", {})
            page_list = result_data.get("pageList", [])
            row_count = result_data.get("rowCount", 0)
            
            print(f"✅ Berhasil! Ditemukan {row_count} plant")
            
            # Tampilkan beberapa plant pertama
            if page_list:
                print("\nContoh plant:")
                for i, plant in enumerate(page_list[:3], 1):
                    ps_id = plant.get("ps_id", "")
                    ps_name = plant.get("ps_name", "")
                    capacity = plant.get("total_capcity", {}).get("value", "")
                    capacity_unit = plant.get("total_capcity", {}).get("unit", "")
                    print(f"  {i}. {ps_id} - {ps_name} ({capacity} {capacity_unit})")
            
            # Test monitoring data untuk plant pertama
            if page_list:
                first_plant = page_list[0]
                ps_id = first_plant.get("ps_id")
                
                if ps_id:
                    print(f"\nTest 2: Mengambil data monitoring plant {ps_id}...")
                    monitoring_response = api_client.get_plant_monitoring_data(ps_id=ps_id)
                    
                    if "error" in monitoring_response:
                        print(f"❌ Error: {monitoring_response['error']}")
                    else:
                        monitoring_code = monitoring_response.get("result_code")
                        monitoring_msg = monitoring_response.get("result_msg")
                        
                        print(f"✅ Monitoring Code: {monitoring_code}")
                        print(f"✅ Monitoring Message: {monitoring_msg}")
                        
                        if monitoring_code == "1":
                            print("✅ Berhasil mengambil data monitoring")
                            monitoring_data = monitoring_response.get("result_data", {})
                            print(f"Data monitoring: {json.dumps(monitoring_data, indent=2)[:200]}...")
                        else:
                            print(f"❌ Error monitoring: {monitoring_msg}")
                    
                    # Test realtime data
                    print(f"\nTest 3: Mengambil data realtime plant {ps_id}...")
                    realtime_response = api_client.get_plant_realtime_data(ps_id=ps_id)
                    
                    if "error" in realtime_response:
                        print(f"❌ Error: {realtime_response['error']}")
                    else:
                        realtime_code = realtime_response.get("result_code")
                        realtime_msg = realtime_response.get("result_msg")
                        
                        print(f"✅ Realtime Code: {realtime_code}")
                        print(f"✅ Realtime Message: {realtime_msg}")
                        
                        if realtime_code == "1":
                            print("✅ Berhasil mengambil data realtime")
                            realtime_data = realtime_response.get("result_data", {})
                            print(f"Data realtime: {json.dumps(realtime_data, indent=2)[:200]}...")
                        else:
                            print(f"❌ Error realtime: {realtime_msg}")
                    
                    # Test energy data
                    print(f"\nTest 4: Mengambil data energi plant {ps_id}...")
                    energy_response = api_client.get_plant_energy_data(ps_id=ps_id)
                    
                    if "error" in energy_response:
                        print(f"❌ Error: {energy_response['error']}")
                    else:
                        energy_code = energy_response.get("result_code")
                        energy_msg = energy_response.get("result_msg")
                        
                        print(f"✅ Energy Code: {energy_code}")
                        print(f"✅ Energy Message: {energy_msg}")
                        
                        if energy_code == "1":
                            print("✅ Berhasil mengambil data energi")
                            energy_data = energy_response.get("result_data", {})
                            print(f"Data energi: {json.dumps(energy_data, indent=2)[:200]}...")
                        else:
                            print(f"❌ Error energy: {energy_msg}")
                    
                    # Test income data
                    print(f"\nTest 5: Mengambil data pendapatan plant {ps_id}...")
                    income_response = api_client.get_plant_income_data(ps_id=ps_id)
                    
                    if "error" in income_response:
                        print(f"❌ Error: {income_response['error']}")
                    else:
                        income_code = income_response.get("result_code")
                        income_msg = income_response.get("result_msg")
                        
                        print(f"✅ Income Code: {income_code}")
                        print(f"✅ Income Message: {income_msg}")
                        
                        if income_code == "1":
                            print("✅ Berhasil mengambil data pendapatan")
                            income_data = income_response.get("result_data", {})
                            print(f"Data pendapatan: {json.dumps(income_data, indent=2)[:200]}...")
                        else:
                            print(f"❌ Error income: {income_msg}")
        else:
            print(f"❌ Error API: {result_msg}")
    
    print()
    print("=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

def test_all_plants_monitoring():
    """Test mengambil semua data monitoring plant"""
    print("=" * 60)
    print("TEST SEMUA DATA MONITORING PLANT")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    
    print("🔄 Mengambil semua data monitoring plant...")
    all_monitoring_data = api_client.get_all_plants_monitoring_data()
    
    if all_monitoring_data:
        print(f"✅ Berhasil mengambil data monitoring dari {len(all_monitoring_data)} plant")
        
        for i, plant_data in enumerate(all_monitoring_data, 1):
            plant_info = plant_data.get("plant_info", {})
            ps_id = plant_info.get("ps_id", "")
            ps_name = plant_info.get("ps_name", "")
            
            print(f"\nPlant {i}: {ps_id} - {ps_name}")
            
            # Cek status setiap endpoint
            monitoring_status = plant_data.get("monitoring_data", {}).get("result_code", "")
            realtime_status = plant_data.get("realtime_data", {}).get("result_code", "")
            energy_status = plant_data.get("energy_data", {}).get("result_code", "")
            income_status = plant_data.get("income_data", {}).get("result_code", "")
            devices_status = plant_data.get("devices_data", {}).get("result_code", "")
            
            print(f"  Monitoring: {monitoring_status}")
            print(f"  Realtime: {realtime_status}")
            print(f"  Energy: {energy_status}")
            print(f"  Income: {income_status}")
            print(f"  Devices: {devices_status}")
    else:
        print("❌ Tidak ada data monitoring yang berhasil diambil")
    
    print()
    print("=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

if __name__ == "__main__":
    print("Pilih test yang ingin dijalankan:")
    print("1. Test endpoint monitoring individual")
    print("2. Test semua data monitoring plant")
    print("3. Keduanya")
    
    choice = input("\nMasukkan pilihan (1-3): ").strip()
    
    if choice == "1":
        test_monitoring_endpoints()
    elif choice == "2":
        test_all_plants_monitoring()
    elif choice == "3":
        test_monitoring_endpoints()
        print("\n" + "="*60 + "\n")
        test_all_plants_monitoring()
    else:
        print("Pilihan tidak valid")

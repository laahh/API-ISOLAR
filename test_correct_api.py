"""
Script untuk test API iSolarCloud dengan endpoint yang benar
"""
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig
import json

def test_correct_api():
    """Test API dengan endpoint yang benar"""
    print("=" * 60)
    print("TEST API iSolarCloud - Endpoint yang Benar")
    print("=" * 60)
    
    # Tampilkan konfigurasi
    print("Konfigurasi API:")
    print(f"Base URL: {ISolarCloudConfig.BASE_URL}")
    print(f"App Key: {ISolarCloudConfig.APP_KEY}")
    print(f"Secret Key: {ISolarCloudConfig.SECRET_KEY}")
    print(f"Token: {ISolarCloudConfig.TOKEN}")
    print(f"PS ID: {ISolarCloudConfig.PS_ID}")
    print()
    
    # Inisialisasi API client
    api_client = ISolarCloudAPI()
    
    try:
        # Test 1: Get device list
        print("Test 1: Mengambil daftar device...")
        devices_response = api_client.get_device_list()
        
        if "error" in devices_response:
            print(f"❌ Error: {devices_response['error']}")
            if "status_code" in devices_response:
                print(f"Status Code: {devices_response['status_code']}")
        else:
            result_code = devices_response.get("result_code")
            result_msg = devices_response.get("result_msg")
            
            print(f"✅ Response Code: {result_code}")
            print(f"✅ Response Message: {result_msg}")
            
            if result_code == "1":
                result_data = devices_response.get("result_data", {})
                page_list = result_data.get("pageList", [])
                row_count = result_data.get("rowCount", 0)
                
                print(f"✅ Berhasil! Ditemukan {row_count} device")
                
                # Tampilkan beberapa device pertama
                if page_list:
                    print("\nContoh device:")
                    for i, device in enumerate(page_list[:3], 1):
                        device_sn = device.get("device_sn", "")
                        device_name = device.get("device_name", "")
                        device_type = device.get("device_type", "")
                        type_name = device.get("type_name", "")
                        print(f"  {i}. {device_sn} - {device_name} ({type_name})")
                
                # Test 2: Get realtime data untuk device pertama
                if page_list:
                    first_device = page_list[0]
                    device_sn = first_device.get("device_sn")
                    
                    if device_sn:
                        print(f"\nTest 2: Mengambil data realtime device {device_sn}...")
                        realtime_response = api_client.get_realtime_data(device_sn=device_sn)
                        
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
                
                # Test 3: Get energy data untuk device pertama
                if page_list:
                    first_device = page_list[0]
                    device_sn = first_device.get("device_sn")
                    
                    if device_sn:
                        print(f"\nTest 3: Mengambil data energi device {device_sn}...")
                        energy_response = api_client.get_energy_data(device_sn=device_sn)
                        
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
            else:
                print(f"❌ Error API: {result_msg}")
        
        print()
        print("=" * 60)
        print("TEST SELESAI")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error umum: {str(e)}")

if __name__ == "__main__":
    test_correct_api()

"""
Script untuk test endpoint realtime iSolarCloud dengan parameter yang benar
"""
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig
import json

def test_device_realtime_data():
    """Test endpoint getDeviceRealTimeData"""
    print("=" * 60)
    print("TEST DEVICE REALTIME DATA")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    
    # Test 1: Get device list untuk mendapatkan ps_key
    print("Test 1: Mengambil daftar device untuk mendapatkan ps_key...")
    devices_response = api_client.get_device_list()
    
    if "error" in devices_response:
        print(f"❌ Error: {devices_response['error']}")
        return
    
    if devices_response.get("result_code") != "1":
        print(f"❌ Error API: {devices_response.get('result_msg', 'Unknown error')}")
        return
    
    devices = devices_response.get("result_data", {}).get("pageList", [])
    
    if not devices:
        print("❌ Tidak ada device ditemukan")
        return
    
    print(f"✅ Ditemukan {len(devices)} device")
    
    # Tampilkan device pertama
    first_device = devices[0]
    device_sn = first_device.get("device_sn", "")
    ps_key = first_device.get("ps_key", "")
    device_name = first_device.get("device_name", "")
    
    print(f"Device pertama: {device_sn} - {device_name}")
    print(f"PS Key: {ps_key}")
    
    # Test 2: Get realtime data dengan ps_key
    if ps_key:
        print(f"\nTest 2: Mengambil data realtime dengan ps_key: {ps_key}")
        realtime_response = api_client.get_realtime_data_by_ps_key(ps_key)
        
        if "error" in realtime_response:
            print(f"❌ Error: {realtime_response['error']}")
        else:
            result_code = realtime_response.get("result_code")
            result_msg = realtime_response.get("result_msg")
            
            print(f"✅ Response Code: {result_code}")
            print(f"✅ Response Message: {result_msg}")
            
            if result_code == "1":
                print("✅ Berhasil mengambil data realtime dengan ps_key")
                result_data = realtime_response.get("result_data", {})
                print(f"Data realtime: {json.dumps(result_data, indent=2)[:300]}...")
            else:
                print(f"❌ Error realtime: {result_msg}")
    
    # Test 3: Get realtime data dengan device SN
    if device_sn:
        print(f"\nTest 3: Mengambil data realtime dengan device SN: {device_sn}")
        realtime_response = api_client.get_realtime_data_by_sn(device_sn)
        
        if "error" in realtime_response:
            print(f"❌ Error: {realtime_response['error']}")
        else:
            result_code = realtime_response.get("result_code")
            result_msg = realtime_response.get("result_msg")
            
            print(f"✅ Response Code: {result_code}")
            print(f"✅ Response Message: {result_msg}")
            
            if result_code == "1":
                print("✅ Berhasil mengambil data realtime dengan device SN")
                result_data = realtime_response.get("result_data", {})
                print(f"Data realtime: {json.dumps(result_data, indent=2)[:300]}...")
            else:
                print(f"❌ Error realtime: {result_msg}")
    
    # Test 4: Get realtime data dengan multiple ps_key
    if len(devices) > 1:
        print(f"\nTest 4: Mengambil data realtime dengan multiple ps_key...")
        ps_key_list = []
        for device in devices[:3]:  # Ambil 3 device pertama
            ps_key = device.get("ps_key")
            if ps_key:
                ps_key_list.append(ps_key)
        
        if ps_key_list:
            print(f"Menggunakan {len(ps_key_list)} ps_key: {ps_key_list}")
            realtime_response = api_client.get_device_realtime_data(
                device_type=11,
                point_id_list=["83022", "83033"],
                ps_key_list=ps_key_list
            )
            
            if "error" in realtime_response:
                print(f"❌ Error: {realtime_response['error']}")
            else:
                result_code = realtime_response.get("result_code")
                result_msg = realtime_response.get("result_msg")
                
                print(f"✅ Response Code: {result_code}")
                print(f"✅ Response Message: {result_msg}")
                
                if result_code == "1":
                    print("✅ Berhasil mengambil data realtime dengan multiple ps_key")
                    result_data = realtime_response.get("result_data", {})
                    print(f"Data realtime: {json.dumps(result_data, indent=2)[:300]}...")
                else:
                    print(f"❌ Error realtime: {result_msg}")
    
    print()
    print("=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

def test_plant_monitoring_data():
    """Test plant monitoring data dengan endpoint yang benar"""
    print("=" * 60)
    print("TEST PLANT MONITORING DATA")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    
    # Test dengan plant ID yang diketahui
    ps_id = 1628944  # SDP PT PAS
    
    print(f"Test: Mengambil data monitoring plant {ps_id}...")
    monitoring_response = api_client.get_plant_monitoring_data(ps_id=ps_id)
    
    if "error" in monitoring_response:
        print(f"❌ Error: {monitoring_response['error']}")
    else:
        result_code = monitoring_response.get("result_code")
        result_msg = monitoring_response.get("result_msg")
        
        print(f"✅ Response Code: {result_code}")
        print(f"✅ Response Message: {result_msg}")
        
        if result_code == "1":
            print("✅ Berhasil mengambil data monitoring plant")
            result_data = monitoring_response.get("result_data", {})
            print(f"Data monitoring: {json.dumps(result_data, indent=2)[:300]}...")
        else:
            print(f"❌ Error monitoring: {result_msg}")
    
    print()
    print("=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

if __name__ == "__main__":
    print("Pilih test yang ingin dijalankan:")
    print("1. Test device realtime data")
    print("2. Test plant monitoring data")
    print("3. Keduanya")
    
    choice = input("\nMasukkan pilihan (1-3): ").strip()
    
    if choice == "1":
        test_device_realtime_data()
    elif choice == "2":
        test_plant_monitoring_data()
    elif choice == "3":
        test_device_realtime_data()
        print("\n" + "="*60 + "\n")
        test_plant_monitoring_data()
    else:
        print("Pilihan tidak valid")

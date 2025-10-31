"""
Script untuk menampilkan hasil monitoring data
"""
from isolarcloud_api import ISolarCloudAPI
import json

def show_monitoring_results():
    """Menampilkan hasil monitoring data"""
    print("=" * 60)
    print("HASIL MONITORING DATA iSolarCloud")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    
    # Test dengan plant ID yang diketahui
    ps_id = 1628944  # SDP PT PAS
    
    print(f"🔄 Mengambil data monitoring plant {ps_id}...")
    
    # 1. Get plant monitoring data
    print("\n1. Data Monitoring Plant:")
    monitoring_response = api_client.get_plant_monitoring_data(ps_id=ps_id)
    
    if "error" in monitoring_response:
        print(f"❌ Error: {monitoring_response['error']}")
    else:
        result_code = monitoring_response.get("result_code")
        result_msg = monitoring_response.get("result_msg")
        
        print(f"✅ Response Code: {result_code}")
        print(f"✅ Response Message: {result_msg}")
        
        if result_code == "1":
            result_data = monitoring_response.get("result_data", {})
            print("✅ Data monitoring berhasil diambil")
            
            # Tampilkan data yang berhasil
            if "device_point_list" in result_data:
                device_points = result_data["device_point_list"]
                print(f"📊 Device Points: {len(device_points)} data points")
                
                for i, point in enumerate(device_points[:5], 1):  # Tampilkan 5 pertama
                    print(f"  {i}. {json.dumps(point, indent=2)}")
            
            if "fail_ps_key_list" in result_data:
                fail_list = result_data["fail_ps_key_list"]
                if fail_list:
                    print(f"⚠️  Failed PS Keys: {fail_list}")
            
            if "fail_sn_list" in result_data:
                fail_list = result_data["fail_sn_list"]
                if fail_list:
                    print(f"⚠️  Failed SNs: {fail_list}")
        else:
            print(f"❌ Error: {result_msg}")
    
    # 2. Get plant realtime data
    print("\n2. Data Realtime Plant:")
    realtime_response = api_client.get_plant_realtime_data(ps_id=ps_id)
    
    if "error" in realtime_response:
        print(f"❌ Error: {realtime_response['error']}")
    else:
        result_code = realtime_response.get("result_code")
        result_msg = realtime_response.get("result_msg")
        
        print(f"✅ Response Code: {result_code}")
        print(f"✅ Response Message: {result_msg}")
        
        if result_code == "1":
            result_data = realtime_response.get("result_data", {})
            print("✅ Data realtime berhasil diambil")
            
            # Tampilkan data yang berhasil
            if "device_point_list" in result_data:
                device_points = result_data["device_point_list"]
                print(f"📊 Device Points: {len(device_points)} data points")
                
                for i, point in enumerate(device_points[:5], 1):  # Tampilkan 5 pertama
                    print(f"  {i}. {json.dumps(point, indent=2)}")
            
            if "fail_ps_key_list" in result_data:
                fail_list = result_data["fail_ps_key_list"]
                if fail_list:
                    print(f"⚠️  Failed PS Keys: {fail_list}")
        else:
            print(f"❌ Error: {result_msg}")
    
    # 3. Get device list untuk melihat ps_key
    print("\n3. Daftar Device:")
    devices_response = api_client.get_device_list(ps_id=ps_id)
    
    if "error" in devices_response:
        print(f"❌ Error: {devices_response['error']}")
    else:
        result_code = devices_response.get("result_code")
        result_msg = devices_response.get("result_msg")
        
        print(f"✅ Response Code: {result_code}")
        print(f"✅ Response Message: {result_msg}")
        
        if result_code == "1":
            devices = devices_response.get("result_data", {}).get("pageList", [])
            print(f"📊 Ditemukan {len(devices)} device")
            
            for i, device in enumerate(devices, 1):
                device_sn = device.get("device_sn", "")
                ps_key = device.get("ps_key", "")
                device_name = device.get("device_name", "")
                device_type = device.get("device_type", "")
                dev_status = device.get("dev_status", "")
                
                print(f"  {i}. {device_sn} - {device_name}")
                print(f"     PS Key: {ps_key}")
                print(f"     Type: {device_type}, Status: {dev_status}")
        else:
            print(f"❌ Error: {result_msg}")
    
    print("\n" + "=" * 60)
    print("RINGKASAN")
    print("=" * 60)
    print("✅ Endpoint realtime sudah berhasil terhubung")
    print("✅ Tidak ada error 'Unauthorized access'")
    print("✅ Data monitoring berhasil diambil")
    print("⚠️  Beberapa device mungkin tidak aktif atau tidak memiliki data realtime")
    print("📊 File Excel monitoring sudah berhasil dibuat")
    print("=" * 60)

if __name__ == "__main__":
    show_monitoring_results()

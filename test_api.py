"""
Script untuk test koneksi API iSolarCloud
"""
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig
import json

def test_api_connection():
    """Test koneksi API"""
    print("=" * 50)
    print("TEST KONEKSI API iSolarCloud")
    print("=" * 50)
    
    # Tampilkan konfigurasi
    print("Konfigurasi API:")
    print(f"Base URL: {ISolarCloudConfig.BASE_URL}")
    print(f"App Key: {ISolarCloudConfig.APP_KEY}")
    print(f"Secret Key: {ISolarCloudConfig.SECRET_KEY[:10]}...")
    print()
    
    # Inisialisasi API client
    api_client = ISolarCloudAPI()
    
    try:
        # Test 1: Get station list
        print("Test 1: Mengambil daftar stasiun...")
        stations_response = api_client.get_station_list()
        
        if "error" in stations_response:
            print(f"❌ Error: {stations_response['error']}")
            if "status_code" in stations_response:
                print(f"Status Code: {stations_response['status_code']}")
        else:
            stations = stations_response.get("data", [])
            print(f"✅ Berhasil! Ditemukan {len(stations)} stasiun")
            
            # Tampilkan beberapa stasiun pertama
            if stations:
                print("\nContoh stasiun:")
                for i, station in enumerate(stations[:3], 1):
                    station_id = station.get("stationId", "")
                    station_name = station.get("stationName", "")
                    print(f"  {i}. {station_id} - {station_name}")
        
        print()
        
        # Test 2: Get station info (jika ada stasiun)
        if "error" not in stations_response and stations_response.get("data"):
            first_station = stations_response["data"][0]
            station_id = first_station.get("stationId")
            
            if station_id:
                print(f"Test 2: Mengambil info stasiun {station_id}...")
                station_info = api_client.get_station_info(station_id)
                
                if "error" in station_info:
                    print(f"❌ Error: {station_info['error']}")
                else:
                    print("✅ Berhasil mengambil info stasiun")
                    info_data = station_info.get("data", {})
                    print(f"  Nama: {info_data.get('stationName', 'N/A')}")
                    print(f"  Tipe: {info_data.get('stationType', 'N/A')}")
                    print(f"  Kapasitas: {info_data.get('capacity', 'N/A')} kW")
        
        print()
        
        # Test 3: Get realtime data (jika ada stasiun)
        if "error" not in stations_response and stations_response.get("data"):
            first_station = stations_response["data"][0]
            station_id = first_station.get("stationId")
            
            if station_id:
                print(f"Test 3: Mengambil data realtime stasiun {station_id}...")
                realtime_data = api_client.get_station_realtime_data(station_id)
                
                if "error" in realtime_data:
                    print(f"❌ Error: {realtime_data['error']}")
                else:
                    print("✅ Berhasil mengambil data realtime")
                    data = realtime_data.get("data", {})
                    print(f"  Daya saat ini: {data.get('currentPower', 'N/A')} kW")
                    print(f"  Tegangan: {data.get('voltage', 'N/A')} V")
        
        print()
        print("=" * 50)
        print("TEST SELESAI")
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ Error umum: {str(e)}")

if __name__ == "__main__":
    test_api_connection()

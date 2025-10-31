"""
Script untuk test historical minute data iSolarCloud
"""
from isolarcloud_api import ISolarCloudAPI
from excel_exporter import ExcelExporter
import json

def test_historical_minute_data():
    """Test historical minute data"""
    print("=" * 60)
    print("TEST HISTORICAL MINUTE DATA")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    excel_exporter = ExcelExporter()
    
    # Test dengan plant ID yang diketahui
    ps_id = 1628944  # SDP PT PAS
    
    print(f"🔄 Mengambil data historis per menit untuk plant {ps_id}...")
    
    # Get historical data
    historical_data = api_client.get_historical_minute_data(ps_id=ps_id)
    
    if historical_data.get("result_code") == "1":
        print("✅ Data historis berhasil diambil")
        
        # Tampilkan summary
        summary = historical_data.get("summary", {})
        print(f"📊 Total Devices: {summary.get('total_devices', 0)}")
        print(f"📊 Total Data Points: {summary.get('total_data_points', 0)}")
        
        # Tampilkan sample data
        converted_data = historical_data.get("converted_data", {})
        for ps_key, device_data in converted_data.items():
            device_info = device_data.get("device_info", {})
            data_points = device_data.get("data_points", [])
            
            print(f"\nDevice: {device_info.get('device_name', ps_key)}")
            print(f"Data Points: {len(data_points)}")
            
            if data_points:
                first_point = data_points[0]
                print(f"First Timestamp: {first_point.get('formatted_timestamp', '')}")
                
                measurements = first_point.get("measurements", {})
                print("Sample Measurements:")
                for point_id, measurement in list(measurements.items())[:5]:
                    print(f"  {measurement['name']}: {measurement['formatted_value']}")
        
        # Export ke Excel
        print("\n📊 Mengekspor data historis ke Excel...")
        excel_file = excel_exporter.export_historical_minute_data(historical_data)
        
        if excel_file:
            print(f"✅ Data historis berhasil diekspor ke: {excel_file}")
        else:
            print("❌ Gagal mengekspor data historis")
    else:
        print(f"❌ Error: {historical_data.get('result_msg', 'Unknown error')}")
    
    print()
    print("=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

def test_historical_summary():
    """Test historical data summary"""
    print("=" * 60)
    print("TEST HISTORICAL DATA SUMMARY")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    ps_id = 1628944  # SDP PT PAS
    
    print(f"🔄 Mengambil ringkasan data historis untuk plant {ps_id}...")
    
    # Get historical summary
    summary_data = api_client.get_historical_minute_data_summary(ps_id=ps_id)
    
    if summary_data.get("result_code") == "1":
        print("✅ Ringkasan data historis berhasil diambil")
        
        # Tampilkan summary
        summary = summary_data.get("summary", {})
        print(f"📊 Total Devices: {summary.get('total_devices', 0)}")
        print(f"📊 Total Data Points: {summary.get('total_data_points', 0)}")
        
        # Tampilkan device summaries
        device_summaries = summary_data.get("device_summaries", {})
        for ps_key, device_summary in device_summaries.items():
            device_info = device_summary.get("device_info", {})
            metrics = device_summary.get("metrics", {})
            
            print(f"\nDevice: {device_info.get('device_name', ps_key)}")
            print(f"Data Points: {device_summary.get('total_data_points', 0)}")
            
            # Key metrics
            max_power = metrics.get("max_power", {})
            avg_power = metrics.get("avg_power", {})
            max_voltage = metrics.get("max_voltage", {})
            avg_voltage = metrics.get("avg_voltage", {})
            max_temperature = metrics.get("max_temperature", {})
            avg_temperature = metrics.get("avg_temperature", {})
            
            print(f"Max Power: {max_power.get('value', 0)} {max_power.get('unit', '')}")
            print(f"Avg Power: {avg_power.get('value', 0):.2f} {avg_power.get('unit', '')}")
            print(f"Max Voltage: {max_voltage.get('value', 0)} {max_voltage.get('unit', '')}")
            print(f"Avg Voltage: {avg_voltage.get('value', 0):.2f} {avg_voltage.get('unit', '')}")
            print(f"Max Temperature: {max_temperature.get('value', 0)} {max_temperature.get('unit', '')}")
            print(f"Avg Temperature: {avg_temperature.get('value', 0):.2f} {avg_temperature.get('unit', '')}")
    else:
        print(f"❌ Error: {summary_data.get('result_msg', 'Unknown error')}")
    
    print()
    print("=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

def test_measuring_points():
    """Test dengan measuring points yang berbeda"""
    print("=" * 60)
    print("TEST MEASURING POINTS")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    ps_id = 1628944  # SDP PT PAS
    
    # Test dengan measuring points yang berbeda
    measuring_points_sets = [
        {
            "name": "Basic Power Data",
            "points": ["p1", "p2", "p24", "p25"]
        },
        {
            "name": "Voltage Data",
            "points": ["p18", "p19", "p20", "p15", "p16", "p17"]
        },
        {
            "name": "Current Data",
            "points": ["p21", "p22", "p23"]
        },
        {
            "name": "Temperature Data",
            "points": ["p4", "p33", "p34", "p35", "p36", "p37", "p38"]
        },
        {
            "name": "MPPT Data",
            "points": ["p5", "p6", "p7", "p8", "p9", "p10"]
        }
    ]
    
    for point_set in measuring_points_sets:
        print(f"\n🔄 Testing {point_set['name']}...")
        
        historical_data = api_client.get_historical_minute_data(
            ps_id=ps_id,
            measuring_points=point_set["points"]
        )
        
        if historical_data.get("result_code") == "1":
            print(f"✅ {point_set['name']} berhasil diambil")
            
            converted_data = historical_data.get("converted_data", {})
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                print(f"  Device: {device_info.get('device_name', ps_key)}")
                print(f"  Data Points: {len(data_points)}")
                
                if data_points:
                    first_point = data_points[0]
                    measurements = first_point.get("measurements", {})
                    print(f"  Available Points: {list(measurements.keys())}")
        else:
            print(f"❌ {point_set['name']} gagal: {historical_data.get('result_msg', 'Unknown error')}")
    
    print()
    print("=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

if __name__ == "__main__":
    print("Pilih test yang ingin dijalankan:")
    print("1. Test historical minute data")
    print("2. Test historical data summary")
    print("3. Test measuring points")
    print("4. Semua test")
    
    choice = input("\nMasukkan pilihan (1-4): ").strip()
    
    if choice == "1":
        test_historical_minute_data()
    elif choice == "2":
        test_historical_summary()
    elif choice == "3":
        test_measuring_points()
    elif choice == "4":
        test_historical_minute_data()
        print("\n" + "="*60 + "\n")
        test_historical_summary()
        print("\n" + "="*60 + "\n")
        test_measuring_points()
    else:
        print("Pilihan tidak valid")

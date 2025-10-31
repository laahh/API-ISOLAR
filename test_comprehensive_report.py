"""
Script untuk test comprehensive report iSolarCloud
"""
from isolarcloud_api import ISolarCloudAPI
from excel_exporter import ExcelExporter
import json

def test_comprehensive_report():
    """Test comprehensive report"""
    print("=" * 60)
    print("TEST COMPREHENSIVE REPORT")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    excel_exporter = ExcelExporter()
    
    # Test dengan plant ID yang diketahui
    ps_id = 1628944  # SDP PT PAS
    
    print(f"🔄 Mengambil data report komprehensif untuk plant {ps_id}...")
    
    # Get comprehensive data
    comprehensive_data = api_client.get_comprehensive_report_data(ps_id=ps_id)
    
    # Tampilkan status setiap endpoint
    print("\n📊 Status setiap endpoint:")
    for key, value in comprehensive_data.items():
        if key != "timestamp" and isinstance(value, dict):
            result_code = value.get("result_code", "N/A")
            result_msg = value.get("result_msg", "N/A")
            print(f"  {key}: {result_code} - {result_msg}")
    
    # Export ke Excel
    print("\n📊 Mengekspor report komprehensif ke Excel...")
    excel_file = excel_exporter.export_comprehensive_report(comprehensive_data)
    
    if excel_file:
        print(f"✅ Report komprehensif berhasil diekspor ke: {excel_file}")
    else:
        print("❌ Gagal mengekspor report komprehensif")
    
    print()
    print("=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

def test_individual_endpoints():
    """Test individual endpoints"""
    print("=" * 60)
    print("TEST INDIVIDUAL ENDPOINTS")
    print("=" * 60)
    
    api_client = ISolarCloudAPI()
    ps_id = 1628944  # SDP PT PAS
    
    # Test 1: Daily Energy Data
    print("Test 1: Daily Energy Data...")
    daily_energy = api_client.get_energy_data_daily(ps_id=ps_id)
    
    if "error" in daily_energy:
        print(f"❌ Error: {daily_energy['error']}")
    else:
        result_code = daily_energy.get("result_code")
        result_msg = daily_energy.get("result_msg")
        print(f"✅ Response Code: {result_code}")
        print(f"✅ Response Message: {result_msg}")
        
        if result_code == "1":
            result_data = daily_energy.get("result_data", {})
            print(f"✅ Daily energy data: {json.dumps(result_data, indent=2)[:200]}...")
        else:
            print(f"❌ Error: {result_msg}")
    
    # Test 2: Monthly Energy Data
    print("\nTest 2: Monthly Energy Data...")
    monthly_energy = api_client.get_energy_data_monthly(ps_id=ps_id)
    
    if "error" in monthly_energy:
        print(f"❌ Error: {monthly_energy['error']}")
    else:
        result_code = monthly_energy.get("result_code")
        result_msg = monthly_energy.get("result_msg")
        print(f"✅ Response Code: {result_code}")
        print(f"✅ Response Message: {result_msg}")
        
        if result_code == "1":
            result_data = monthly_energy.get("result_data", {})
            print(f"✅ Monthly energy data: {json.dumps(result_data, indent=2)[:200]}...")
        else:
            print(f"❌ Error: {result_msg}")
    
    # Test 3: Yearly Energy Data
    print("\nTest 3: Yearly Energy Data...")
    yearly_energy = api_client.get_energy_data_yearly(ps_id=ps_id)
    
    if "error" in yearly_energy:
        print(f"❌ Error: {yearly_energy['error']}")
    else:
        result_code = yearly_energy.get("result_code")
        result_msg = yearly_energy.get("result_msg")
        print(f"✅ Response Code: {result_code}")
        print(f"✅ Response Message: {result_msg}")
        
        if result_code == "1":
            result_data = yearly_energy.get("result_data", {})
            print(f"✅ Yearly energy data: {json.dumps(result_data, indent=2)[:200]}...")
        else:
            print(f"❌ Error: {result_msg}")
    
    # Test 4: Minute Power Data
    print("\nTest 4: Minute Power Data...")
    minute_power = api_client.get_power_data_minute(ps_id=ps_id)
    
    if "error" in minute_power:
        print(f"❌ Error: {minute_power['error']}")
    else:
        result_code = minute_power.get("result_code")
        result_msg = minute_power.get("result_msg")
        print(f"✅ Response Code: {result_code}")
        print(f"✅ Response Message: {result_msg}")
        
        if result_code == "1":
            result_data = minute_power.get("result_data", {})
            print(f"✅ Minute power data: {json.dumps(result_data, indent=2)[:200]}...")
        else:
            print(f"❌ Error: {result_msg}")
    
    print()
    print("=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

if __name__ == "__main__":
    print("Pilih test yang ingin dijalankan:")
    print("1. Test comprehensive report")
    print("2. Test individual endpoints")
    print("3. Keduanya")
    
    choice = input("\nMasukkan pilihan (1-3): ").strip()
    
    if choice == "1":
        test_comprehensive_report()
    elif choice == "2":
        test_individual_endpoints()
    elif choice == "3":
        test_comprehensive_report()
        print("\n" + "="*60 + "\n")
        test_individual_endpoints()
    else:
        print("Pilihan tidak valid")

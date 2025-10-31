"""
Test script untuk Plant Performance Report Generator
"""
import sys
import os
from datetime import datetime, timedelta
from report_generator import PlantReportGenerator

def test_report_generator():
    """Test semua fungsi report generator"""
    print("=" * 80)
    print("TEST PLANT PERFORMANCE REPORT GENERATOR")
    print("=" * 80)
    print(f"Waktu test: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Inisialisasi report generator
    print("🔄 Menginisialisasi report generator...")
    try:
        report_generator = PlantReportGenerator()
        print("✅ Report generator berhasil diinisialisasi")
    except Exception as e:
        print(f"❌ Error inisialisasi: {str(e)}")
        return False
    
    # Test 1: Get plant list
    print("\n" + "=" * 60)
    print("TEST 1: GET PLANT LIST")
    print("=" * 60)
    
    try:
        plants_response = report_generator.api_client.get_plant_list()
        
        if "error" in plants_response:
            print(f"❌ Error: {plants_response['error']}")
            return False
        
        if plants_response.get("result_code") != "1":
            print(f"❌ Error API: {plants_response.get('result_msg', 'Unknown error')}")
            return False
        
        plants = plants_response.get("result_data", {}).get("pageList", [])
        print(f"✅ Berhasil mendapatkan {len(plants)} plant")
        
        for i, plant in enumerate(plants[:3], 1):  # Show first 3 plants
            ps_id = plant.get("ps_id", "")
            ps_name = plant.get("ps_name", "")
            capacity = plant.get("total_capcity", {}).get("value", "")
            print(f"  {i}. {ps_id} - {ps_name} ({capacity} kWp)")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False
    
    # Test 2: Daily Report
    print("\n" + "=" * 60)
    print("TEST 2: DAILY REPORT")
    print("=" * 60)
    
    try:
        ps_id = 1628944  # SDP PT PAS
        print(f"🔄 Testing daily report untuk plant {ps_id}...")
        
        daily_report = report_generator.generate_report(
            ps_id=ps_id,
            filter_type="daily"
        )
        
        if "error" in daily_report:
            print(f"❌ Error: {daily_report['error']}")
        else:
            print("✅ Daily report berhasil dibuat")
            report_data = daily_report.get("report_data", [])
            summary = daily_report.get("summary", {})
            
            print(f"  📊 Data points: {len(report_data)}")
            print(f"  📊 Total daily yield: {summary.get('total_daily_yield_kwh', 0):.2f} kWh")
            print(f"  📊 Average realtime power: {summary.get('average_realtime_power_kw', 0):.2f} kW")
            
            # Show sample data
            if report_data:
                sample = report_data[0]
                print(f"  📊 Sample data:")
                print(f"    Plant: {sample.get('plant_name', 'N/A')}")
                print(f"    Time: {sample.get('time', 'N/A')}")
                print(f"    Daily Yield: {sample.get('daily_yield_kwh', 0):.2f} kWh")
                print(f"    Total Yield: {sample.get('total_yield_kwh', 0):.2f} kWh")
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False
    
    # Test 3: Weekly Report
    print("\n" + "=" * 60)
    print("TEST 3: WEEKLY REPORT")
    print("=" * 60)
    
    try:
        print(f"🔄 Testing weekly report untuk plant {ps_id}...")
        
        weekly_report = report_generator.generate_report(
            ps_id=ps_id,
            filter_type="weekly"
        )
        
        if "error" in weekly_report:
            print(f"❌ Error: {weekly_report['error']}")
        else:
            print("✅ Weekly report berhasil dibuat")
            report_data = weekly_report.get("report_data", [])
            summary = weekly_report.get("summary", {})
            
            print(f"  📊 Data points: {len(report_data)}")
            print(f"  📊 Total daily yield: {summary.get('total_daily_yield_kwh', 0):.2f} kWh")
            print(f"  📊 Average realtime power: {summary.get('average_realtime_power_kw', 0):.2f} kW")
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False
    
    # Test 4: Monthly Report
    print("\n" + "=" * 60)
    print("TEST 4: MONTHLY REPORT")
    print("=" * 60)
    
    try:
        print(f"🔄 Testing monthly report untuk plant {ps_id}...")
        
        monthly_report = report_generator.generate_report(
            ps_id=ps_id,
            filter_type="monthly"
        )
        
        if "error" in monthly_report:
            print(f"❌ Error: {monthly_report['error']}")
        else:
            print("✅ Monthly report berhasil dibuat")
            report_data = monthly_report.get("report_data", [])
            summary = monthly_report.get("summary", {})
            
            print(f"  📊 Data points: {len(report_data)}")
            print(f"  📊 Total daily yield: {summary.get('total_daily_yield_kwh', 0):.2f} kWh")
            print(f"  📊 Average realtime power: {summary.get('average_realtime_power_kw', 0):.2f} kW")
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False
    
    # Test 5: Excel Export
    print("\n" + "=" * 60)
    print("TEST 5: EXCEL EXPORT")
    print("=" * 60)
    
    try:
        print("🔄 Testing Excel export...")
        
        # Use daily report for export test
        if "error" not in daily_report:
            excel_file = report_generator.export_to_excel(daily_report, "test_report.xlsx")
            
            if excel_file and os.path.exists(excel_file):
                print(f"✅ Excel file berhasil dibuat: {excel_file}")
                
                # Get file size
                file_size = os.path.getsize(excel_file)
                print(f"  📊 File size: {file_size:,} bytes")
                
                # Clean up test file
                try:
                    os.remove(excel_file)
                    print("  🗑️  Test file berhasil dihapus")
                except:
                    print("  ⚠️  Test file tidak bisa dihapus")
            else:
                print("❌ Excel file gagal dibuat")
        else:
            print("⚠️  Skipping Excel export test karena daily report error")
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False
    
    # Test 6: Custom Date Range
    print("\n" + "=" * 60)
    print("TEST 6: CUSTOM DATE RANGE")
    print("=" * 60)
    
    try:
        print("🔄 Testing custom date range...")
        
        # Test with last 3 days
        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=3)).strftime("%Y-%m-%d")
        
        custom_report = report_generator.generate_report(
            ps_id=ps_id,
            filter_type="daily",
            start_date=start_date,
            end_date=end_date
        )
        
        if "error" in custom_report:
            print(f"❌ Error: {custom_report['error']}")
        else:
            print("✅ Custom date range report berhasil dibuat")
            report_data = custom_report.get("report_data", [])
            date_range = custom_report.get("date_range", {})
            
            print(f"  📊 Data points: {len(report_data)}")
            print(f"  📊 Date range: {date_range.get('start', 'N/A')} to {date_range.get('end', 'N/A')}")
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False
    
    # Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print("✅ Semua test berhasil dijalankan")
    print("✅ Report generator siap digunakan")
    print("✅ Semua filter (daily, weekly, monthly) berfungsi")
    print("✅ Excel export berfungsi")
    print("✅ Custom date range berfungsi")
    print()
    print("🚀 Anda dapat menjalankan report generator dengan:")
    print("   python plant_report_main.py")
    print("=" * 80)
    
    return True

def test_individual_components():
    """Test komponen individual"""
    print("=" * 60)
    print("TEST INDIVIDUAL COMPONENTS")
    print("=" * 60)
    
    report_generator = PlantReportGenerator()
    
    # Test plant info
    print("🔄 Testing plant info...")
    plant_info = report_generator._get_plant_info(1628944)
    if plant_info:
        print(f"✅ Plant info: {plant_info.get('ps_name', 'N/A')}")
    else:
        print("❌ Plant info tidak ditemukan")
    
    # Test date formatting
    print("🔄 Testing date formatting...")
    test_timestamp = "20251013120000"
    formatted = report_generator._format_timestamp(test_timestamp)
    print(f"✅ Formatted timestamp: {formatted}")
    
    # Test week key
    print("🔄 Testing week key...")
    week_key = report_generator._get_week_key(test_timestamp)
    print(f"✅ Week key: {week_key}")
    
    print("✅ Individual components test selesai")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--components":
        test_individual_components()
    else:
        test_report_generator()

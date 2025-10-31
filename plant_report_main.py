"""
Script utama untuk menjalankan Plant Performance Report Generator
"""
import sys
from datetime import datetime, timedelta
from report_generator import PlantReportGenerator

def main():
    """Fungsi utama untuk menjalankan report generator"""
    print("=" * 80)
    print("PLANT PERFORMANCE REPORT GENERATOR")
    print("=" * 80)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Inisialisasi report generator
    print("Menginisialisasi report generator...")
    report_generator = PlantReportGenerator()
    
    try:
        # Pilihan plant
        print("Pilih plant yang akan di-generate report:")
        print("1. SDP PT PAS (1628944)")
        print("2. PH2 PT PAS (1628837)")
        print("3. PH3 PT PAS (1628814)")
        print("4. PH1 PT PAS (1628806)")
        print("5. PH4 PT PAS (1616916)")
        print("6. Custom Plant ID")
        
        plant_choice = input("\nMasukkan pilihan plant (1-6): ").strip()
        
        plant_id = None
        if plant_choice == "1":
            plant_id = 1628944
        elif plant_choice == "2":
            plant_id = 1628837
        elif plant_choice == "3":
            plant_id = 1628814
        elif plant_choice == "4":
            plant_id = 1628806
        elif plant_choice == "5":
            plant_id = 1616916
        elif plant_choice == "6":
            try:
                plant_id = int(input("Masukkan Plant ID: ").strip())
            except ValueError:
                print("❌ Plant ID harus berupa angka")
                return
        else:
            print("❌ Pilihan tidak valid")
            return
        
        # Pilihan filter type
        print("\nPilih jenis filter:")
        print("1. Harian (Daily)")
        print("2. Mingguan (Weekly)")
        print("3. Bulanan (Monthly)")
        
        filter_choice = input("\nMasukkan pilihan filter (1-3): ").strip()
        
        filter_type = None
        if filter_choice == "1":
            filter_type = "daily"
        elif filter_choice == "2":
            filter_type = "weekly"
        elif filter_choice == "3":
            filter_type = "monthly"
        else:
            print("❌ Pilihan tidak valid")
            return
        
        # Pilihan tanggal
        print(f"\nPilih periode untuk report {filter_type}:")
        print("1. Gunakan periode default")
        print("2. Masukkan periode custom")
        
        date_choice = input("\nMasukkan pilihan periode (1-2): ").strip()
        
        start_date = None
        end_date = None
        
        if date_choice == "2":
            try:
                start_date = input("Masukkan tanggal mulai (YYYY-MM-DD): ").strip()
                end_date = input("Masukkan tanggal akhir (YYYY-MM-DD): ").strip()
                
                # Validate date format
                datetime.strptime(start_date, "%Y-%m-%d")
                datetime.strptime(end_date, "%Y-%m-%d")
                
            except ValueError:
                print("❌ Format tanggal tidak valid. Gunakan format YYYY-MM-DD")
                return
        
        # Generate report
        print(f"\n🔄 Generating {filter_type} report for plant {plant_id}...")
        
        report_data = report_generator.generate_report(
            ps_id=plant_id,
            filter_type=filter_type,
            start_date=start_date,
            end_date=end_date
        )
        
        if "error" in report_data:
            print(f"❌ Error: {report_data['error']}")
            return
        
        # Display report summary
        print("\n" + "=" * 60)
        print("REPORT SUMMARY")
        print("=" * 60)
        
        plant_info = report_data.get("plant_info", {})
        print(f"Plant Name: {plant_info.get('ps_name', 'N/A')}")
        print(f"Plant ID: {plant_info.get('ps_id', 'N/A')}")
        print(f"Installed Power: {plant_info.get('total_capcity', {}).get('value', 'N/A')} {plant_info.get('total_capcity', {}).get('unit', '')}")
        print(f"Filter Type: {report_data.get('filter_type', 'N/A')}")
        print(f"Date Range: {report_data.get('date_range', {}).get('start', 'N/A')} to {report_data.get('date_range', {}).get('end', 'N/A')}")
        
        summary = report_data.get("summary", {})
        if summary:
            print(f"Total Data Points: {summary.get('data_points', 0)}")
            print(f"Total Daily Yield: {summary.get('total_daily_yield_kwh', 0):.2f} kWh")
            print(f"Total Yield: {summary.get('total_total_yield_kwh', 0):.2f} kWh")
            print(f"Average Realtime Power: {summary.get('average_realtime_power_kw', 0):.2f} kW")
            print(f"Average Equivalent Hours: {summary.get('average_equivalent_hours', 0):.2f} h")
        
        # Display sample data
        report_rows = report_data.get("report_data", [])
        if report_rows:
            print(f"\nSample Data (showing first 3 rows):")
            print("-" * 120)
            
            # Display headers
            headers = ["Plant Name", "Time", "Installed Power", "Realtime Power", "Daily Yield", "Total Yield", "Equivalent Hours"]
            header_line = " | ".join(f"{h:<15}" for h in headers)
            print(header_line)
            print("-" * 120)
            
            # Display sample rows
            for i, row in enumerate(report_rows[:3]):
                line = f"{row.get('plant_name', '')[:15]:<15} | "
                line += f"{row.get('time', '')[:15]:<15} | "
                line += f"{row.get('installed_power_kwp', 0):<15.2f} | "
                line += f"{row.get('realtime_power_kw', 0):<15.2f} | "
                line += f"{row.get('daily_yield_kwh', 0):<15.2f} | "
                line += f"{row.get('total_yield_kwh', 0):<15.2f} | "
                line += f"{row.get('daily_equivalent_hours', 0):<15.2f}"
                print(line)
            
            if len(report_rows) > 3:
                print(f"... and {len(report_rows) - 3} more rows")
        
        # Export to Excel
        print(f"\n📊 Exporting report to Excel...")
        excel_file = report_generator.export_to_excel(report_data)
        
        if excel_file:
            print(f"✅ Report berhasil diekspor ke: {excel_file}")
        else:
            print("❌ Gagal mengekspor report ke Excel")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Proses dihentikan oleh user")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("Periksa koneksi internet dan kredensial API")
    
    finally:
        print(f"\nWaktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 80)

def show_plant_list():
    """Menampilkan daftar plant yang tersedia"""
    print("=" * 60)
    print("DAFTAR PLANT YANG TERSEDIA")
    print("=" * 60)
    
    report_generator = PlantReportGenerator()
    plants_response = report_generator.api_client.get_plant_list()
    
    if "error" in plants_response:
        print(f"❌ Error: {plants_response['error']}")
        return
    
    if plants_response.get("result_code") != "1":
        print(f"❌ Error API: {plants_response.get('result_msg', 'Unknown error')}")
        return
    
    plants = plants_response.get("result_data", {}).get("pageList", [])
    
    if not plants:
        print("❌ Tidak ada plant ditemukan")
        return
    
    print(f"\n📋 Daftar Plant ({len(plants)} plant):")
    print("-" * 120)
    print(f"{'No':<4} {'Plant ID':<12} {'Plant Name':<25} {'Capacity':<15} {'Total Energy':<15} {'Status':<10}")
    print("-" * 120)
    
    for i, plant in enumerate(plants, 1):
        ps_id = plant.get("ps_id", "")
        ps_name = plant.get("ps_name", "")
        capacity = f"{plant.get('total_capcity', {}).get('value', '')} {plant.get('total_capcity', {}).get('unit', '')}"
        total_energy = f"{plant.get('total_energy', {}).get('value', '')} {plant.get('total_energy', {}).get('unit', '')}"
        status = plant.get("ps_status", "")
        
        print(f"{i:<4} {ps_id:<12} {ps_name[:25]:<25} {capacity:<15} {total_energy:<15} {status:<10}")
    
    print("-" * 120)

def test_report_generator():
    """Test report generator dengan data sample"""
    print("=" * 60)
    print("TEST REPORT GENERATOR")
    print("=" * 60)
    
    report_generator = PlantReportGenerator()
    
    # Test dengan plant yang diketahui
    ps_id = 1628944  # SDP PT PAS
    
    print(f"🔄 Testing report generator dengan plant {ps_id}...")
    
    # Test daily report
    print("\nTest 1: Daily Report...")
    daily_report = report_generator.generate_report(ps_id=ps_id, filter_type="daily")
    
    if "error" in daily_report:
        print(f"❌ Error: {daily_report['error']}")
    else:
        print("✅ Daily report generated successfully")
        print(f"   Data points: {len(daily_report.get('report_data', []))}")
    
    # Test weekly report
    print("\nTest 2: Weekly Report...")
    weekly_report = report_generator.generate_report(ps_id=ps_id, filter_type="weekly")
    
    if "error" in weekly_report:
        print(f"❌ Error: {weekly_report['error']}")
    else:
        print("✅ Weekly report generated successfully")
        print(f"   Data points: {len(weekly_report.get('report_data', []))}")
    
    # Test monthly report
    print("\nTest 3: Monthly Report...")
    monthly_report = report_generator.generate_report(ps_id=ps_id, filter_type="monthly")
    
    if "error" in monthly_report:
        print(f"❌ Error: {monthly_report['error']}")
    else:
        print("✅ Monthly report generated successfully")
        print(f"   Data points: {len(monthly_report.get('report_data', []))}")
    
    print("\n" + "=" * 60)
    print("TEST SELESAI")
    print("=" * 60)

if __name__ == "__main__":
    # Cek apakah user ingin melihat daftar plant atau test
    if len(sys.argv) > 1 and sys.argv[1] == "--list-plants":
        show_plant_list()
    elif len(sys.argv) > 1 and sys.argv[1] == "--test":
        test_report_generator()
    else:
        main()

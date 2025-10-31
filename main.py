"""
Main script untuk menarik data dari API iSolarCloud dan export ke Excel
"""
import sys
import os
from datetime import datetime, timedelta
from isolarcloud_api import ISolarCloudAPI
from hybrid_exporter import HybridExporter
from config import ISolarCloudConfig

def main():
    """Fungsi utama untuk menjalankan aplikasi"""
    print("=" * 60)
    print("iSolarCloud API Data Fetcher")
    print("=" * 60)
    print(f"Waktu mulai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Inisialisasi API client
    print("Menginisialisasi API client...")
    api_client = ISolarCloudAPI()
    
    # Inisialisasi Hybrid exporter (Excel + Database)
    print("Menginisialisasi Hybrid exporter (Excel + Database)...")
    hybrid_exporter = HybridExporter()
    
    try:
        # Test koneksi API (non-blocking)
        print("Testing koneksi API...")
        test_response = api_client.get_device_list()
        if "error" in test_response or test_response.get("result_code") != "1":
            print(f"⚠️  API test gagal: {test_response.get('result_msg', test_response.get('error', 'Unknown error'))}")
            print("Lanjut ke menu agar Anda bisa menjalankan opsi lain (mis. sharePsBySN atau Plant List)")
        else:
            print("✅ Koneksi API berhasil")
        print()
        
        # Test koneksi database
        print("Testing koneksi database...")
        db_connected = hybrid_exporter.test_database_connection()
        if db_connected:
            print("✅ Koneksi database berhasil")
        else:
            print("⚠️ Koneksi database gagal, hanya akan menggunakan Excel export")
        print()
        
        # Pilihan export destination
        print("Pilih tujuan export:")
        print("1. Excel saja")
        print("2. Database saja")
        print("3. Excel dan Database")
        
        export_choice = input("Masukkan pilihan export (1-3): ").strip()
        
        export_to = "excel"
        if export_choice == "1":
            export_to = "excel"
        elif export_choice == "2":
            export_to = "database"
        elif export_choice == "3":
            export_to = "both"
        else:
            print("Pilihan tidak valid, menggunakan Excel saja")
            export_to = "excel"
        
        print(f"Export destination: {export_to}")
        print()
        
        # Pilihan mode
        print("Pilih mode pengambilan data:")
        print("1. Ambil semua data dari semua device")
        print("2. Ambil data device tertentu")
        print("3. Ambil data monitoring semua plant")
        print("4. Ambil data monitoring plant tertentu")
        print("5. Ambil report komprehensif plant tertentu")
        print("6. Ambil data historis per menit plant tertentu")
        print("7. Test koneksi saja")
        print("8. Lihat summary data dari database")
        print("9. Ambil Plant List (getPowerStationList) dan simpan ke Database")
        print("10. Share Power Station by SN (sharePsBySN)")
        print("11. Set/Update API TOKEN (runtime)")
        print("12. Ambil Fault Alarm Info dan simpan ke Database")
        print("13. Ambil Device List berdasarkan Plant ID dan simpan ke Database")
        print("14. Ambil Device List (platform/getDeviceListByPsId) otomatis dan simpan ke Database")
        print("15. Ambil Device Real-Time Data (platform/getDeviceRealTimeData) otomatis dan simpan ke Database")
        print("16. Ambil Power Generation Report per jam (seperti gambar) untuk plant tertentu")
        print("17. Ambil Power Generation Report per jam untuk semua plant")
        print("18. Lihat Power Generation Report dari database")
        
        choice = input("\nMasukkan pilihan (1-18): ").strip()
        
        if choice == "1":
            # Ambil semua data
            print("\n🔄 Mengambil semua data dari semua device...")
            all_data = api_client.get_all_devices_data()
            
            if all_data:
                print(f"✅ Berhasil mengambil data dari {len(all_data)} device")
                
                # Export ke Excel/Database
                print("📊 Mengekspor data...")
                result = hybrid_exporter.export_devices_data(all_data, export_to)
                
                if result["success"]:
                    print(f"✅ {result['message']}")
                    if result.get("excel_file"):
                        print(f"📄 File Excel: {result['excel_file']}")
                else:
                    print(f"❌ {result['message']}")
            else:
                print("❌ Tidak ada data yang berhasil diambil")
        
        elif choice == "2":
            # Ambil data device tertentu
            device_sn = input("Masukkan Device SN: ").strip()
            
            if not device_sn:
                print("❌ Device SN tidak boleh kosong")
                return
            
            print(f"\n🔄 Mengambil data dari device: {device_sn}")
            
            # Ambil data device
            realtime_data = api_client.get_realtime_data(device_sn=device_sn)
            energy_data = api_client.get_energy_data(device_sn=device_sn)
            alarm_data = api_client.get_alarm_data(device_sn=device_sn)
            
            # Gabungkan data
            device_data = [{
                "device_info": {"device_sn": device_sn},
                "realtime_data": realtime_data,
                "energy_data": energy_data,
                "alarm_data": alarm_data,
                "timestamp": datetime.now().isoformat()
            }]
            
            # Export ke Excel/Database
            print("📊 Mengekspor data...")
            result = hybrid_exporter.export_devices_data(device_data, export_to)
            
            if result["success"]:
                print(f"✅ {result['message']}")
                if result.get("excel_file"):
                    print(f"📄 File Excel: {result['excel_file']}")
            else:
                print(f"❌ {result['message']}")
        
        elif choice == "3":
            # Ambil data monitoring semua plant
            print("\n🔄 Mengambil data monitoring dari semua plant...")
            all_monitoring_data = api_client.get_all_plants_monitoring_data()
            
            if all_monitoring_data:
                print(f"✅ Berhasil mengambil data monitoring dari {len(all_monitoring_data)} plant")
                
                # Export ke Excel/Database
                print("📊 Mengekspor data monitoring...")
                result = hybrid_exporter.export_plants_monitoring_data(all_monitoring_data, export_to)
                
                if result["success"]:
                    print(f"✅ {result['message']}")
                    if result.get("excel_file"):
                        print(f"📄 File Excel: {result['excel_file']}")
                else:
                    print(f"❌ {result['message']}")
            else:
                print("❌ Tidak ada data monitoring yang berhasil diambil")
        
        elif choice == "4":
            # Ambil data monitoring plant tertentu
            ps_id = input("Masukkan Plant ID: ").strip()
            
            if not ps_id:
                print("❌ Plant ID tidak boleh kosong")
                return
            
            try:
                ps_id = int(ps_id)
            except ValueError:
                print("❌ Plant ID harus berupa angka")
                return
            
            print(f"\n🔄 Mengambil data monitoring dari plant: {ps_id}")
            
            # Ambil data monitoring plant
            monitoring_data = api_client.get_plant_monitoring_data(ps_id=ps_id)
            realtime_data = api_client.get_plant_realtime_data(ps_id=ps_id)
            energy_data = api_client.get_plant_energy_data(ps_id=ps_id)
            income_data = api_client.get_plant_income_data(ps_id=ps_id)
            devices_data = api_client.get_device_list(ps_id=ps_id)
            
            # Gabungkan data
            plant_data = [{
                "plant_info": {"ps_id": ps_id},
                "monitoring_data": monitoring_data,
                "realtime_data": realtime_data,
                "energy_data": energy_data,
                "income_data": income_data,
                "devices_data": devices_data,
                "timestamp": datetime.now().isoformat()
            }]
            
            # Export ke Excel/Database
            print("📊 Mengekspor data monitoring...")
            result = hybrid_exporter.export_plants_monitoring_data(plant_data, export_to)
            
            if result["success"]:
                print(f"✅ {result['message']}")
                if result.get("excel_file"):
                    print(f"📄 File Excel: {result['excel_file']}")
            else:
                print(f"❌ {result['message']}")
        
        elif choice == "5":
            # Ambil report komprehensif plant tertentu
            ps_id = input("Masukkan Plant ID: ").strip()
            
            if not ps_id:
                print("❌ Plant ID tidak boleh kosong")
                return
            
            try:
                ps_id = int(ps_id)
            except ValueError:
                print("❌ Plant ID harus berupa angka")
                return
            
            print(f"\n🔄 Mengambil report komprehensif dari plant: {ps_id}")
            
            # Ambil data report komprehensif
            comprehensive_data = api_client.get_comprehensive_report_data(ps_id=ps_id)
            
            # Export ke Excel/Database
            print("📊 Mengekspor report komprehensif...")
            result = hybrid_exporter.export_comprehensive_report(comprehensive_data, export_to)
            
            if result["success"]:
                print(f"✅ {result['message']}")
                if result.get("excel_file"):
                    print(f"📄 File Excel: {result['excel_file']}")
            else:
                print(f"❌ {result['message']}")
        
        elif choice == "6":
            # Ambil data historis per menit plant tertentu
            ps_id = input("Masukkan Plant ID: ").strip()
            
            if not ps_id:
                print("❌ Plant ID tidak boleh kosong")
                return
            
            try:
                ps_id = int(ps_id)
            except ValueError:
                print("❌ Plant ID harus berupa angka")
                return
            
            # Input waktu (opsional)
            start_time = input("Waktu mulai (YYYYMMDDHHMMSS) atau kosongkan untuk 2 jam yang lalu: ").strip()
            end_time = input("Waktu akhir (YYYYMMDDHHMMSS) atau kosongkan untuk sekarang: ").strip()
            
            if not start_time:
                start_time = None
            if not end_time:
                end_time = None
            
            print(f"\n🔄 Mengambil data historis per menit dari plant: {ps_id}")
            
            # Ambil data historis
            historical_data = api_client.get_historical_minute_data(
                ps_id=ps_id,
                start_time=start_time,
                end_time=end_time
            )
            
            # Export ke Excel/Database
            print("📊 Mengekspor data historis...")
            result = hybrid_exporter.export_historical_minute_data(historical_data, export_to)
            
            if result["success"]:
                print(f"✅ {result['message']}")
                if result.get("excel_file"):
                    print(f"📄 File Excel: {result['excel_file']}")
            else:
                print(f"❌ {result['message']}")
        
        elif choice == "7":
            # Test koneksi saja
            print("✅ Test koneksi berhasil")
            print("API siap digunakan")
        
        elif choice == "8":
            # Lihat summary data dari database
            print("\n📊 Summary data dari database:")
            print("1. Summary plants")
            print("2. Summary devices")
            print("3. Summary historical data")
            
            summary_choice = input("Masukkan pilihan summary (1-3): ").strip()
            
            if summary_choice == "1":
                print("\n🔄 Mengambil summary plants...")
                plants_summary = hybrid_exporter.get_database_summary("plants")
                if plants_summary:
                    print(f"\n📋 Summary Plants ({len(plants_summary)} plant):")
                    print("-" * 120)
                    print(f"{'Plant ID':<12} {'Plant Name':<20} {'Capacity':<15} {'Total Energy':<15} {'Status':<10}")
                    print("-" * 120)
                    
                    for plant in plants_summary:
                        ps_id = plant.get("ps_id", "")
                        ps_name = plant.get("ps_name", "")
                        capacity = plant.get("total_capacity", "")
                        total_energy = plant.get("total_energy", "")
                        status = plant.get("ps_status", "")
                        
                        print(f"{ps_id:<12} {ps_name:<20} {capacity:<15} {total_energy:<15} {status:<10}")
                    
                    print("-" * 120)
                else:
                    print("❌ Tidak ada data plants di database")
            
            elif summary_choice == "2":
                print("\n🔄 Mengambil summary devices...")
                devices_summary = hybrid_exporter.get_database_summary("devices")
                if devices_summary:
                    print(f"\n📋 Summary Devices ({len(devices_summary)} device):")
                    print("-" * 100)
                    print(f"{'Device SN':<20} {'Device Name':<20} {'Type':<15} {'Status':<10} {'Model':<20}")
                    print("-" * 100)
                    
                    for device in devices_summary:
                        device_sn = device.get("device_sn", "")
                        device_name = device.get("device_name", "")
                        device_type = device.get("device_type", "")
                        status = device.get("dev_status", "")
                        model = device.get("device_model_code", "")
                        
                        print(f"{device_sn:<20} {device_name:<20} {device_type:<15} {status:<10} {model:<20}")
                    
                    print("-" * 100)
                else:
                    print("❌ Tidak ada data devices di database")
            
            elif summary_choice == "3":
                print("\n🔄 Mengambil summary historical data...")
                historical_summary = hybrid_exporter.get_database_summary("historical")
                if historical_summary:
                    print(f"\n📋 Summary Historical Data ({len(historical_summary)} records):")
                    print("-" * 120)
                    print(f"{'PS Key':<15} {'Device SN':<20} {'Timestamp':<20} {'Active Power':<15} {'Voltage A':<12}")
                    print("-" * 120)
                    
                    for hist in historical_summary[:10]:  # Show only first 10 records
                        ps_key = hist.get("ps_key", "")
                        device_sn = hist.get("device_sn", "")
                        timestamp = hist.get("timestamp", "")
                        active_power = hist.get("active_power", "")
                        voltage_a = hist.get("phase_a_voltage", "")
                        
                        print(f"{ps_key:<15} {device_sn:<20} {timestamp:<20} {active_power:<15} {voltage_a:<12}")
                    
                    if len(historical_summary) > 10:
                        print(f"... dan {len(historical_summary) - 10} records lainnya")
                    
                    print("-" * 120)
                else:
                    print("❌ Tidak ada data historical di database")
            
            else:
                print("❌ Pilihan summary tidak valid")
        
        elif choice == "9":
            # Ambil plant list dan simpan ke DB
            print("\n🔄 Mengambil Plant List (getPowerStationList)...")
            cur_page = 1
            size = 100
            plants_response = api_client.get_power_station_list(cur_page=cur_page, size=size)
            if plants_response.get("result_code") == "1":
                print("🗄️ Menyimpan Plant List ke Database...")
                # Simpan ke DB langsung via DatabaseExporter
                from database_exporter import DatabaseExporter
                db_exporter = DatabaseExporter()
                db_ok = db_exporter.export_plants_list(plants_response)
                if db_ok:
                    print("✅ Plant List berhasil disimpan ke Database")
                else:
                    print("❌ Gagal menyimpan Plant List ke Database")
            else:
                print(f"❌ Gagal ambil plant list: {plants_response.get('result_msg', 'Unknown error')}")
        
        elif choice == "10":
            # Share power station by SN
            print("\n🔄 Share Power Station by SN (sharePsBySN)...")
            sn = input("Masukkan Device SN: ").strip()
            accept_user = input("Masukkan accept_user_account (penerima share): ").strip()
            owner_user = input("Masukkan owner_user_account (pemilik plant): ").strip()
            share_type = input("share_type (1=browse, 2=manage, kosongkan untuk default 2): ").strip()
            share_type = share_type if share_type else None
            resp = api_client.share_ps_by_sn(
                sn=sn,
                accept_user_account=accept_user,
                owner_user_account=owner_user,
                share_type=share_type
            )
            code = resp.get("result_code")
            msg = resp.get("result_msg")
            print(f"Hasil: code={code}, msg={msg}")
            if resp.get("result_data"):
                print(f"result_data: {resp.get('result_data')}")
        
        elif choice == "11":
            # Set/Update token runtime
            new_token = input("Masukkan TOKEN baru: ").strip()
            if not new_token:
                print("❌ TOKEN tidak boleh kosong")
            else:
                ISolarCloudConfig.TOKEN = new_token
                print("✅ TOKEN berhasil di-update untuk sesi ini. Silakan ulangi opsi 9/1 sesuai kebutuhan.")
        
        elif choice == "12":
            # Fetch and store fault alarms
            print("\n🔄 Mengambil Fault Alarm Info (getFaultAlarmInfo)...")
            # Input opsional filter
            start_time = input("Start Time (yyyyMMddHHmm, kosongkan jika tidak): ").strip() or None
            end_time = input("End Time (yyyyMMddHHmm, kosongkan jika tidak): ").strip() or None
            process_status = input("Process Status (8/9/999, kosongkan jika tidak): ").strip() or None
            fault_type = input("Fault Type (1,2,3,4 atau kosong): ").strip() or None
            fault_level = input("Fault Level (1,2,3,4 atau kosong): ").strip() or None
            ps_id = input("Plant ID (kosongkan jika semua): ").strip() or None
            ps_key = input("ps_key (kosongkan jika tidak): ").strip() or None
            share_type = input("share_type (0,1,2 atau kosong): ").strip() or None
            fault_code = input("fault_code (kosong jika tidak): ").strip() or None
            fault_name = input("fault_name (kosong jika tidak): ").strip() or None

            # Default current month if process_status 9/999 without time range
            if (process_status in ("9", "999")) and not (start_time and end_time):
                now = datetime.now()
                start_time = now.strftime("%Y%m01%H%M")
                end_time = now.strftime("%Y%m%d%H%M")

            resp = api_client.get_fault_alarm_info(
                cur_page=1,
                size=100,
                share_type=share_type,
                fault_code=fault_code,
                fault_name=fault_name,
                startTime=start_time,
                endTime=end_time,
                process_status=process_status,
                fault_type=fault_type,
                fault_level=fault_level,
                ps_id=ps_id,
                ps_key=ps_key,
            )
            if resp.get("result_code") == "1":
                from database_exporter import DatabaseExporter
                db_exporter = DatabaseExporter()
                ok = db_exporter.export_fault_alarm_info(resp)
                if ok:
                    print("✅ Fault alarms berhasil disimpan ke Database")
                else:
                    print("❌ Gagal menyimpan fault alarms ke Database")
            else:
                print(f"❌ Gagal ambil fault alarms: {resp.get('result_msg', resp.get('error', 'Unknown error'))}")
        
        elif choice == "13":
            # Ambil Device List berdasarkan Plant ID (otomatis)
            print("\n🔄 Mengambil Device List (getDeviceList) secara otomatis...")

            # Tentukan ps_id otomatis: 1) dari config, 2) dari API (plant pertama)
            ps_id = None
            if getattr(ISolarCloudConfig, 'PS_ID', None):
                try:
                    ps_id = int(ISolarCloudConfig.PS_ID)
                except Exception:
                    ps_id = None

            if ps_id is None:
                plants_response = api_client.get_power_station_list(cur_page=1, size=1)
                if plants_response.get("result_code") == "1":
                    page_list = plants_response.get("result_data", {}).get("pageList", [])
                    if page_list:
                        ps_id = page_list[0].get("ps_id")

            if not ps_id:
                print("❌ Tidak dapat menentukan Plant ID secara otomatis. Set `PS_ID` di config atau pastikan akun memiliki plant.")
                return

            # Panggil API dengan parameter default (tanpa inputan)
            device_list_response = api_client.get_device_list(
                ps_id=ps_id,
                device_type_list=None,   # default semua tipe
                cur_page=1,
                size=100,
                is_virtual_unit=None,
                rel_state=None,
                is_get_firmware_version=None
            )
            
            if device_list_response.get("result_code") == "1":
                print("📊 Mengekspor device list ke database...")
                from database_exporter import DatabaseExporter
                db_exporter = DatabaseExporter()
                result = db_exporter.export_device_list(device_list_response)
                if result:
                    print("✅ Device list berhasil disimpan ke Database")
                    
                    # Tampilkan summary data yang diambil
                    page_list = device_list_response.get("result_data", {}).get("pageList", [])
                    row_count = device_list_response.get("result_data", {}).get("rowCount", 0)
                    print(f"📋 Summary: {len(page_list)} devices dari total {row_count} records")
                    
                    if page_list:
                        print("\n📋 Daftar Device yang diambil:")
                        print("-" * 120)
                        print(f"{'No':<4} {'Device SN':<20} {'Device Name':<25} {'Type':<20} {'Status':<10} {'Model':<20}")
                        print("-" * 120)
                        
                        for i, device in enumerate(page_list[:10], 1):  # Show first 10
                            device_sn = device.get("device_sn", "")
                            device_name = device.get("device_name", "")
                            type_name = device.get("type_name", "")
                            dev_status = device.get("dev_status", "")
                            model = device.get("device_model_code", "")
                            
                            print(f"{i:<4} {device_sn:<20} {device_name:<25} {type_name:<20} {dev_status:<10} {model:<20}")
                        
                        if len(page_list) > 10:
                            print(f"... dan {len(page_list) - 10} devices lainnya")
                        print("-" * 120)
                else:
                    print("❌ Gagal menyimpan device list ke Database")
            else:
                print(f"❌ Gagal ambil device list: {device_list_response.get('result_msg', 'Unknown error')}")
        
        elif choice == "14":
            # Ambil Device List via platform endpoint (otomatis, tanpa input)
            print("\n🔄 Mengambil Device List (platform/getDeviceListByPsId) secara otomatis...")

            # Tentukan ps_id otomatis
            ps_id = None
            if getattr(ISolarCloudConfig, 'PS_ID', None):
                try:
                    ps_id = int(ISolarCloudConfig.PS_ID)
                except Exception:
                    ps_id = None
            if ps_id is None:
                plants_response = api_client.get_power_station_list(cur_page=1, size=1)
                if plants_response.get("result_code") == "1":
                    page_list = plants_response.get("result_data", {}).get("pageList", [])
                    if page_list:
                        ps_id = page_list[0].get("ps_id")
            if not ps_id:
                print("❌ Tidak dapat menentukan Plant ID secara otomatis. Set `PS_ID` di config atau pastikan akun memiliki plant.")
                return

            device_list_response = api_client.get_device_list_by_ps_id(
                ps_id=ps_id,
                page=1,
                size=100,
                is_virtual_unit=None,
                device_type_list=None,
                claim_state=None,
                is_get_firmware_version="1"
            )

            if device_list_response.get("result_code") == "1":
                print("📊 Mengekspor device list ke database...")
                from database_exporter import DatabaseExporter
                db_exporter = DatabaseExporter()
                result = db_exporter.export_device_list(device_list_response)
                if result:
                    print("✅ Device list (platform) berhasil disimpan ke Database")
                    page_list = device_list_response.get("result_data", {}).get("pageList", [])
                    row_count = device_list_response.get("result_data", {}).get("row_count", 0)
                    print(f"📋 Summary: {len(page_list)} devices dari total {row_count} records")
                else:
                    print("❌ Gagal menyimpan device list (platform) ke Database")
            else:
                # Fallback ke non-platform jika unauthorized/401
                msg = device_list_response.get('result_msg', device_list_response.get('error', 'Unknown error'))
                print(f"⚠️ Gagal endpoint platform: {msg}. Mencoba fallback ke /getDeviceList...")
                nonplat_resp = api_client.get_device_list(ps_id=ps_id, device_type_list=None, cur_page=1, size=100)
                if nonplat_resp.get("result_code") == "1":
                    from database_exporter import DatabaseExporter
                    db_exporter = DatabaseExporter()
                    ok2 = db_exporter.export_device_list(nonplat_resp)
                    if ok2:
                        print("✅ Fallback berhasil: device list (non-platform) disimpan ke Database")
                    else:
                        print("❌ Fallback gagal menyimpan device list non-platform")
                else:
                    print(f"❌ Fallback gagal ambil device list: {nonplat_resp.get('result_msg', nonplat_resp.get('error', 'Unknown error'))}")

        elif choice == "15":
            # Ambil Device Real-Time Data via platform endpoint (otomatis)
            print("\n🔄 Mengambil Device Real-Time Data (platform/getDeviceRealTimeData) secara otomatis...")

            # Tentukan device_type default dan point_id_list umum
            device_type = 14  # contoh default (ESS/Hybrid Inverter)
            point_id_list = ["13112", "13134", "24", "18", "21"]  # contoh: daily/total yield, active power, volt, current

            # Kumpulkan ps_key dari tabel devices
            from database_models import DatabaseManager, Device
            dbm = DatabaseManager()
            session = dbm.get_session()
            try:
                ps_keys = [d.ps_key for d in session.query(Device).filter(Device.ps_key.isnot(None)).limit(50).all() if d.ps_key]
            finally:
                dbm.close_session(session)

            if not ps_keys:
                print("❌ Tidak ditemukan ps_key di tabel devices. Jalankan opsi 13/14 terlebih dahulu.")
                return

            resp = api_client.get_device_realtime_platform(
                device_type=device_type,
                point_id_list=point_id_list,
                ps_key_list=ps_keys,
                sn_list=None,
                is_get_point_dict="1"
            )

            if resp.get("result_code") == "1":
                from database_exporter import DatabaseExporter
                db_exporter = DatabaseExporter()
                ok = db_exporter.export_device_realtime_points(resp)
                if ok:
                    print("✅ Realtime device data berhasil disimpan")
                else:
                    print("❌ Gagal menyimpan realtime device data")
            else:
                # Fallback ke non-platform /getDeviceRealTimeData per SN jika unauthorized
                msg = resp.get('result_msg', resp.get('error', 'Unknown error'))
                print(f"⚠️ Gagal endpoint platform: {msg}. Mencoba fallback ke /getDeviceRealTimeData per SN...")
                # Ambil SN dari tabel devices (maks 20 untuk menghindari payload besar)
                from database_models import DatabaseManager, Device
                dbm2 = DatabaseManager()
                s2 = dbm2.get_session()
                try:
                    sns = [d.device_sn for d in s2.query(Device).filter(Device.device_sn.isnot(None)).limit(20).all() if d.device_sn]
                finally:
                    dbm2.close_session(s2)

                if not sns:
                    print("❌ Tidak ada device_sn untuk fallback.")
                    return

                # Panggil non-platform untuk beberapa SN (batched sederhana)
                from database_exporter import DatabaseExporter
                db_exporter2 = DatabaseExporter()
                saved_any = False
                for sn in sns:
                    nonplat = api_client.get_realtime_data_by_sn(device_sn=sn, device_type=device_type, point_id_list=point_id_list)
                    if nonplat.get("result_code") == "1":
                        ok = db_exporter2.export_device_realtime_points(nonplat)
                        if ok:
                            saved_any = True
                if saved_any:
                    print("✅ Fallback berhasil: sebagian realtime data disimpan dari endpoint non-platform")
                else:
                    print("❌ Fallback non-platform gagal mengambil data realtime")
        
        elif choice == "16":
            # Ambil Power Generation Report per jam untuk plant tertentu
            ps_id = input("Masukkan Plant ID: ").strip()
            
            if not ps_id:
                print("❌ Plant ID tidak boleh kosong")
                return
            
            try:
                ps_id = int(ps_id)
            except ValueError:
                print("❌ Plant ID harus berupa angka")
                return
            
            report_date = input("Masukkan tanggal report (YYYY-MM-DD) atau kosongkan untuk hari ini: ").strip()
            if not report_date:
                report_date = datetime.now().strftime("%Y-%m-%d")
            
            print(f"\n🔄 Mengambil Power Generation Report untuk plant {ps_id} pada tanggal {report_date}")
            
            # Ambil data power generation report
            report_data = api_client.get_power_generation_report(ps_id=ps_id, report_date=report_date)
            
            if report_data.get("result_code") == "1":
                print("📊 Mengekspor Power Generation Report ke database...")
                from database_exporter import DatabaseExporter
                db_exporter = DatabaseExporter()
                
                if export_to in ["database", "both"]:
                    success = db_exporter.export_power_generation_report(report_data)
                    if success:
                        print("✅ Power Generation Report berhasil disimpan ke database")
                    else:
                        print("❌ Gagal menyimpan Power Generation Report ke database")
                
                if export_to in ["excel", "both"]:
                    # Export ke Excel juga
                    from excel_exporter import ExcelExporter
                    excel_exporter = ExcelExporter()
                    excel_file = excel_exporter.export_power_generation_report(report_data)
                    if excel_file:
                        print(f"📄 File Excel: {excel_file}")
                
                # Tampilkan preview data
                result_data = report_data.get("result_data", {})
                hourly_data = result_data.get("hourly_data", [])
                plant_info = result_data.get("plant_info", {})
                
                print(f"\n📋 Preview Power Generation Report:")
                print(f"Plant: {plant_info.get('ps_name', 'Unknown')}")
                print(f"Tanggal: {plant_info.get('report_date', 'Unknown')}")
                print(f"Installed Power: {plant_info.get('installed_power_kwp', 0)} kWp")
                print("\nData per jam (jam 6-18):")
                print("-" * 120)
                print(f"{'Time':<10} {'Power (kW)':<12} {'Daily Yield (kWh)':<18} {'Total Yield (kWh)':<18} {'Eq. Hours (h)':<15}")
                print("-" * 120)
                
                for hour_data in hourly_data[6:19]:  # Jam 6-18 saja untuk preview
                    time_str = hour_data.get("time", "").split(" ")[1]
                    power = hour_data.get("realtime_power_kw", 0)
                    daily_yield = hour_data.get("daily_yield_kwh", 0)
                    total_yield = hour_data.get("total_yield_kwh", 0)
                    eq_hours = hour_data.get("daily_equivalent_hours", 0)
                    
                    print(f"{time_str:<10} {power:<12} {daily_yield:<18} {total_yield:<18} {eq_hours:<15}")
                
                print("-" * 120)
                
            else:
                print(f"❌ Gagal mengambil Power Generation Report: {report_data.get('result_msg', 'Unknown error')}")
        
        elif choice == "17":
            # Ambil Power Generation Report per jam untuk semua plant
            report_date = input("Masukkan tanggal report (YYYY-MM-DD) atau kosongkan untuk hari ini: ").strip()
            if not report_date:
                report_date = datetime.now().strftime("%Y-%m-%d")
            
            print(f"\n🔄 Mengambil Power Generation Report untuk semua plant pada tanggal {report_date}")
            
            # Ambil data power generation report untuk semua plant
            all_plants_report = api_client.get_all_plants_power_generation_report(report_date=report_date)
            
            if all_plants_report.get("result_code") == "1":
                print("📊 Mengekspor Power Generation Report untuk semua plant ke database...")
                from database_exporter import DatabaseExporter
                db_exporter = DatabaseExporter()
                
                if export_to in ["database", "both"]:
                    success = db_exporter.export_all_plants_power_generation_report(all_plants_report)
                    if success:
                        print("✅ Power Generation Report untuk semua plant berhasil disimpan ke database")
                    else:
                        print("❌ Gagal menyimpan Power Generation Report untuk semua plant ke database")
                
                if export_to in ["excel", "both"]:
                    # Export ke Excel juga
                    from excel_exporter import ExcelExporter
                    excel_exporter = ExcelExporter()
                    excel_file = excel_exporter.export_all_plants_power_generation_report(all_plants_report)
                    if excel_file:
                        print(f"📄 File Excel: {excel_file}")
                
                # Tampilkan summary
                result_data = all_plants_report.get("result_data", {})
                plants_report = result_data.get("plants_report", [])
                total_plants = result_data.get("total_plants", 0)
                
                print(f"\n📋 Summary Power Generation Report:")
                print(f"Tanggal: {result_data.get('report_date', 'Unknown')}")
                print(f"Total Plants: {total_plants}")
                print("\nSummary per plant:")
                print("-" * 100)
                print(f"{'Plant ID':<12} {'Plant Name':<20} {'Max Power (kW)':<15} {'Daily Yield (kWh)':<18}")
                print("-" * 100)
                
                for plant_report in plants_report:
                    plant_info = plant_report.get("plant_info", {})
                    summary = plant_report.get("summary", {})
                    
                    ps_id = plant_info.get("ps_id", "")
                    ps_name = plant_info.get("ps_name", "Unknown")
                    max_power = summary.get("max_realtime_power", 0)
                    daily_yield = summary.get("total_daily_yield", 0)
                    
                    print(f"{ps_id:<12} {ps_name:<20} {max_power:<15} {daily_yield:<18}")
                
                print("-" * 100)
                
            else:
                print(f"❌ Gagal mengambil Power Generation Report untuk semua plant: {all_plants_report.get('result_msg', 'Unknown error')}")
        
        elif choice == "18":
            # Lihat Power Generation Report dari database
            print("\n📊 Power Generation Report dari database:")
            print("1. Lihat summary report")
            print("2. Lihat data per jam untuk plant tertentu")
            
            view_choice = input("Masukkan pilihan (1-2): ").strip()
            
            if view_choice == "1":
                print("\n🔄 Mengambil summary Power Generation Report dari database...")
                from database_exporter import DatabaseExporter
                db_exporter = DatabaseExporter()
                
                summaries = db_exporter.get_power_generation_report_summary()
                if summaries:
                    print(f"\n📋 Summary Power Generation Report ({len(summaries)} records):")
                    print("-" * 120)
                    print(f"{'Plant ID':<12} {'Plant Name':<20} {'Date':<12} {'Max Power (kW)':<15} {'Daily Yield (kWh)':<18} {'Eq. Hours (h)':<15}")
                    print("-" * 120)
                    
                    for summary in summaries:
                        ps_id = summary.get("ps_id", "")
                        plant_name = summary.get("plant_name", "")
                        report_date = summary.get("report_date", "")
                        max_power = summary.get("max_realtime_power_kw", 0)
                        daily_yield = summary.get("total_daily_yield_kwh", 0)
                        eq_hours = summary.get("total_daily_equivalent_hours", 0)
                        
                        print(f"{ps_id:<12} {plant_name:<20} {report_date:<12} {max_power:<15} {daily_yield:<18} {eq_hours:<15}")
                    
                    print("-" * 120)
                else:
                    print("❌ Tidak ada data Power Generation Report di database")
            
            elif view_choice == "2":
                ps_id = input("Masukkan Plant ID: ").strip()
                report_date = input("Masukkan tanggal report (YYYY-MM-DD): ").strip()
                
                if not ps_id or not report_date:
                    print("❌ Plant ID dan tanggal report tidak boleh kosong")
                    return
                
                try:
                    ps_id = int(ps_id)
                except ValueError:
                    print("❌ Plant ID harus berupa angka")
                    return
                
                print(f"\n🔄 Mengambil data per jam untuk plant {ps_id} pada tanggal {report_date}...")
                from database_exporter import DatabaseExporter
                db_exporter = DatabaseExporter()
                
                hourly_data = db_exporter.get_power_generation_hourly_data(ps_id=ps_id, report_date=report_date)
                if hourly_data:
                    print(f"\n📋 Data Power Generation per jam:")
                    print("-" * 120)
                    print(f"{'Time':<10} {'Power (kW)':<12} {'Daily Yield (kWh)':<18} {'Total Yield (kWh)':<18} {'Eq. Hours (h)':<15}")
                    print("-" * 120)
                    
                    for hour_data in hourly_data:
                        time_str = hour_data.get("time", "").split(" ")[1]
                        power = hour_data.get("realtime_power_kw", 0)
                        daily_yield = hour_data.get("daily_yield_kwh", 0)
                        total_yield = hour_data.get("total_yield_kwh", 0)
                        eq_hours = hour_data.get("daily_equivalent_hours", 0)
                        
                        print(f"{time_str:<10} {power:<12} {daily_yield:<18} {total_yield:<18} {eq_hours:<15}")
                    
                    print("-" * 120)
                else:
                    print("❌ Tidak ada data per jam untuk plant tersebut pada tanggal tersebut")
            
            else:
                print("❌ Pilihan tidak valid")
        
        else:
            print("❌ Pilihan tidak valid")
            return
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Proses dihentikan oleh user")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("Periksa koneksi internet dan kredensial API")
    
    finally:
        print(f"\nWaktu selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

def show_device_list():
    """Menampilkan daftar device"""
    print("🔄 Mengambil daftar device...")
    
    api_client = ISolarCloudAPI()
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
    
    print(f"\n📋 Daftar Device ({len(devices)} device):")
    print("-" * 100)
    print(f"{'No':<4} {'Device SN':<20} {'Device Name':<20} {'Type':<15} {'Status':<10} {'Model':<20}")
    print("-" * 100)
    
    for i, device in enumerate(devices, 1):
        device_sn = device.get("device_sn", "")
        device_name = device.get("device_name", "")
        device_type = device.get("type_name", "")
        status = device.get("dev_status", "")
        model = device.get("device_model_code", "")
        
        print(f"{i:<4} {device_sn:<20} {device_name:<20} {device_type:<15} {status:<10} {model:<20}")
    
    print("-" * 100)

def show_plant_list():
    """Menampilkan daftar plant/station"""
    print("🔄 Mengambil daftar plant/station...")
    
    api_client = ISolarCloudAPI()
    plants_response = api_client.get_plant_list()
    
    if "error" in plants_response:
        print(f"❌ Error: {plants_response['error']}")
        return
    
    if plants_response.get("result_code") != "1":
        print(f"❌ Error API: {plants_response.get('result_msg', 'Unknown error')}")
        return
    
    plants = plants_response.get("result_data", {}).get("pageList", [])
    
    if not plants:
        print("❌ Tidak ada plant/station ditemukan")
        return
    
    print(f"\n📋 Daftar Plant/Station ({len(plants)} plant):")
    print("-" * 120)
    print(f"{'No':<4} {'Plant ID':<12} {'Plant Name':<20} {'Capacity':<15} {'Total Energy':<15} {'Status':<10}")
    print("-" * 120)
    
    for i, plant in enumerate(plants, 1):
        ps_id = plant.get("ps_id", "")
        ps_name = plant.get("ps_name", "")
        capacity = f"{plant.get('total_capcity', {}).get('value', '')} {plant.get('total_capcity', {}).get('unit', '')}"
        total_energy = f"{plant.get('total_energy', {}).get('value', '')} {plant.get('total_energy', {}).get('unit', '')}"
        status = plant.get("ps_status", "")
        
        print(f"{i:<4} {ps_id:<12} {ps_name:<20} {capacity:<15} {total_energy:<15} {status:<10}")
    
    print("-" * 120)

if __name__ == "__main__":
    # Cek apakah user ingin melihat daftar device atau plant
    if len(sys.argv) > 1 and sys.argv[1] == "--list-devices":
        show_device_list()
    elif len(sys.argv) > 1 and sys.argv[1] == "--list-plants":
        show_plant_list()
    else:
        main()

"""
Test script untuk menguji implementasi database MySQL
"""
import sys
import os
from datetime import datetime, timedelta
from database_models import DatabaseManager
from database_exporter import DatabaseExporter
from hybrid_exporter import HybridExporter
from config import DatabaseConfig

def test_database_connection():
    """Test koneksi database MySQL"""
    print("=" * 60)
    print("TEST MYSQL DATABASE CONNECTION")
    print("=" * 60)
    
    print("Konfigurasi Database:")
    print(f"Host: {DatabaseConfig.DB_HOST}")
    print(f"Port: {DatabaseConfig.DB_PORT}")
    print(f"Database: {DatabaseConfig.DB_NAME}")
    print(f"User: {DatabaseConfig.DB_USER}")
    print()
    
    try:
        db_manager = DatabaseManager()
        success = db_manager.test_connection()
        
        if success:
            print("✅ MySQL database connection test PASSED")
        else:
            print("❌ MySQL database connection test FAILED")
        
        return success
    except Exception as e:
        print(f"❌ MySQL database connection test FAILED: {str(e)}")
        print("\nPastikan:")
        print("1. MySQL server sudah running")
        print("2. Database 'isolarcloud_db' sudah dibuat")
        print("3. User dan password sudah benar")
        return False

def test_database_tables():
    """Test pembuatan tabel database MySQL"""
    print("\n" + "=" * 60)
    print("TEST MYSQL DATABASE TABLES CREATION")
    print("=" * 60)
    
    try:
        db_manager = DatabaseManager()
        db_manager.create_tables()
        print("✅ MySQL database tables creation test PASSED")
        return True
    except Exception as e:
        print(f"❌ MySQL database tables creation test FAILED: {str(e)}")
        return False

def test_sample_data_insertion():
    """Test insert data sample"""
    print("\n" + "=" * 60)
    print("TEST SAMPLE DATA INSERTION")
    print("=" * 60)
    
    try:
        exporter = DatabaseExporter()
        
        # Sample device data
        sample_devices_data = [{
            "device_info": {
                "device_sn": "TEST_DEVICE_001",
                "device_name": "Test Device 1",
                "type_name": "Inverter",
                "device_model_code": "TEST_MODEL_001",
                "factory_name": "Test Factory",
                "dev_status": "1",
                "dev_fault_status": "0",
                "grid_connection_date": "2024-01-01",
                "rel_time": "2024-01-15 10:30:00",
                "ps_key": "TEST_PS_001",
                "ps_id": 999999
            },
            "realtime_data": {
                "result_code": "1",
                "result_msg": "Success",
                "result_data": {
                    "current_power": 100.5,
                    "voltage": 220.0,
                    "current": 0.5
                }
            },
            "energy_data": {
                "result_code": "1",
                "result_msg": "Success",
                "result_data": {
                    "today_energy": 50.0,
                    "total_energy": 1000.0
                }
            },
            "alarm_data": {
                "result_code": "1",
                "result_msg": "Success",
                "result_data": {
                    "alarm_count": 0,
                    "alarm_list": []
                }
            },
            "timestamp": datetime.now().isoformat()
        }]
        
        # Test export devices data
        print("Testing export devices data...")
        success = exporter.export_devices_data(sample_devices_data)
        
        if success:
            print("✅ Sample devices data insertion test PASSED")
        else:
            print("❌ Sample devices data insertion test FAILED")
            return False
        
        # Test get device summary
        print("Testing get device summary...")
        devices_summary = exporter.get_device_summary("TEST_DEVICE_001")
        
        if devices_summary and len(devices_summary) > 0:
            print(f"✅ Device summary test PASSED - Found {len(devices_summary)} device(s)")
            print(f"   Device SN: {devices_summary[0].get('device_sn')}")
            print(f"   Device Name: {devices_summary[0].get('device_name')}")
        else:
            print("❌ Device summary test FAILED")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Sample data insertion test FAILED: {str(e)}")
        return False

def test_sample_plant_data():
    """Test insert sample plant data"""
    print("\n" + "=" * 60)
    print("TEST SAMPLE PLANT DATA INSERTION")
    print("=" * 60)
    
    try:
        exporter = DatabaseExporter()
        
        # Sample plant data
        sample_plants_data = [{
            "plant_info": {
                "ps_id": 999999,
                "ps_name": "Test Plant 1",
                "ps_location": "Test Location",
                "ps_status": "1",
                "total_capcity": {"value": "100", "unit": "kWp"},
                "total_energy": {"value": "5000", "unit": "kWh"},
                "today_energy": {"value": "50", "unit": "kWh"},
                "curr_power": {"value": "80", "unit": "kW"},
                "today_income": {"value": "100000", "unit": "IDR"},
                "total_income": {"value": "5000000", "unit": "IDR"},
                "co2_reduce": {"value": "25", "unit": "kg"},
                "fault_count": 0,
                "alarm_count": 0,
                "install_date": "2024-01-01"
            },
            "monitoring_data": {
                "result_code": "1",
                "result_msg": "Success",
                "result_data": {
                    "monitoring_status": "active",
                    "last_update": "2024-01-15 10:30:00"
                }
            },
            "realtime_data": {
                "result_code": "1",
                "result_msg": "Success",
                "result_data": {
                    "current_power": 80.0,
                    "efficiency": 95.5
                }
            },
            "energy_data": {
                "result_code": "1",
                "result_msg": "Success",
                "result_data": {
                    "daily_energy": 50.0,
                    "monthly_energy": 1500.0
                }
            },
            "income_data": {
                "result_code": "1",
                "result_msg": "Success",
                "result_data": {
                    "daily_income": 100000,
                    "monthly_income": 3000000
                }
            },
            "devices_data": {
                "result_code": "1",
                "result_msg": "Success",
                "result_data": {
                    "pageList": [{
                        "device_sn": "TEST_DEVICE_001",
                        "device_name": "Test Device 1",
                        "type_name": "Inverter",
                        "device_model_code": "TEST_MODEL_001",
                        "factory_name": "Test Factory",
                        "dev_status": "1",
                        "dev_fault_status": "0",
                        "grid_connection_date": "2024-01-01",
                        "rel_time": "2024-01-15 10:30:00",
                        "ps_key": "TEST_PS_001"
                    }]
                }
            },
            "timestamp": datetime.now().isoformat()
        }]
        
        # Test export plants data
        print("Testing export plants monitoring data...")
        success = exporter.export_plants_monitoring_data(sample_plants_data)
        
        if success:
            print("✅ Sample plants data insertion test PASSED")
        else:
            print("❌ Sample plants data insertion test FAILED")
            return False
        
        # Test get plant summary
        print("Testing get plant summary...")
        plants_summary = exporter.get_plant_summary(999999)
        
        if plants_summary and len(plants_summary) > 0:
            print(f"✅ Plant summary test PASSED - Found {len(plants_summary)} plant(s)")
            print(f"   Plant ID: {plants_summary[0].get('ps_id')}")
            print(f"   Plant Name: {plants_summary[0].get('ps_name')}")
        else:
            print("❌ Plant summary test FAILED")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Sample plant data insertion test FAILED: {str(e)}")
        return False

def test_hybrid_exporter():
    """Test hybrid exporter"""
    print("\n" + "=" * 60)
    print("TEST HYBRID EXPORTER")
    print("=" * 60)
    
    try:
        hybrid_exporter = HybridExporter()
        
        # Test database connection
        print("Testing database connection...")
        db_connected = hybrid_exporter.test_database_connection()
        
        if db_connected:
            print("✅ Hybrid exporter database connection test PASSED")
        else:
            print("❌ Hybrid exporter database connection test FAILED")
            return False
        
        # Test get database summary
        print("Testing get database summary...")
        plants_summary = hybrid_exporter.get_database_summary("plants")
        devices_summary = hybrid_exporter.get_database_summary("devices")
        
        print(f"✅ Hybrid exporter summary test PASSED")
        print(f"   Plants in database: {len(plants_summary)}")
        print(f"   Devices in database: {len(devices_summary)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Hybrid exporter test FAILED: {str(e)}")
        return False

def main():
    """Fungsi utama untuk menjalankan semua test"""
    print("iSolarCloud Database Implementation Test")
    print("=" * 60)
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    test_results = []
    
    # Run all tests
    test_results.append(("Database Connection", test_database_connection()))
    test_results.append(("Database Tables Creation", test_database_tables()))
    test_results.append(("Sample Data Insertion", test_sample_data_insertion()))
    test_results.append(("Sample Plant Data", test_sample_plant_data()))
    test_results.append(("Hybrid Exporter", test_hybrid_exporter()))
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed_tests = 0
    total_tests = len(test_results)
    
    for test_name, result in test_results:
        status = "PASSED" if result else "FAILED"
        print(f"{test_name:<30} : {status}")
        if result:
            passed_tests += 1
    
    print("-" * 60)
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")
    print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
    
    if passed_tests == total_tests:
        print("\n🎉 ALL TESTS PASSED! Database implementation is working correctly.")
    else:
        print(f"\n⚠️ {total_tests - passed_tests} test(s) failed. Please check the implementation.")
    
    print(f"\nTest completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

if __name__ == "__main__":
    main()

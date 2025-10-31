"""
Test aplikasi utama dengan database MySQL
"""
from hybrid_exporter import HybridExporter

def test_app():
    print("Testing iSolarCloud API dengan Database MySQL")
    print("=" * 60)
    
    try:
        # Test hybrid exporter
        print("1. Testing Hybrid Exporter...")
        hybrid_exporter = HybridExporter()
        
        print("2. Testing database connection...")
        if hybrid_exporter.test_database_connection():
            print("✅ Database connection successful")
        else:
            print("❌ Database connection failed")
            return
        
        print("3. Testing get database summary...")
        plants_summary = hybrid_exporter.get_database_summary("plants")
        devices_summary = hybrid_exporter.get_database_summary("devices")
        
        print(f"✅ Database summary test successful")
        print(f"   Plants in database: {len(plants_summary)}")
        print(f"   Devices in database: {len(devices_summary)}")
        
        print("\n🎉 All tests passed! Aplikasi siap digunakan.")
        print("\nUntuk menjalankan aplikasi utama:")
        print("python main.py")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    test_app()

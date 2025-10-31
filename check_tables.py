"""
Cek tabel iSolarCloud yang sudah dibuat
"""
from database_models import DatabaseManager
from sqlalchemy import text

def check_tables():
    print("Checking iSolarCloud tables...")
    
    try:
        db = DatabaseManager()
        session = db.get_session()
        
        # Cek tabel dengan prefix isolar_
        result = session.execute(text("SHOW TABLES LIKE 'isolar_%'"))
        tables = [row[0] for row in result]
        
        print(f"\n✅ Found {len(tables)} iSolarCloud tables:")
        for table in tables:
            print(f"  - {table}")
        
        # Cek struktur tabel utama
        print(f"\n📋 Table structures:")
        
        # Cek isolar_plants
        result = session.execute(text("DESCRIBE isolar_plants"))
        print(f"\nisolar_plants:")
        for row in result:
            print(f"  {row[0]} - {row[1]} - {row[2]}")
        
        # Cek isolar_devices
        result = session.execute(text("DESCRIBE isolar_devices"))
        print(f"\nisolar_devices:")
        for row in result:
            print(f"  {row[0]} - {row[1]} - {row[2]}")
        
        session.close()
        print(f"\n🎉 Database setup completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    check_tables()

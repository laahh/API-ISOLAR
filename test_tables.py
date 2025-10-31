"""
Test pembuatan tabel MySQL
"""
from database_models import DatabaseManager

def test_create_tables():
    print("Testing MySQL table creation...")
    
    try:
        db_manager = DatabaseManager()
        
        print("1. Testing connection...")
        if db_manager.test_connection():
            print("2. Creating tables...")
            db_manager.create_tables()
            print("✅ All tables created successfully!")
        else:
            print("❌ Connection failed!")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    test_create_tables()

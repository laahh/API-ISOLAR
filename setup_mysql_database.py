"""
Script untuk setup database MySQL
"""
import os
from database_models import DatabaseManager
from config import DatabaseConfig

def setup_mysql_database():
    """Setup database MySQL"""
    print("=" * 60)
    print("SETUP MYSQL DATABASE")
    print("=" * 60)
    
    print("Konfigurasi Database:")
    print(f"Host: {DatabaseConfig.DB_HOST}")
    print(f"Port: {DatabaseConfig.DB_PORT}")
    print(f"Database: {DatabaseConfig.DB_NAME}")
    print(f"User: {DatabaseConfig.DB_USER}")
    print(f"Password: {'*' * len(DatabaseConfig.DB_PASSWORD) if DatabaseConfig.DB_PASSWORD else '(kosong)'}")
    print()
    
    # Test koneksi ke MySQL server
    print("1. Testing koneksi ke MySQL server...")
    try:
        db_manager = DatabaseManager()
        
        # Coba buat database jika belum ada
        print("2. Membuat database jika belum ada...")
        db_manager.create_database_if_not_exists()
        
        # Test koneksi ke database
        print("3. Testing koneksi ke database...")
        if db_manager.test_connection():
            print("4. Membuat tabel database...")
            db_manager.create_tables()
            print("\n✅ Setup database MySQL berhasil!")
            return True
        else:
            print("\n❌ Setup database MySQL gagal!")
            return False
            
    except Exception as e:
        print(f"\n❌ Error setup database: {str(e)}")
        print("\nPastikan:")
        print("1. MySQL server sudah running")
        print("2. User dan password sudah benar")
        print("3. User memiliki permission untuk membuat database")
        return False

def show_database_info():
    """Menampilkan informasi database"""
    print("\n" + "=" * 60)
    print("INFORMASI DATABASE")
    print("=" * 60)
    
    print("Untuk menggunakan database MySQL, pastikan:")
    print("1. MySQL server sudah terinstall dan running")
    print("2. Buat database dengan nama: isolarcloud_db")
    print("3. Set user dan password di file .env atau ubah di config.py")
    print()
    print("Contoh perintah MySQL:")
    print("CREATE DATABASE isolarcloud_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
    print("CREATE USER 'isolarcloud_user'@'localhost' IDENTIFIED BY 'password';")
    print("GRANT ALL PRIVILEGES ON isolarcloud_db.* TO 'isolarcloud_user'@'localhost';")
    print("FLUSH PRIVILEGES;")
    print()
    print("Atau gunakan root user dengan password yang sesuai")

if __name__ == "__main__":
    print("iSolarCloud MySQL Database Setup")
    
    choice = input("\nPilih opsi:\n1. Setup database\n2. Lihat informasi database\n3. Test koneksi saja\n\nMasukkan pilihan (1-3): ").strip()
    
    if choice == "1":
        setup_mysql_database()
    elif choice == "2":
        show_database_info()
    elif choice == "3":
        print("\nTesting koneksi database...")
        db_manager = DatabaseManager()
        db_manager.test_connection()
    else:
        print("Pilihan tidak valid")

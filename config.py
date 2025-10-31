"""
Konfigurasi untuk API iSolarCloud dan Database
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ISolarCloudConfig:
    """Konfigurasi untuk API iSolarCloud"""
    
    # Base URL API yang benar
    BASE_URL = "https://gateway.isolarcloud.com.hk/openapi"
    
    # Kredensial API
    APP_KEY = "0697F927AC6DD0876443371CD62FCBAC"
    SECRET_KEY = "x4uk2zsjspi7qw7283c0hcksnyi8mqsz"
    TOKEN = "625712_0c613a6e5c6b4883b3c89f82a14f6b10"  # Token dari Postman
    PS_ID = 1628944  # Plant/Station ID dari Postman
    RSA_PUBLIC_KEY = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCH0Pjj8Gaid7RVkDlySeG1i0iTcL0-hpwlPxUMdZwLH2ilWeu3NojMkRqLc6eMMId9eFFIOPAypVYwplLJ3kM0UJThIc72tv10vjC4LU_3zFwDG4t1nBgt1DkJd3bojsp-SyhaXlTkdAnaYPSc-l7IqW_nzEfh3HLB3CNoO_c3xwIDAQAB"
    
    # Headers untuk request sesuai Postman
    HEADERS = {
        'Content-Type': 'application/json',
        'x-access-key': SECRET_KEY,  # Tanpa slash di akhir
        'User-Agent': 'iSolarCloud-API-Client/1.0',
        'Accept': 'application/json'
    }
    
    # Kredensial login (opsional, untuk auto-login dan auto-refresh token)
    USER_ACCOUNT = os.getenv('ISOLAR_USER_ACCOUNT', 'anang.sutisna@pt-pas-id.com')
    USER_PASSWORD = os.getenv('ISOLAR_USER_PASSWORD', 'SG_pas2025')
    
    # Timeout untuk request (dalam detik)
    REQUEST_TIMEOUT = 30
    
    # Output file
    OUTPUT_FILE = "isolarcloud_data.xlsx"

class DatabaseConfig:
    """Konfigurasi untuk Database MySQL"""
    
    # Konfigurasi MySQL Database
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = int(os.getenv('DB_PORT', 3306))
    DB_NAME = os.getenv('DB_NAME', 'pas')
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'Zxcdsaqwe321:;')
    
    # URL koneksi database
    DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"
    
    # Konfigurasi pool koneksi
    POOL_SIZE = 10
    MAX_OVERFLOW = 20
    POOL_TIMEOUT = 30
    POOL_RECYCLE = 3600

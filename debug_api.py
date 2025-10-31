"""
Script untuk debug API iSolarCloud dan mencari endpoint yang benar
"""
import requests
import json
from config import ISolarCloudConfig

def test_endpoints():
    """Test berbagai endpoint dan metode autentikasi"""
    print("=" * 60)
    print("DEBUG API iSolarCloud - Mencari Endpoint yang Benar")
    print("=" * 60)
    
    base_url = ISolarCloudConfig.BASE_URL
    app_key = ISolarCloudConfig.APP_KEY
    secret_key = ISolarCloudConfig.SECRET_KEY
    
    # Daftar endpoint yang akan dicoba
    endpoints_to_test = [
        "/v2/station/list",
        "/api/v2/station/list",
        "/station/list", 
        "/v1/station/list",
        "/api/station/list",
        "/v2/stations",
        "/api/v2/stations",
        "/stations",
        "/v1/stations",
        "/api/stations",
        "/v2/station",
        "/api/v2/station",
        "/station",
        "/v1/station",
        "/api/station"
    ]
    
    # Daftar metode autentikasi yang akan dicoba
    auth_methods = [
        # Method 1: Headers dengan Appkey dan Secretkey
        {
            "name": "Headers Appkey + Secretkey",
            "headers": {
                'Content-Type': 'application/json',
                'Appkey': app_key,
                'Secretkey': secret_key,
                'User-Agent': 'iSolarCloud-API-Client/1.0'
            }
        },
        # Method 2: Headers dengan App-Key dan Secret-Key
        {
            "name": "Headers App-Key + Secret-Key", 
            "headers": {
                'Content-Type': 'application/json',
                'App-Key': app_key,
                'Secret-Key': secret_key,
                'User-Agent': 'iSolarCloud-API-Client/1.0'
            }
        },
        # Method 3: Headers dengan Authorization Bearer
        {
            "name": "Headers Authorization Bearer",
            "headers": {
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {app_key}',
                'User-Agent': 'iSolarCloud-API-Client/1.0'
            }
        },
        # Method 4: Query parameters
        {
            "name": "Query Parameters",
            "headers": {
                'Content-Type': 'application/json',
                'User-Agent': 'iSolarCloud-API-Client/1.0'
            },
            "params": {
                'appkey': app_key,
                'secretkey': secret_key
            }
        },
        # Method 5: Basic Auth
        {
            "name": "Basic Auth",
            "headers": {
                'Content-Type': 'application/json',
                'User-Agent': 'iSolarCloud-API-Client/1.0'
            },
            "auth": (app_key, secret_key)
        }
    ]
    
    successful_combinations = []
    
    for endpoint in endpoints_to_test:
        print(f"\n🔍 Testing endpoint: {endpoint}")
        print("-" * 50)
        
        for method in auth_methods:
            url = f"{base_url}{endpoint}"
            
            try:
                print(f"  Testing {method['name']}...", end=" ")
                
                # Prepare request parameters
                request_params = {
                    'url': url,
                    'headers': method['headers'],
                    'timeout': 10
                }
                
                # Add params if exists
                if 'params' in method:
                    request_params['params'] = method['params']
                
                # Add auth if exists
                if 'auth' in method:
                    request_params['auth'] = method['auth']
                
                response = requests.get(**request_params)
                
                print(f"Status: {response.status_code}")
                
                if response.status_code == 200:
                    print(f"  ✅ SUCCESS! Endpoint: {endpoint}")
                    print(f"  ✅ Method: {method['name']}")
                    print(f"  ✅ Response: {response.text[:200]}...")
                    
                    successful_combinations.append({
                        'endpoint': endpoint,
                        'method': method['name'],
                        'response': response.text
                    })
                    
                elif response.status_code == 401:
                    print(f"  ⚠️  Unauthorized - Wrong credentials or method")
                elif response.status_code == 403:
                    print(f"  ⚠️  Forbidden - Access denied")
                elif response.status_code == 404:
                    print(f"  ❌ Not Found")
                else:
                    print(f"  ❌ Error {response.status_code}: {response.text[:100]}")
                    
            except requests.exceptions.RequestException as e:
                print(f"  ❌ Request Error: {str(e)[:50]}")
    
    print("\n" + "=" * 60)
    print("RINGKASAN HASIL")
    print("=" * 60)
    
    if successful_combinations:
        print(f"✅ Ditemukan {len(successful_combinations)} kombinasi yang berhasil:")
        for i, combo in enumerate(successful_combinations, 1):
            print(f"{i}. Endpoint: {combo['endpoint']}")
            print(f"   Method: {combo['method']}")
            print(f"   Response: {combo['response'][:100]}...")
            print()
    else:
        print("❌ Tidak ada kombinasi yang berhasil")
        print("\nKemungkinan penyebab:")
        print("1. Endpoint API berubah atau tidak tersedia")
        print("2. Metode autentikasi tidak sesuai")
        print("3. Kredensial API tidak valid")
        print("4. Server API sedang maintenance")
        print("5. Perlu registrasi atau aktivasi akun terlebih dahulu")
    
    print("=" * 60)

def test_base_connection():
    """Test koneksi dasar ke server"""
    print("🔍 Testing koneksi dasar ke server...")
    
    try:
        response = requests.get(ISolarCloudConfig.BASE_URL, timeout=10)
        print(f"✅ Server dapat diakses. Status: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Tidak dapat mengakses server: {str(e)}")

if __name__ == "__main__":
    test_base_connection()
    print()
    test_endpoints()

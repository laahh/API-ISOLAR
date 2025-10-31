"""
Script untuk mengeksplorasi API iSolarCloud dan mencari endpoint yang benar
"""
import requests
import json
from urllib.parse import urljoin

def explore_api_documentation():
    """Mengeksplorasi dokumentasi API"""
    print("=" * 60)
    print("EKSPLORASI API iSolarCloud")
    print("=" * 60)
    
    # URL dokumentasi yang diberikan user
    doc_url = "https://developer-api.isolarcloud.com/#/document/md?id=12779&project_id=1&version=V2"
    base_url = "https://developer-api.isolarcloud.com"
    
    print(f"🔍 Mengeksplorasi dokumentasi: {doc_url}")
    
    try:
        # Coba akses dokumentasi
        response = requests.get(doc_url, timeout=10)
        print(f"Status dokumentasi: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ Dokumentasi dapat diakses")
            # Cari petunjuk tentang endpoint di dalam HTML
            content = response.text.lower()
            if "api" in content:
                print("📄 Dokumentasi mengandung referensi API")
            if "endpoint" in content:
                print("📄 Dokumentasi mengandung referensi endpoint")
        else:
            print(f"❌ Dokumentasi tidak dapat diakses: {response.status_code}")
    
    except Exception as e:
        print(f"❌ Error mengakses dokumentasi: {str(e)}")
    
    print("\n" + "=" * 60)
    print("MENCARI ENDPOINT YANG MUNGKIN")
    print("=" * 60)
    
    # Daftar endpoint yang mungkin berdasarkan pola umum API
    possible_endpoints = [
        # Pola umum API
        "/api",
        "/v1",
        "/v2", 
        "/v3",
        "/api/v1",
        "/api/v2",
        "/api/v3",
        
        # Endpoint untuk mendapatkan info API
        "/api/info",
        "/api/status",
        "/api/health",
        "/v1/info",
        "/v2/info",
        
        # Endpoint untuk autentikasi
        "/api/auth",
        "/api/login",
        "/api/token",
        "/v1/auth",
        "/v2/auth",
        
        # Endpoint untuk stasiun (berbagai variasi)
        "/api/station",
        "/api/stations", 
        "/api/plant",
        "/api/plants",
        "/api/site",
        "/api/sites",
        "/v1/station",
        "/v2/station",
        "/v1/stations",
        "/v2/stations",
        
        # Endpoint untuk data
        "/api/data",
        "/api/realtime",
        "/api/energy",
        "/v1/data",
        "/v2/data",
        
        # Endpoint untuk dokumentasi
        "/api/docs",
        "/api/documentation",
        "/swagger",
        "/swagger.json",
        "/openapi.json"
    ]
    
    working_endpoints = []
    
    for endpoint in possible_endpoints:
        url = urljoin(base_url, endpoint)
        print(f"🔍 Testing: {endpoint}")
        
        try:
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                print(f"  ✅ SUCCESS! Status: {response.status_code}")
                working_endpoints.append({
                    'endpoint': endpoint,
                    'url': url,
                    'status': response.status_code,
                    'content_type': response.headers.get('content-type', ''),
                    'content_preview': response.text[:200]
                })
            elif response.status_code == 401:
                print(f"  ⚠️  Unauthorized (401) - Endpoint ada tapi perlu auth")
                working_endpoints.append({
                    'endpoint': endpoint,
                    'url': url,
                    'status': response.status_code,
                    'note': 'Endpoint exists but requires authentication'
                })
            elif response.status_code == 403:
                print(f"  ⚠️  Forbidden (403) - Endpoint ada tapi akses ditolak")
                working_endpoints.append({
                    'endpoint': endpoint,
                    'url': url,
                    'status': response.status_code,
                    'note': 'Endpoint exists but access forbidden'
                })
            elif response.status_code == 405:
                print(f"  ⚠️  Method Not Allowed (405) - Endpoint ada tapi method salah")
                working_endpoints.append({
                    'endpoint': endpoint,
                    'url': url,
                    'status': response.status_code,
                    'note': 'Endpoint exists but wrong HTTP method'
                })
            else:
                print(f"  ❌ Status: {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            print(f"  ❌ Error: {str(e)[:50]}")
    
    print("\n" + "=" * 60)
    print("HASIL EKSPLORASI")
    print("=" * 60)
    
    if working_endpoints:
        print(f"✅ Ditemukan {len(working_endpoints)} endpoint yang merespons:")
        for i, endpoint_info in enumerate(working_endpoints, 1):
            print(f"\n{i}. Endpoint: {endpoint_info['endpoint']}")
            print(f"   URL: {endpoint_info['url']}")
            print(f"   Status: {endpoint_info['status']}")
            if 'note' in endpoint_info:
                print(f"   Note: {endpoint_info['note']}")
            if 'content_type' in endpoint_info:
                print(f"   Content-Type: {endpoint_info['content_type']}")
            if 'content_preview' in endpoint_info:
                print(f"   Content Preview: {endpoint_info['content_preview'][:100]}...")
    else:
        print("❌ Tidak ada endpoint yang merespons")
        print("\nKemungkinan penyebab:")
        print("1. Base URL salah")
        print("2. API tidak tersedia untuk umum")
        print("3. Perlu registrasi khusus")
        print("4. API menggunakan protokol berbeda (WebSocket, dll)")
        print("5. API hanya tersedia untuk partner tertentu")
    
    return working_endpoints

def test_alternative_base_urls():
    """Test base URL alternatif"""
    print("\n" + "=" * 60)
    print("TEST BASE URL ALTERNATIF")
    print("=" * 60)
    
    alternative_urls = [
        "https://api.isolarcloud.com",
        "https://openapi.isolarcloud.com", 
        "https://restapi.isolarcloud.com",
        "https://isolarcloud.com/api",
        "https://www.isolarcloud.com/api",
        "https://developer.isolarcloud.com",
        "https://open.isolarcloud.com"
    ]
    
    working_urls = []
    
    for base_url in alternative_urls:
        print(f"🔍 Testing base URL: {base_url}")
        
        try:
            response = requests.get(base_url, timeout=5)
            print(f"  Status: {response.status_code}")
            
            if response.status_code in [200, 401, 403, 405]:
                working_urls.append({
                    'url': base_url,
                    'status': response.status_code
                })
                print(f"  ✅ URL merespons")
            else:
                print(f"  ❌ URL tidak merespons")
                
        except Exception as e:
            print(f"  ❌ Error: {str(e)[:50]}")
    
    if working_urls:
        print(f"\n✅ Ditemukan {len(working_urls)} base URL alternatif:")
        for url_info in working_urls:
            print(f"  - {url_info['url']} (Status: {url_info['status']})")
    
    return working_urls

if __name__ == "__main__":
    working_endpoints = explore_api_documentation()
    working_urls = test_alternative_base_urls()
    
    print("\n" + "=" * 60)
    print("REKOMENDASI")
    print("=" * 60)
    
    if working_endpoints or working_urls:
        print("✅ Ada beberapa endpoint/URL yang merespons")
        print("💡 Coba gunakan endpoint yang memberikan status 401/403")
        print("   (menunjukkan endpoint ada tapi perlu autentikasi)")
    else:
        print("❌ Tidak ada endpoint yang ditemukan")
        print("💡 Kemungkinan perlu:")
        print("   1. Registrasi akun developer")
        print("   2. Aktivasi API key")
        print("   3. Kontak support iSolarCloud")
        print("   4. Gunakan SDK resmi jika tersedia")

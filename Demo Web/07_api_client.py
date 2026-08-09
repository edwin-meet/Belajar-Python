# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
API CLIENT - Testing REST API dengan Python
============================================
Demo cara berinteraksi dengan REST API menggunakan requests library.
Jalankan: python 07_api_client.py
"""

# ============================================
# INSTALASI (jika belum): pip install requests
# ============================================

try:
    import requests
except ImportError:
    print("Library 'requests' belum terinstall.")
    print("Install dengan: pip install requests")
    sys.exit(1)


# ============================================
# 1. API CLIENT CLASS (Reusable)
# ============================================

class APIClient:
    """Client untuk berinteraksi dengan REST API"""

    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({'Content-Type': 'application/json'})

    def get(self, endpoint, params=None):
        """GET request - mengambil data"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.get(url, params=params)
        return self._handle_response(response)

    def post(self, endpoint, data):
        """POST request - membuat data baru"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.post(url, json=data)
        return self._handle_response(response)

    def put(self, endpoint, data):
        """PUT request - update seluruh data"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.put(url, json=data)
        return self._handle_response(response)

    def patch(self, endpoint, data):
        """PATCH request - update sebagian data"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.patch(url, json=data)
        return self._handle_response(response)

    def delete(self, endpoint):
        """DELETE request - menghapus data"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.delete(url)
        return self._handle_response(response)

    def _handle_response(self, response):
        """Handle response dan error"""
        if response.status_code == 200:
            return {"success": True, "data": response.json(), "status": 200}
        elif response.status_code == 201:
            return {"success": True, "data": response.json(), "status": 201}
        else:
            try:
                data = response.json()
                return {"success": False, "data": data, "status": response.status_code}
            except:
                return {"success": False, "data": f"Error {response.status_code}", "status": response.status_code}


# ============================================
# 2. DEMO: Public API (Tanpa Auth)
# ============================================

def demo_public_api():
    """Demo menggunakan public API gratis"""
    print("=" * 50)
    print("   [DEMO 1] Public REST API")
    print("=" * 50)

    # JSONPlaceholder - Fake REST API untuk testing
    client = APIClient("https://jsonplaceholder.typicode.com")

    # GET semua posts (ambil 3 saja)
    print("\n[GET] Mengambil posts...")
    result = client.get("/posts", params={"_limit": 3})
    if result["success"]:
        for post in result["data"]:
            print(f"  #{post['id']} - {post['title'][:50]}...")

    # GET satu post
    print("\n[GET] Detail post ID=1:")
    result = client.get("/posts/1")
    if result["success"]:
        post = result["data"]
        print(f"  Judul: {post['title']}")
        print(f"  Body:  {post['body'][:80]}...")

    # POST (buat data baru - akan disimpan sementara)
    print("\n[POST] Membuat post baru:")
    new_post = {
        "title": "Hello dari Python!",
        "body": "Ini adalah post yang dibuat menggunakan APIClient class.",
        "userId": 1
    }
    result = client.post("/posts", new_post)
    if result["success"]:
        print(f"  Berhasil! ID baru: {result['data']['id']}")

    # PUT (update seluruh data)
    print("\n[PUT] Update post ID=1:")
    updated = {"id": 1, "title": "Judul Baru!", "body": "Body yang sudah diupdate.", "userId": 1}
    result = client.put("/posts/1", updated)
    if result["success"]:
        print(f"  Berhasil! Status: {result['status']}")

    # DELETE (hapus data)
    print("\n[DELETE] Hapus post ID=1:")
    result = client.delete("/posts/1")
    if result["success"]:
        print(f"  Berhasil dihapus! Status: {result['status']}")


# ============================================
# 3. DEMO: Fetch Data dari API Eksternal
# ============================================

def demo_external_api():
    """Demo mengambil data dari berbagai public API"""
    print("\n" + "=" * 50)
    print("   [DEMO 2] External APIs")
    print("=" * 50)

    # Random User API - ambil user random
    print("\n[Random User API]")
    try:
        response = requests.get("https://randomuser.me/api/")
        data = response.json()
        user = data['results'][0]
        name = f"{user['name']['title']} {user['name']['first']} {user['name']['last']}"
        print(f"  Nama:   {name}")
        print(f"  Email:  {user['email']}")
        print(f"  Kota:   {user['location']['city']}, {user['location']['country']}")
    except Exception as e:
        print(f"  Error: {e}")

    # Quotes API - ambil quote random
    print("\n[Quotes API]")
    try:
        response = requests.get("https://api.quotable.io/random")
        data = response.json()
        print(f"  \"{data['content']}\"")
        print(f"  — {data['author']}")
    except Exception as e:
        print(f"  Error: {e}")

    # IP Info API - info IP Anda
    print("\n[IP Info]")
    try:
        response = requests.get("https://ipapi.co/json/")
        data = response.json()
        print(f"  IP:     {data['ip']}")
        print(f"  Kota:   {data['city']}, {data['region']}")
        print(f"  Negara: {data['country_name']}")
    except Exception as e:
        print(f"  Error: {e}")


# ============================================
# 4. DEMO: Error Handling & Timeout
# ============================================

def demo_error_handling():
    """Demo handling error dan timeout"""
    print("\n" + "=" * 50)
    print("   [DEMO 3] Error Handling")
    print("=" * 50)

    # Test dengan timeout
    print("\n[Timeout Handling]")
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=2)
        print(f"  OK! Status: {response.status_code}")
    except requests.exceptions.Timeout:
        print("  Timeout! Server terlalu lama merespons.")
    except requests.exceptions.ConnectionError:
        print("  Connection Error! Periksa koneksi internet Anda.")

    # Test dengan status code
    print("\n[Status Code Handling]")
    response = requests.get("https://jsonplaceholder.typicode.com/posts/999")
    if response.status_code == 200:
        print("  Data ditemukan!")
    elif response.status_code == 404:
        print("  Data tidak ditemukan (404)")
    else:
        print(f"  Status lain: {response.status_code}")

    # Test dengan header custom
    print("\n[Custom Headers]")
    headers = {"Accept": "application/json", "User-Agent": "PythonClient/1.0"}
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1", headers=headers)
    print(f"  Response headers: {dict(response.headers)[:3]}")


# ============================================
# 5. DEMO: Upload File via API
# ============================================

def demo_file_upload():
    """Demo upload file ke API"""
    print("\n" + "=" * 50)
    print("   [DEMO 4] File Upload")
    print("=" * 50)

    # Menggunakan PostImage untuk upload gambar (gratis, tanpa auth)
    print("\n[Upload Gambar]")
    try:
        # Download gambar sample dulu
        img_url = "https://picsum.photos/200/300"
        response = requests.get(img_url)

        # Upload ke PostImage API
        upload_response = requests.post(
            "https://api.postimages.org/api/v1/upload",
            files={"imageUpload": ("random.jpg", response.content, "image/jpeg")}
        )
        data = upload_response.json()
        if data.get("success"):
            print(f"  Upload berhasil!")
            print(f"  URL: {data['image']['display_url']}")
    except Exception as e:
        print(f"  Error: {e}")


# ============================================
# 6. DEMO: Parallel Requests (Async-like)
# ============================================

def demo_parallel_requests():
    """Demo multiple requests secara paralel"""
    import concurrent.futures

    print("\n" + "=" * 50)
    print("   [DEMO 5] Parallel Requests")
    print("=" * 50)

    urls = [
        ("https://jsonplaceholder.typicode.com/posts/1", "Post 1"),
        ("https://jsonplaceholder.typicode.com/posts/2", "Post 2"),
        ("https://jsonplaceholder.typicode.com/posts/3", "Post 3"),
        ("https://jsonplaceholder.typicode.com/users/1", "User 1"),
    ]

    def fetch_url(url_info):
        url, name = url_info
        response = requests.get(url)
        return name, response.json().get('title', response.json().get('name', 'N/A'))

    print("\nMengambil data secara paralel:")
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(fetch_url, urls))

    for name, title in results:
        print(f"  {name}: {title[:50]}")


# ============================================
# HELPER: Tampilkan Info Library Requests
# ============================================

def show_requests_info():
    """Menampilkan info tentang library requests"""
    print("\n" + "=" * 50)
    print("   INFO: Library 'requests'")
    print("=" * 50)
    print("""
Library 'requests' adalah cara paling populer untuk HTTP di Python.

HTTP Methods yang tersedia:
  - requests.get(url)          → GET (membaca data)
  - requests.post(url, json={})→ POST (membuat data)
  - requests.put(url, json={}) → PUT (update seluruhnya)
  - requests.patch(url,json={})→ PATCH (update sebagian)
  - requests.delete(url)       → DELETE (hapus data)

Parameter yang sering digunakan:
  - params={}     → Query parameters (?key=value)
  - headers={}    → Custom HTTP headers
  - json={}       → Body dalam format JSON
  - data={}       → Body dalam format form-data
  - files={}      → Upload file
  - timeout=5     → Timeout dalam detik
  - auth=('u','p')→ Basic authentication

Response object:
  - response.status_code  → HTTP status (200, 404, dll)
  - response.json()       → Parse body sebagai JSON
  - response.text         → Body sebagai string
  - response.headers      → Response headers
""")


# ============================================
# JALANKAN SEMUA DEMO
# ============================================

if __name__ == '__main__':
    print("=" * 50)
    print("   API CLIENT - REST API Testing")
    print("=" * 50)
    print("\n⚠️  Demo ini membutuhkan koneksi internet!")
    print("   (menggunakan public API gratis)\n")

    show_requests_info()

    try:
        demo_public_api()
        demo_external_api()
        demo_error_handling()
        # demo_file_upload()       # Uncomment untuk test upload file
        demo_parallel_requests()
    except KeyboardInterrupt:
        print("\n\nDihentikan oleh user.")
    except Exception as e:
        print(f"\nError: {e}")

    print("\n" + "=" * 50)
    print("   Demo selesai!")
    print("=" * 50)

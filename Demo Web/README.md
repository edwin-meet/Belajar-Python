# 🌐 Demo Web - Contoh Program Web & Database

## File yang Tersedia

### Panduan
| File | Topik |
|------|-------|
| [PANDUAN-WEB.md](PANDUAN-WEB.md) | Panduan lengkap web development (backend, frontend, API, SQL/database) |

### Contoh Program
| File | Topik | Cara Jalankan | Port | Login Demo |
|------|-------|---------------|------|------------|
| [01_web_server_flask.py](01_web_server_flask.py) | Flask Web Server - routing, session, form handling | `python 01_web_server_flask.py` → buka browser | 5000 | - |
| [02_rest_api.py](02_rest_api.py) | REST API CRUD lengkap (Create/Read/Update/Delete) | `python 02_rest_api.py` → test dengan cURL/browser | 5001 | - |
| [03_database_sqlite.py](03_database_sqlite.py) | SQLite Database - SQL queries, JOIN, transaksi | `python 03_database_sqlite.py` | CLI | - |
| [04_backend_app.py](04_backend_app.py) | Backend App - Auth system, session, task manager + API | `python 04_backend_app.py` → buka browser | 5002 | `admin` / `admin123` |
| [06_fullstack_blog.py](06_fullstack_blog.py) | Full-Stack Blog - Flask + SQLite + REST API + templates | `python 06_fullstack_blog.py` → buka browser | 5003 | `admin` / `admin123` |

### Frontend & API Client
| File | Topik | Cara Buka |
|------|-------|-----------|
| [05_frontend.html](05_frontend.html) | HTML + CSS + JavaScript (Task Manager UI interaktif) | Buka langsung di browser |
| [07_api_client.py](07_api_client.py) | REST API client dengan library `requests` | `python 07_api_client.py` (butuh internet) |

---

## 🚀 Cara Menjalankan

### Prasyarat
```bash
pip install flask requests
```

### Langkah-langkah
1. Buka terminal di folder ini (`Demo Web/`)
2. Jalankan salah satu file Python:
   ```bash
   python 01_web_server_flask.py
   # atau
   python 04_backend_app.py
   # atau
   python 06_fullstack_blog.py
   ```
3. Buka browser di alamat yang ditampilkan (misal: `http://localhost:5002`)
4. Untuk frontend, buka `05_frontend.html` langsung di browser

---

## 📋 Topik yang Dicakup

- **Web Server**: Flask framework, routing, request/response
- **Backend**: Auth system (login/register/logout), session management
- **REST API**: GET/POST/PUT/PATCH/DELETE, JSON responses
- **Database SQL**: SQLite, CRUD operations, JOIN, GROUP BY, transaksi
- **Frontend**: HTML5, CSS3, JavaScript (DOM manipulation)

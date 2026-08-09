# 🌐 Panduan Web Development dengan Python (Bahasa Indonesia)

## Daftar Isi
1. [Pengenalan Web Development](#1-pengenalan-web-development)
2. [Cara Kerja Website](#2-cara-kerja-website)
3. [Web Server dengan Flask](#3-web-server-dengan-flask)
4. [Backend Development](#4-backend-development)
5. [REST API](#5-rest-api)
6. [Database & SQL](#6-database--sql)
7. [Frontend (HTML/CSS/JavaScript)](#7-frontend-htmlcssjavascript)
8. [Full-Stack Integration](#8-full-stack-integration)
9. [Deployment](#9-deployment)

---

## 1. Pengenalan Web Development

### Apa itu Web Development?

Web development adalah proses membuat dan memelihara website/web application yang berjalan di internet. Terdiri dari 3 bagian utama:

```
┌─────────────────────────────────────────────┐
│              WEB APPLICATION                 │
├──────────────┬──────────────┬───────────────┤
│   FRONTEND   │    BACKEND   │   DATABASE    │
│  (Client-Side)│  (Server-Side)│   (Storage)  │
│              │              │               │
│ HTML/CSS/JS  │ Python       │ SQLite/MySQL  │
│ React/Vue    │ Flask/Django │ PostgreSQL    │
│ UI/UX        │ API          │ MongoDB       │
└──────────────┴──────────────┴───────────────┘
```

### Frontend vs Backend

| Aspek | Frontend (Client-Side) | Backend (Server-Side) |
|-------|----------------------|---------------------|
| Bahasa | HTML, CSS, JavaScript | Python, Java, PHP, Node.js |
| Tempat Jalan | Browser pengguna | Server |
| Tugas | Tampilan & interaksi user | Logika bisnis, data, API |
| Contoh | Halaman login, dashboard | Autentikasi, CRUD data |

### Framework Python untuk Web

- **Flask** → Ringan, fleksibel (mulai dari sini)
- **Django** → Lengkap, "batteries included"
- **FastAPI** → Modern, cepat, async support

---

## 2. Cara Kerja Website

### Request-Response Cycle

```
Browser (Client)                    Server (Backend)              Database
     │                                    │                           │
     │──── HTTP GET /home ───────────────>│                           │
     │                                    │──── Query users ─────────>│
     │                                    │<── Data users ──────────│
     │<── HTML Page ──────────────────────│                           │
     │                                    │                           │
     │──── POST /login {user, pass} ─────>│                           │
     │                                    │──── Check credentials ──>│
     │                                    │<── User found ──────────│
     │<── JSON {token: "abc123"} ─────────│                           │
```

### HTTP Methods

| Method | Fungsi | Contoh |
|--------|--------|--------|
| GET | Mengambil data | `GET /users` → daftar user |
| POST | Membuat data baru | `POST /users` → tambah user |
| PUT | Update data (seluruhnya) | `PUT /users/1` → update user 1 |
| PATCH | Update sebagian data | `PATCH /users/1` → ubah nama saja |
| DELETE | Hapus data | `DELETE /users/1` → hapus user 1 |

### HTTP Status Codes

| Code | Arti | Kapan Digunakan |
|------|------|-----------------|
| 200 | OK | Request berhasil |
| 201 | Created | Data baru dibuat |
| 400 | Bad Request | Input salah |
| 401 | Unauthorized | Belum login |
| 403 | Forbidden | Tidak punya akses |
| 404 | Not Found | Halaman/data tidak ada |
| 500 | Server Error | Error di server |

---

## 3. Web Server dengan Flask

### Instalasi

```bash
pip install flask
```

### Web Server Sederhana

```python
from flask import Flask

app = Flask(__name__)

# Route: halaman utama
@app.route('/')
def home():
    return "<h1>Hello, World!</h1>"

# Route dengan parameter
@app.route('/hello/<nama>')
def hello(nama):
    return f"<h1>Halo, {nama}!</h1>"

if __name__ == '__main__':
    app.run(debug=True)  # debug=True untuk auto-reload saat kode berubah
```

### Routing Lanjutan

```python
from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# Route dengan method tertentu
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        return f"Login: {username}"
    return "<form>...</form>"

# Route dengan query parameter
@app.route('/search')
def search():
    q = request.args.get('q', '')  # ?q=python
    return f"Mencari: {q}"

# Return JSON (untuk API)
@app.route('/api/status')
def status():
    return jsonify({"status": "ok", "version": "1.0"})

# Redirect ke halaman lain
@app.route('/old-page')
def old_page():
    return redirect(url_for('home'))
```

---

## 4. Backend Development

### Struktur Proyek Backend

```
my_app/
├── app.py              # Entry point utama
├── config.py           # Konfigurasi aplikasi
├── models.py           # Model database
├── routes/             # Route handlers (controllers)
│   ├── __init__.py
│   ├── auth.py         # Login, register
│   └── api.py          # API endpoints
├── templates/          # HTML templates (Jinja2)
│   ├── base.html       # Template dasar
│   ├── index.html      # Halaman utama
│   └── login.html      # Halaman login
├── static/             # File statis (CSS, JS, images)
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
└── requirements.txt    # Dependencies
```

### Template Engine (Jinja2)

Flask menggunakan Jinja2 untuk rendering HTML:

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/users')
def users():
    user_list = [
        {"id": 1, "nama": "Budi", "role": "Admin"},
        {"id": 2, "nama": "Siti", "role": "User"}
    ]
    return render_template('users.html', users=user_list)
```

**templates/users.html:**
```html
<!DOCTYPE html>
<html>
<body>
    <h1>Daftar User</h1>
    {% for user in users %}
        <p>{{ user.nama }} - {{ user.role }}</p>
    {% endfor %}
</body>
</html>
```

### Session & Cookie (Autentikasi Sederhana)

```python
from flask import Flask, session, redirect, url_for, request

app = Flask(__name__)
app.secret_key = 'rahasia123'  # wajib untuk session

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    if username == 'admin' and password == 'secret':
        session['logged_in'] = True
        session['username'] = username
        return redirect(url_for('dashboard'))
    return "Login gagal!"

@app.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return f"Dashboard untuk {session['username']}"

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))
```

---

## 5. REST API

### Apa itu REST API?

REST (Representational State Transfer) adalah arsitektur untuk membangun web service yang:
- Menggunakan HTTP methods (GET, POST, PUT, DELETE)
- Berkomunikasi dengan format JSON
- Stateless (tidak menyimpan state di server)

### Membuat REST API dengan Flask

```python
from flask import Flask, request, jsonify

app = Flask(__name__)

# Data sementara (nanti diganti database)
users = [
    {"id": 1, "nama": "Budi", "email": "budi@mail.com"},
    {"id": 2, "nama": "Siti", "email": "siti@mail.com"}
]

# GET - Ambil semua user
@app.route('/api/users', methods=['GET'])
def get_users():
    return jsonify({"users": users, "count": len(users)})

# GET - Ambil satu user berdasarkan ID
@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if user is None:
        return jsonify({"error": "User tidak ditemukan"}), 404
    return jsonify(user)

# POST - Tambah user baru
@app.route('/api/users', methods=['POST'])
def create_user():
    data = request.get_json()
    new_user = {
        "id": len(users) + 1,
        "nama": data["nama"],
        "email": data["email"]
    }
    users.append(new_user)
    return jsonify(new_user), 201

# PUT - Update user (seluruhnya)
@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    for u in users:
        if u["id"] == user_id:
            u.update(data)
            return jsonify(u)
    return jsonify({"error": "User tidak ditemukan"}), 404

# DELETE - Hapus user
@app.route('/api/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users
    users = [u for u in users if u["id"] != user_id]
    return jsonify({"message": f"User {user_id} dihapus"})

if __name__ == '__main__':
    app.run(debug=True)
```

### Testing API dengan cURL

```bash
# GET semua user
curl http://localhost:5000/api/users

# POST tambah user
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{"nama": "Ahmad", "email": "ahmad@mail.com"}'

# DELETE hapus user
curl -X DELETE http://localhost:5000/api/users/1
```

---

## 6. Database & SQL

### Apa itu SQL?

SQL (Structured Query Language) adalah bahasa untuk berkomunikasi dengan database relasional.

### Tipe Database

| Tipe | Contoh | Karakteristik |
|------|--------|--------------|
| Relational (SQL) | SQLite, MySQL, PostgreSQL | Tabel, skema tetap, ACID |
| NoSQL | MongoDB, Redis | Fleksibel, dokumen/key-value |

> Untuk pemula, kita gunakan **SQLite** — tidak perlu install server, file-based.

### SQL Dasar

```sql
-- Membuat tabel
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert data
INSERT INTO users (nama, email, password)
VALUES ('Budi', 'budi@mail.com', 'hash123');

-- Select data (membaca)
SELECT * FROM users;                    -- semua kolom
SELECT nama, email FROM users;          -- kolom tertentu
SELECT * FROM users WHERE id = 1;       -- filter
SELECT * FROM users ORDER BY nama ASC;  -- sorting
SELECT COUNT(*) FROM users;             -- jumlah baris

-- Update data
UPDATE users SET nama = 'Budi Santoso' WHERE id = 1;

-- Delete data
DELETE FROM users WHERE id = 1;

-- Drop tabel (hapus seluruhnya)
DROP TABLE users;
```

### SQLite dengan Python

```python
import sqlite3

# Koneksi ke database (otomatis buat file jika belum ada)
conn = sqlite3.connect('app.db')
cursor = conn.cursor()

# Buat tabel
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
''')

# Insert data (gunakan parameter untuk mencegah SQL injection!)
cursor.execute(
    'INSERT INTO users (nama, email, password) VALUES (?, ?, ?)',
    ('Budi', 'budi@mail.com', 'password123')
)

# Query data
cursor.execute('SELECT * FROM users')
all_users = cursor.fetchall()  # ambil semua hasil

for user in all_users:
    print(f"ID: {user[0]}, Nama: {user[1]}, Email: {user[2]}")

# Simpan & tutup
conn.commit()
conn.close()
```

### ORM (Object-Relational Mapping) dengan SQLAlchemy

ORM memungkinkan kita berinteraksi dengan database menggunakan Python object, bukan SQL langsung.

```python
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
db = SQLAlchemy(app)

# Model (merepresentasikan tabel)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

# CRUD Operations
# CREATE
user_baru = User(nama="Budi", email="budi@mail.com", password="hash")
db.session.add(user_baru)
db.session.commit()

# READ
all_users = User.query.all()
one_user = User.query.get(1)
filtered = User.query.filter_by(nama="Budi").first()

# UPDATE
user = User.query.get(1)
user.nama = "Budi Santoso"
db.session.commit()

# DELETE
user = User.query.get(1)
db.session.delete(user)
db.session.commit()
```

---

## 7. Frontend (HTML/CSS/JavaScript)

### HTML - Struktur Halaman

```html
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Halaman Saya</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <!-- Header -->
    <header>
        <nav>
            <a href="/">Home</a>
            <a href="/about">About</a>
            <a href="/contact">Contact</a>
        </nav>
    </header>

    <!-- Konten Utama -->
    <main>
        <h1>Selamat Datang!</h1>
        <p>Ini adalah halaman utama.</p>

        <!-- Form -->
        <form action="/submit" method="POST">
            <label>Nama:</label>
            <input type="text" name="nama" required>

            <label>Email:</label>
            <input type="email" name="email" required>

            <button type="submit">Kirim</button>
        </form>

        <!-- Tabel -->
        <table>
            <tr><th>Nama</th><th>Email</th></tr>
            <tr><td>Budi</td><td>budi@mail.com</td></tr>
        </table>
    </main>

    <!-- Footer -->
    <footer>
        <p>&copy; 2024 MyApp</p>
    </footer>

    <script src="app.js"></script>
</body>
</html>
```

### CSS - Styling

```css
/* Reset dasar */
* { margin: 0; padding: 0; box-sizing: border-box; }

body {
    font-family: Arial, sans-serif;
    background-color: #f5f5f5;
    color: #333;
}

header nav a {
    display: inline-block;
    padding: 10px 20px;
    color: white;
    text-decoration: none;
    background: #007bff;
    border-radius: 5px;
}

button {
    padding: 10px 20px;
    background: #28a745;
    color: white;
    border: none;
    cursor: pointer;
    border-radius: 5px;
}

/* Responsive design */
@media (max-width: 768px) {
    header nav a { display: block; }
}
```

### JavaScript - Interaktivitas & Fetch API

```javascript
// Mengambil data dari API menggunakan fetch()
async function getUsers() {
    const response = await fetch('/api/users');
    const data = await response.json();

    // Tampilkan di halaman
    const container = document.getElementById('user-list');
    data.users.forEach(user => {
        container.innerHTML += `
            <div class="card">
                <h3>${user.nama}</h3>
                <p>${user.email}</p>
            </div>
        `;
    });
}

// Mengirim data ke API (POST)
async function createUser(nama, email) {
    const response = await fetch('/api/users', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ nama, email })
    });
    return response.json();
}

// Event listener untuk tombol
document.getElementById('submit-btn').addEventListener('click', () => {
    const nama = document.getElementById('nama-input').value;
    createUser(nama, 'email@example.com');
});
```

---

## 8. Full-Stack Integration

### Arsitektur Lengkap

```
┌──────────────────────────────────────────────┐
│              BROWSER (Frontend)               │
│  HTML + CSS + JavaScript                      │
│         │                                    │
│    fetch('/api/users')                        │
└─────────┼────────────────────────────────────┘
          │ HTTP Request (JSON)
          ▼
┌──────────────────────────────────────────────┐
│           WEB SERVER (Backend - Flask)        │
│  Routes → Controllers → Services              │
│         │                                    │
│    Query Database                             │
└─────────┼────────────────────────────────────┘
          │ SQL
          ▼
┌──────────────────────────────────────────────┐
│            DATABASE (SQLite/MySQL)            │
│  Tables: users, posts, comments               │
└──────────────────────────────────────────────┘
```

### Contoh Proyek Full-Stack: Blog Sederhana

Lihat file `06_fullstack_blog.py` untuk implementasi lengkap yang mencakup:
- ✅ Web server Flask
- ✅ REST API endpoints
- ✅ SQLite database dengan SQLAlchemy
- ✅ HTML templates (Jinja2)
- ✅ CSS styling
- ✅ JavaScript interaktivitas
- ✅ Autentikasi (login/logout)

---

## 9. Deployment

### Menjalankan di Development

```bash
python app.py
# Server berjalan di http://localhost:5000
```

### Menjalankan di Production

```bash
# Gunakan Gunicorn sebagai WSGI server
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Deploy ke Cloud (Gratis)

| Platform | Link | Keterangan |
|----------|------|-----------|
| Render | https://render.com | Mudah, gratis tier |
| Railway | https://railway.app | Support database |
| PythonAnywhere | https://www.pythonanywhere.com | Khusus Python |
| Vercel/Netlify | https://vercel.com | Untuk frontend + serverless |

---

## 📚 Sumber Belajar Tambahan

| Topik | Link |
|-------|------|
| Flask Docs | https://flask.palletsprojects.com/ |
| SQL Tutorial | https://www.sqltutorial.org/ |
| MDN Web Docs (HTML/CSS/JS) | https://developer.mozilla.org/ |
| REST API Best Practices | https://restfulapi.net/ |

---

> 📝 *Panduan ini dibuat untuk membantu Anda memulai web development dengan Python. Selamat belajar! 🚀*

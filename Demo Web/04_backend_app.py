# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
BACKEND APP - Flask + SQLite + Auth System
============================================
Jalankan: python 04_backend_app.py
Akses: http://localhost:5002
Login: admin / admin123
"""

from flask import (Flask, render_template_string, request, redirect,
                   url_for, session, jsonify, flash)
import sqlite3
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = 'backend-secret-key-123'

# ============================================
# DATABASE HELPER
# ============================================

DB_FILE = 'backend_app.db'

def get_db():
    """Membuat koneksi database"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Inisialisasi database dan seed data"""
    conn = get_db()
    c = conn.cursor()

    # Tabel Users
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        nama_lengkap TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        role TEXT DEFAULT 'user',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')

    # Tabel Tasks (To-Do List)
    c.execute('''CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        judul TEXT NOT NULL,
        deskripsi TEXT,
        status TEXT DEFAULT 'pending',
        priority TEXT DEFAULT 'medium',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )''')

    # Seed data - user admin (jika belum ada)
    try:
        c.execute(
            "INSERT INTO users (username, password, nama_lengkap, email, role) VALUES (?, ?, ?, ?, ?)",
            ("admin", "admin123", "Administrator", "admin@mail.com", "admin")
        )
        c.execute(
            "INSERT INTO users (username, password, nama_lengkap, email, role) VALUES (?, ?, ?, ?, ?)",
            ("user1", "user123", "User Satu", "user1@mail.com", "user")
        )
    except sqlite3.IntegrityError:
        pass  # sudah ada

    conn.commit()
    conn.close()


# ============================================
# AUTHENTICATION HELPER
# ============================================

def login_required(f):
    """Decorator untuk memastikan user sudah login"""
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    """Decorator untuk memastikan user adalah admin"""
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        if session.get('role') != 'admin':
            return "<h3>Access Denied! Admin only.</h3>"
        return f(*args, **kwargs)
    return decorated


# ============================================
# TEMPLATES (HTML)
# ============================================

base_template = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>{{ title }} - MyApp</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', Arial, sans-serif; background: #f0f2f5; color: #333; }

        /* Navbar */
        .navbar {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 15px 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .navbar h1 { color: white; font-size: 1.3em; }
        .navbar a { color: white; text-decoration: none; margin-left: 20px; opacity: 0.9; }
        .navbar a:hover { opacity: 1; text-decoration: underline; }

        /* Container */
        .container { max-width: 900px; margin: 30px auto; padding: 0 20px; }

        /* Cards */
        .card {
            background: white; border-radius: 10px; padding: 25px;
            box-shadow: 0 2px 15px rgba(0,0,0,0.08); margin-bottom: 20px;
        }

        /* Buttons */
        .btn {
            display: inline-block; padding: 10px 20px; border-radius: 6px;
            text-decoration: none; cursor: pointer; border: none; font-size: 14px;
        }
        .btn-primary { background: #667eea; color: white; }
        .btn-success { background: #28a745; color: white; }
        .btn-danger { background: #dc3545; color: white; }
        .btn-sm { padding: 5px 10px; font-size: 12px; }

        /* Forms */
        form label { display: block; margin-bottom: 5px; font-weight: bold; }
        form input, form select, form textarea {
            width: 100%; padding: 10px; border: 1px solid #ddd;
            border-radius: 6px; margin-bottom: 15px; font-size: 14px;
        }

        /* Table */
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #eee; }
        th { background: #f8f9fa; font-weight: bold; }

        /* Badges */
        .badge {
            display: inline-block; padding: 3px 10px; border-radius: 20px;
            font-size: 12px; font-weight: bold;
        }
        .badge-pending { background: #fff3cd; color: #856404; }
        .badge-done { background: #d4edda; color: #155724; }

        /* Flash messages */
        .flash { padding: 12px; border-radius: 6px; margin-bottom: 15px; }
        .flash-success { background: #d4edda; color: #155724; }
        .flash-error { background: #f8d7da; color: #721c24; }

        /* Stats */
        .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin-bottom: 20px; }
        .stat-card { background: white; padding: 20px; border-radius: 10px; text-align: center; box-shadow: 0 2px 10px rgba(0,0,0,0.05); }
        .stat-card h3 { font-size: 2em; color: #667eea; }

        /* Footer */
        footer { text-align: center; padding: 20px; color: #999; margin-top: 40px; }
    </style>
</head>
<body>
    <div class="navbar">
        <h1>🚀 MyApp</h1>
        <nav>
            {% if user_id %}
                <a href="/dashboard">Dashboard</a>
                <a href="/tasks">Tasks</a>
                <a href="/logout">{{ nama }} ({{ role }})</a>
            {% else %}
                <a href="/login">Login</a>
                <a href="/register">Register</a>
            {% endif %}
        </nav>
    </div>

    <div class="container">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% for category, message in messages %}
                <div class="flash flash-{{ category }}">{{ message }}</div>
            {% endfor %}
        {% endwith %}

        {% block content %}{% endblock %}
    </div>

    <footer>&copy; 2024 MyApp - Python Flask Backend</footer>
</body>
</html>
"""


# ============================================
# ROUTE: Halaman Utama (Home)
# ============================================

home_content = """{% extends base_template %}
{% block content %}
<div class="card" style="text-align: center; padding: 50px;">
    <h1>Selamat Datang di MyApp! 🎉</h1>
    <p style="margin-top: 15px; color: #666;">Aplikasi Task Management dengan Python Flask + SQLite</p>
    {% if not user_id %}
        <div style="margin-top: 20px;">
            <a href="/login" class="btn btn-primary">Login</a>
            <a href="/register" class="btn btn-success" style="margin-left: 10px;">Daftar</a>
        </div>
    {% endif %}
</div>
{% endblock %}"""

@app.route('/')
def home():
    return render_template_string(
        base_template + "\\n" + home_content,
        title="Home", user_id=session.get('user_id'),
        nama=session.get('nama', ''), role=session.get('role', '')
    )


# ============================================
# ROUTE: Login & Register (Auth)
# ============================================

login_content = """{% block content %}
<div class="card" style="max-width: 400px; margin: 50px auto;">
    <h2>🔐 Login</h2>
    <form method="POST" style="margin-top: 20px;">
        <label>Username:</label>
        <input type="text" name="username" required>
        <label>Password:</label>
        <input type="password" name="password" required>
        <button type="submit" class="btn btn-primary" style="width: 100%;">Login</button>
    </form>
    <p style="margin-top: 15px;">Belum punya akun? <a href="/register">Daftar di sini</a></p>
</div>
{% endblock %}"""

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, password)
        ).fetchone()
        conn.close()

        if user:
            session['user_id'] = user['id']
            session['nama'] = user['nama_lengkap']
            session['role'] = user['role']
            flash(f"Selamat datang, {user['nama_lengkap']}!", "success")
            return redirect(url_for('dashboard'))
        else:
            flash("Username atau password salah!", "error")

    return render_template_string(
        base_template + "\\n" + login_content, title="Login",
        user_id=session.get('user_id'), nama=session.get('nama', ''),
        role=session.get('role', '')
    )


register_content = """{% block content %}
<div class="card" style="max-width: 400px; margin: 50px auto;">
    <h2>📝 Daftar Akun Baru</h2>
    <form method="POST" style="margin-top: 20px;">
        <label>Nama Lengkap:</label>
        <input type="text" name="nama_lengkap" required>
        <label>Username:</label>
        <input type="text" name="username" required>
        <label>Email:</label>
        <input type="email" name="email" required>
        <label>Password:</label>
        <input type="password" name="password" required>
        <button type="submit" class="btn btn-success" style="width: 100%;">Daftar</button>
    </form>
    <p style="margin-top: 15px;">Sudah punya akun? <a href="/login">Login di sini</a></p>
</div>
{% endblock %}"""

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nama = request.form['nama_lengkap']
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        conn = get_db()
        try:
            conn.execute(
                "INSERT INTO users (nama_lengkap, username, email, password) VALUES (?, ?, ?, ?)",
                (nama, username, email, password)
            )
            conn.commit()
            flash("Akun berhasil dibuat! Silakan login.", "success")
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash("Username atau email sudah terdaftar!", "error")
        finally:
            conn.close()

    return render_template_string(
        base_template + "\\n" + register_content, title="Register",
        user_id=session.get('user_id'), nama=session.get('nama', ''),
        role=session.get('role', '')
    )


@app.route('/logout')
def logout():
    session.clear()
    flash("Berhasil logout.", "success")
    return redirect(url_for('home'))


# ============================================
# ROUTE: Dashboard (Protected)
# ============================================

dashboard_content = """{% block content %}
<h2>📊 Dashboard</h2>
<div class="stats" style="margin-top: 20px;">
    <div class="stat-card">
        <h3>{{ total_tasks }}</h3>
        <p>Total Tasks</p>
    </div>
    <div class="stat-card">
        <h3>{{ pending_tasks }}</h3>
        <p>Pending</p>
    </div>
    <div class="stat-card">
        <h3>{{ done_tasks }}</h3>
        <p>Selesai</p>
    </div>
</div>

<div class="card">
    <h3>Tugas Terbaru</h3>
    {% if recent_tasks %}
    <table style="margin-top: 15px;">
        <tr><th>Judul</th><th>Status</th><th>Prioritas</th></tr>
        {% for task in recent_tasks %}
        <tr>
            <td>{{ task.judul }}</td>
            <td><span class="badge badge-{{ task.status }}">{{ task.status }}</span></td>
            <td>{{ task.priority }}</td>
        </tr>
        {% endfor %}
    </table>
    {% else %}
    <p style="color: #999; margin-top: 10px;">Belum ada tugas. Buat tugas baru!</p>
    {% endif %}
</div>
{% endblock %}"""

@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db()
    user_id = session['user_id']

    total = conn.execute("SELECT COUNT(*) as count FROM tasks WHERE user_id = ?", (user_id,)).fetchone()['count']
    pending = conn.execute("SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND status = 'pending'", (user_id,)).fetchone()['count']
    done = conn.execute("SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND status = 'done'", (user_id,)).fetchone()['count']

    recent = conn.execute(
        "SELECT * FROM tasks WHERE user_id = ? ORDER BY created_at DESC LIMIT 5",
        (user_id,)
    ).fetchall()

    conn.close()

    return render_template_string(
        base_template + "\\n" + dashboard_content, title="Dashboard",
        user_id=session.get('user_id'), nama=session.get('nama', ''),
        role=session.get('role', ''),
        total_tasks=total, pending_tasks=pending, done_tasks=done,
        recent_tasks=recent
    )


# ============================================
# ROUTE: Task Management (CRUD)
# ============================================

tasks_content = """{% block content %}
<div style="display: flex; justify-content: space-between; align-items: center;">
    <h2>📋 Daftar Tugas</h2>
    <a href="/tasks/new" class="btn btn-primary">+ Tambah Tugas</a>
</div>

<div class="card" style="margin-top: 15px;">
    {% if tasks %}
    <table>
        <tr><th>Judul</th><th>Status</th><th>Prioritas</th><th>Aksi</th></tr>
        {% for task in tasks %}
        <tr>
            <td>{{ task.judul }}<br><small style="color:#999">{{ task.deskripsi[:50] if task.deskripsi else '' }}</small></td>
            <td><span class="badge badge-{{ task.status }}">{{ task.status }}</span></td>
            <td>{{ task.priority }}</td>
            <td>
                {% if task.status == 'pending' %}
                    <a href="/tasks/{{ task.id }}/complete" class="btn btn-success btn-sm">Selesai</a>
                {% endif %}
                <a href="/tasks/{{ task.id }}/delete" class="btn btn-danger btn-sm">Hapus</a>
            </td>
        </tr>
        {% endfor %}
    </table>
    {% else %}
    <p style="text-align: center; color: #999;">Belum ada tugas.</p>
    {% endif %}
</div>
{% endblock %}"""

@app.route('/tasks')
@login_required
def tasks():
    conn = get_db()
    task_list = conn.execute(
        "SELECT * FROM tasks WHERE user_id = ? ORDER BY created_at DESC",
        (session['user_id'],)
    ).fetchall()
    conn.close()

    return render_template_string(
        base_template + "\\n" + tasks_content, title="Tasks",
        user_id=session.get('user_id'), nama=session.get('nama', ''),
        role=session.get('role', ''), tasks=task_list
    )


new_task_content = """{% block content %}
<div class="card" style="max-width: 600px;">
    <h2>➕ Tambah Tugas Baru</h2>
    <form method="POST" style="margin-top: 20px;">
        <label>Judul:</label>
        <input type="text" name="judul" required placeholder="Contoh: Belajar Flask">

        <label>Deskripsi:</label>
        <textarea name="deskripsi" rows="3" placeholder="Detail tugas..."></textarea>

        <label>Prioritas:</label>
        <select name="priority">
            <option value="low">Rendah</option>
            <option value="medium" selected>Sedang</option>
            <option value="high">Tinggi</option>
        </select>

        <button type="submit" class="btn btn-primary">Simpan Tugas</button>
        <a href="/tasks" class="btn" style="margin-left: 10px;">Batal</a>
    </form>
</div>
{% endblock %}"""

@app.route('/tasks/new', methods=['GET', 'POST'])
@login_required
def new_task():
    if request.method == 'POST':
        conn = get_db()
        conn.execute(
            "INSERT INTO tasks (user_id, judul, deskripsi, priority) VALUES (?, ?, ?, ?)",
            (session['user_id'], request.form['judul'],
             request.form.get('deskripsi', ''), request.form.get('priority', 'medium'))
        )
        conn.commit()
        conn.close()
        flash("Tugas berhasil ditambahkan!", "success")
        return redirect(url_for('tasks'))

    return render_template_string(
        base_template + "\\n" + new_task_content, title="New Task",
        user_id=session.get('user_id'), nama=session.get('nama', ''),
        role=session.get('role', '')
    )


@app.route('/tasks/<int:task_id>/complete')
@login_required
def mark_complete(task_id):
    conn = get_db()
    conn.execute("UPDATE tasks SET status = 'done' WHERE id = ? AND user_id = ?", (task_id, session['user_id']))
    conn.commit()
    conn.close()
    flash("Tugas ditandai selesai!", "success")
    return redirect(url_for('tasks'))


@app.route('/tasks/<int:task_id>/delete')
@login_required
def delete_task(task_id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id = ? AND user_id = ?", (task_id, session['user_id']))
    conn.commit()
    conn.close()
    flash("Tugas dihapus!", "success")
    return redirect(url_for('tasks'))


# ============================================
# ROUTE: API Endpoints (JSON)
# ============================================

@app.route('/api/tasks', methods=['GET'])
@login_required
def api_get_tasks():
    """REST API - Ambil semua tugas user yang login"""
    conn = get_db()
    tasks_list = conn.execute(
        "SELECT * FROM tasks WHERE user_id = ? ORDER BY created_at DESC",
        (session['user_id'],)
    ).fetchall()

    # Convert Row objects to dict for JSON serialization
    result = [dict(task) for task in tasks_list]
    conn.close()

    return jsonify({"success": True, "data": result, "count": len(result)})


@app.route('/api/tasks', methods=['POST'])
@login_required
def api_create_task():
    """REST API - Tambah tugas baru"""
    data = request.get_json()
    if not data or 'judul' not in data:
        return jsonify({"success": False, "message": "Field 'judul' wajib!"}), 400

    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO tasks (user_id, judul, deskripsi, priority) VALUES (?, ?, ?, ?)",
        (session['user_id'], data['judul'], data.get('deskripsi', ''), data.get('priority', 'medium'))
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({"success": True, "message": "Tugas dibuat!", "task_id": new_id}), 201


# ============================================
# JALANKAN APLIKASI
# ============================================

if __name__ == '__main__':
    init_db()  # setup database

    print("=" * 45)
    print("   BACKEND APP - Task Manager")
    print("=" * 45)
    print("\nServer: http://localhost:5002")
    print("\nLogin Demo:")
    print("  Admin: admin / admin123")
    print("  User:  user1 / user123\n")

    routes = [
        "GET  /              → Home",
        "GET/POST /login     → Login page",
        "GET/POST /register  → Register page",
        "GET  /dashboard     → Dashboard (protected)",
        "GET  /tasks         → Daftar tugas",
        "GET  /tasks/new     → Form tambah tugas",
        "GET  /api/tasks     → REST API (JSON)",
    ]
    print("Routes:")
    for r in routes:
        print(f"  {r}")

    app.run(debug=True, port=5002)

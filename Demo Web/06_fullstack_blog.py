# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
FULL-STACK BLOG APP
Flask + SQLite (SQLAlchemy) + REST API + Templates
============================================
Jalankan: python 06_fullstack_blog.py
Akses: http://localhost:5003
Login: admin / admin123
"""

from flask import Flask, render_template_string, request, redirect, url_for, session, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'fullstack-blog-secret'

DB_FILE = 'blog_app.db'


# ============================================
# DATABASE SETUP (SQLAlchemy-like dengan raw SQL)
# ============================================

def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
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

    # Tabel Posts (Artikel Blog)
    c.execute('''CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        judul TEXT NOT NULL,
        slug TEXT UNIQUE,
        isi TEXT NOT NULL,
        kategori TEXT DEFAULT 'Umum',
        published BOOLEAN DEFAULT 0,
        views INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )''')

    # Tabel Comments
    c.execute('''CREATE TABLE IF NOT EXISTS comments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        post_id INTEGER NOT NULL,
        user_id INTEGER NOT NULL,
        isi TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )''')

    # Tabel Tags
    c.execute('''CREATE TABLE IF NOT EXISTS tags (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL
    )''')

    # Tabel Post_Tags (Many-to-Many relationship)
    c.execute('''CREATE TABLE IF NOT EXISTS post_tags (
        post_id INTEGER NOT NULL,
        tag_id INTEGER NOT NULL,
        PRIMARY KEY (post_id, tag_id),
        FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
        FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
    )''')

    # Seed data - Users
    try:
        c.execute("INSERT INTO users VALUES (NULL, 'admin', 'admin123', 'Administrator', 'admin@blog.com', 'admin', datetime('now'))")
        c.execute("INSERT INTO users VALUES (NULL, 'writer', 'writer123', 'Penulis Handal', 'writer@blog.com', 'user', datetime('now'))")
    except sqlite3.IntegrityError:
        pass

    # Seed data - Posts
    try:
        posts = [
            (1, "Memulai Python untuk Pemula", "python-pemula",
             "Python adalah bahasa pemrograman yang sangat populer dan mudah dipelajari. Dalam artikel ini, kita akan membahas dasar-dasar Python...",
             "Programming"),
            (1, "Flask vs Django: Mana yang Lebih Baik?", "flask-vs-django",
             "Kedua framework ini sangat populer di dunia web development Python. Flask lebih ringan dan fleksibel, sementara Django lebih lengkap...",
             "Web Development"),
            (2, "Tips Belajar Programming Efektif", "tips-belajar-coding",
             "Belajar programming membutuhkan konsistensi dan praktik yang terus-menerus. Berikut beberapa tips yang bisa membantu...",
             "Tutorial"),
        ]
        for uid, judul, slug, isi, kat in posts:
            c.execute("INSERT INTO posts (user_id, judul, slug, isi, kategori, published) VALUES (?, ?, ?, ?, ?, 1)",
                     (uid, judul, slug, isi, kat))

        # Seed tags
        for tag_name in ["Python", "Flask", "Web Dev", "Tutorial", "Pemula"]:
            try:
                c.execute("INSERT INTO tags (name) VALUES (?)", (tag_name,))
            except sqlite3.IntegrityError:
                pass
    except:
        pass

    conn.commit()
    conn.close()


# ============================================
# CSS STYLES (embedded untuk kemudahan)
# ============================================

CSS_STYLES = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: 'Segoe UI', Arial, sans-serif; background: #f5f6fa; color: #2d3436; }

/* Navbar */
.navbar {
    background: linear-gradient(135deg, #0984e3 0%, #6c5ce7 100%);
    padding: 15px 40px;
    display: flex; justify-content: space-between; align-items: center;
    box-shadow: 0 2px 15px rgba(0,0,0,0.1);
}
.navbar h1 { color: white; font-size: 1.3em; }
.navbar a { color: rgba(255,255,255,0.9); text-decoration: none; margin-left: 20px; transition: opacity 0.3s; }
.navbar a:hover { opacity: 0.7; }

/* Container */
.container { max-width: 1000px; margin: 30px auto; padding: 0 20px; display: grid; grid-template-columns: 2fr 1fr; gap: 25px; }

/* Cards */
.card { background: white; border-radius: 12px; padding: 25px; box-shadow: 0 3px 15px rgba(0,0,0,0.06); margin-bottom: 20px; transition: transform 0.2s; }
.card:hover { transform: translateY(-3px); }

/* Post Card */
.post-card h2 { color: #0984e3; margin-bottom: 10px; }
.post-card .meta { color: #b2bec3; font-size: 0.85em; margin-bottom: 15px; }
.post-card p { line-height: 1.7; color: #636e72; }

/* Buttons */
.btn { display: inline-block; padding: 10px 20px; border-radius: 8px; text-decoration: none; cursor: pointer; border: none; font-size: 14px; transition: all 0.3s; }
.btn-primary { background: #0984e3; color: white; }
.btn-success { background: #00b894; color: white; }
.btn-danger { background: #d63031; color: white; }
.btn-sm { padding: 5px 12px; font-size: 12px; }

/* Badge */
.badge { display: inline-block; padding: 4px 12px; border-radius: 20px; font-size: 11px; font-weight: bold; background: #dfe6e9; color: #2d3436; }
.badge-published { background: #55efc4; color: #00b894; }

/* Sidebar */
.sidebar .card h3 { margin-bottom: 15px; color: #2d3436; }
.sidebar ul { list-style: none; }
.sidebar li { padding: 8px 0; border-bottom: 1px solid #f0f0f0; }
.sidebar li:last-child { border: none; }

/* Form */
.form-group { margin-bottom: 20px; }
.form-group label { display: block; margin-bottom: 8px; font-weight: 600; color: #555; }
.form-group input, .form-group textarea, .form-group select { width: 100%; padding: 12px; border: 2px solid #dfe6e9; border-radius: 8px; font-size: 14px; transition: border-color 0.3s; }
.form-group input:focus, .form-group textarea:focus { outline: none; border-color: #0984e3; }

/* Stats */
.stats-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 15px; margin-bottom: 20px; }
.stat-box { background: white; padding: 20px; border-radius: 10px; text-align: center; box-shadow: 0 3px 10px rgba(0,0,0,0.05); }
.stat-box h4 { font-size: 2em; color: #0984e3; }

/* Search */
.search-bar { display: flex; gap: 10px; margin-bottom: 20px; }
.search-bar input { flex: 1; padding: 12px; border: 2px solid #dfe6e9; border-radius: 8px; }

/* Footer */
footer { text-align: center; padding: 30px; color: #b2bec3; margin-top: 40px; grid-column: 1 / -1; }

/* Responsive */
@media (max-width: 768px) {
    .container { grid-template-columns: 1fr; }
}
"""


# ============================================
# BASE TEMPLATE (Jinja2)
# ============================================

BASE_TEMPLATE = f"""<!DOCTYPE html>
<html lang="id">
<head><meta charset="UTF-8"><title>{{{{ title }}}} - BlogApp</title>
<style>{CSS_STYLES}</style></head>
<body>
<div class="navbar">
    <h1>📝 BlogApp</h1>
    <nav>
        <a href="/">Home</a>
        {{% if user_id %}}
            <a href="/dashboard">Dashboard</a>
            <a href="/posts/new">+ Tulis Artikel</a>
            <span style="color:rgba(255,255,255,0.7)">| {{{{ nama }}}} </span>
            <a href="/logout">Logout</a>
        {{% else %}}
            <a href="/login">Login</a>
        {{% endif %}}
    </nav>
</div>
<div class="container">{{% block content %}}{{% endblock %}}</div>
<footer>&copy; 2024 BlogApp - Full-Stack Python Flask + SQLite</footer>

<script>
// Auto-hide flash messages after 5 seconds
setTimeout(() => {{ document.querySelectorAll('.flash').forEach(el => el.remove()); }}, 5000);
</script>
</body></html>"""


# ============================================
# ROUTE: Home - Tampilkan Semua Artikel
# ============================================

HOME_CONTENT = """
<!-- Main Content -->
<div>
    <div class="search-bar">
        <input type="text" id="searchInput" placeholder="Cari artikel..." onkeyup="filterPosts()">
        <button class="btn btn-primary" onclick="filterPosts()">Cari</button>
    </div>

    {% for post in posts %}
    <div class="card post-card" data-title="{{ post.judul|lower }}">
        <h2><a href="/posts/{{ post.slug }}" style="text-decoration:none;color:inherit;">{{ post.judul }}</a></h2>
        <div class="meta">
            📅 {{ post.created_at[:10] }} | 👤 {{ post.nama_lengkap }} | 🏷️ {{ post.kategori }} | 👁️ {{ post.views }} views
        </div>
        <p>{{ post.isi[:200] }}...</p>
        <a href="/posts/{{ post.slug }}" class="btn btn-primary btn-sm" style="margin-top:15px;">Baca Selengkapnya →</a>
    </div>
    {% endfor %}

    {% if not posts %}
    <div class="card"><p style="text-align:center;color:#999;">Belum ada artikel.</p></div>
    {% endif %}
</div>

<!-- Sidebar -->
<div class="sidebar">
    <div class="card">
        <h3>📊 Statistik Blog</h3>
        <ul>
            <li>Total Artikel: {{ posts|length }}</li>
            <li>Kategori: {{ categories|length }}</li>
        </ul>
    </div>

    <div class="card">
        <h3>🏷️ Kategori</h3>
        <ul>
            {% for kat in categories %}
            <li><a href="/?kategori={{ kat }}" style="text-decoration:none;color:#0984e3;">{{ kat }}</a></li>
            {% endfor %}
        </ul>
    </div>

    <div class="card">
        <h3>📌 Artikel Terbaru</h3>
        <ul>
            {% for post in posts[:3] %}
            <li><a href="/posts/{{ post.slug }}" style="text-decoration:none;color:#2d3436;">{{ post.judul }}</a></li>
            {% endfor %}
        </ul>
    </div>
</div>

<script>
function filterPosts() {
    const query = document.getElementById('searchInput').value.toLowerCase();
    document.querySelectorAll('.post-card').forEach(card => {
        const title = card.getAttribute('data-title');
        card.style.display = title.includes(query) ? 'block' : 'none';
    });
}
</script>
"""

@app.route('/')
def home():
    conn = get_db()

    # Ambil semua post yang published + nama penulis (JOIN)
    posts = conn.execute('''
        SELECT posts.*, users.nama_lengkap
        FROM posts
        JOIN users ON posts.user_id = users.id
        WHERE posts.published = 1
        ORDER BY posts.created_at DESC
    ''').fetchall()

    # Ambil semua kategori unik
    categories = [row['kategori'] for row in conn.execute('SELECT DISTINCT kategori FROM posts').fetchall()]

    # Filter berdasarkan query parameter (opsional)
    kategori_filter = request.args.get('kategori')
    if kategori_filter:
        posts = [p for p in posts if p['kategori'] == kategori_filter]

    conn.close()

    return render_template_string(BASE_TEMPLATE + HOME_CONTENT, title="Home",
                                  user_id=session.get('user_id'), nama=session.get('nama', ''),
                                  posts=posts, categories=categories)


# ============================================
# ROUTE: Detail Artikel (+ Tambah View Count)
# ============================================

POST_DETAIL = """
<div>
    <div class="card">
        <h1>{{ post.judul }}</h1>
        <div style="color:#b2bec3;margin:10px 0;">
            📅 {{ post.created_at[:19] }} | 👤 {{ post.nama_lengkap }} | 🏷️ {{ post.kategori }} | 👁️ {{ post.views }} views
        </div>
        <hr style="margin:20px 0;border:none;border-top:1px solid #eee;">
        <p style="line-height:1.8;font-size:16px;white-space:pre-line;">{{ post.isi }}</p>

        {% if user_id == post.user_id or role == 'admin' %}
        <div style="margin-top:20px;">
            <a href="/posts/{{ post.id }}/edit" class="btn btn-primary">Edit</a>
            <a href="/posts/{{ post.id }}/delete" class="btn btn-danger">Hapus</a>
        </div>
        {% endif %}
    </div>

    <!-- Comments Section -->
    <div class="card">
        <h3>💬 Komentar ({{ comments|length }})</h3>

        {% if user_id %}
        <form method="POST" action="/posts/{{ post.id }}/comment" style="margin:15px 0;">
            <textarea name="isi" rows="2" placeholder="Tulis komentar..." required
                      style="width:100%;padding:10px;border:2px solid #dfe6e9;border-radius:8px;"></textarea>
            <button type="submit" class="btn btn-primary btn-sm" style="margin-top:10px;">Kirim Komentar</button>
        </form>
        {% endif %}

        {% for comment in comments %}
        <div style="padding:12px 0;border-bottom:1px solid #f0f0f0;">
            <strong>{{ comment.nama_lengkap }}</strong>
            <span style="color:#b2bec3;font-size:12px;margin-left:10px;">{{ comment.created_at[:19] }}</span>
            <p style="margin-top:5px;">{{ comment.isi }}</p>
        </div>
        {% endfor %}

        {% if not comments and user_id %}
        <p style="color:#999;padding:10px 0;">Belum ada komentar. Jadilah yang pertama!</p>
        {% endif %}
    </div>
</div>

<div class="sidebar">
    <div class="card">
        <h3>📖 Artikel Lainnya</h3>
        <ul style="list-style:none;">
            {% for other in other_posts[:5] %}
            <li style="padding:8px 0;border-bottom:1px solid #f0f0f0;">
                <a href="/posts/{{ other.slug }}" style="text-decoration:none;color:#2d3436;">{{ other.judul }}</a>
            </li>
            {% endfor %}
        </ul>
    </div>
</div>
"""

@app.route('/posts/<slug>')
def post_detail(slug):
    conn = get_db()

    # Ambil detail post
    post = conn.execute('''
        SELECT posts.*, users.nama_lengkap
        FROM posts JOIN users ON posts.user_id = users.id
        WHERE posts.slug = ? AND posts.published = 1
    ''', (slug,)).fetchone()

    if not post:
        return "<h1>Artikel tidak ditemukan</h1>", 404

    # Tambah view count
    conn.execute("UPDATE posts SET views = views + 1 WHERE id = ?", (post['id'],))
    conn.commit()

    # Ambil komentar
    comments = conn.execute('''
        SELECT comments.*, users.nama_lengkap
        FROM comments JOIN users ON comments.user_id = users.id
        WHERE comments.post_id = ? ORDER BY created_at DESC
    ''', (post['id'],)).fetchall()

    # Artikel lainnya
    other_posts = conn.execute('SELECT id, judul, slug FROM posts WHERE published = 1 AND id != ?', (post['id'],)).fetchall()

    conn.close()

    return render_template_string(BASE_TEMPLATE + POST_DETAIL, title=post['judul'],
                                  user_id=session.get('user_id'), nama=session.get('nama', ''),
                                  role=session.get('role', ''), post=post, comments=comments, other_posts=other_posts)


# ============================================
# ROUTE: Auth (Login / Register / Logout)
# ============================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password)).fetchone()
        conn.close()

        if user:
            session['user_id'] = user['id']
            session['nama'] = user['nama_lengkap']
            session['role'] = user['role']
            return redirect(url_for('home'))

    return render_template_string(BASE_TEMPLATE + """
    <div class="card" style="max-width:400px;margin:auto;">
        <h2>🔐 Login</h2>
        <form method="POST" style="margin-top:20px;">
            <div class="form-group"><label>Username:</label><input type="text" name="username" required></div>
            <div class="form-group"><label>Password:</label><input type="password" name="password" required></div>
            <button type="submit" class="btn btn-primary" style="width:100%;">Login</button>
        </form>
    </div>""", title="Login", user_id=session.get('user_id'), nama='', role='')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))


# ============================================
# ROUTE: Dashboard Admin/Writer
# ============================================

DASHBOARD_CONTENT = """
<div>
    <h2>📊 Dashboard</h2>
    <div class="stats-grid" style="margin-top:15px;">
        <div class="stat-box"><h4>{{ total_posts }}</h4><p>Total Artikel</p></div>
        <div class="stat-box"><h4>{{ published }}</h4><p>Dipublikasi</p></div>
        <div class="stat-box"><h4>{{ total_views }}</h4><p>Total Views</p></div>
        <div class="stat-box"><h4>{{ total_comments }}</h4><p>Komentar</p></div>
    </div>

    <div class="card">
        <h3>Artikel Saya</h3>
        {% for post in my_posts %}
        <div style="padding:12px 0;border-bottom:1px solid #f0f0f0;display:flex;justify-content:space-between;">
            <div>
                <a href="/posts/{{ post.slug }}" style="text-decoration:none;color:#0984e3;font-weight:bold;">{{ post.judul }}</a>
                <span class="badge {% if post.published %}badge-published{% endif %}">
                    {{ 'Published' if post.published else 'Draft' }}
                </span>
                <small style="color:#b2bec3;margin-left:10px;">{{ post.views }} views</small>
            </div>
            <div>
                <a href="/posts/{{ post.id }}/edit" class="btn btn-primary btn-sm">Edit</a>
                {% if not post.published %}
                <a href="/posts/{{ post.id }}/publish" class="btn btn-success btn-sm">Publish</a>
                {% endif %}
            </div>
        </div>
        {% endfor %}
    </div>
</div>

<div class="sidebar">
    <div class="card">
        <h3>👤 Profil</h3>
        <p><strong>{{ nama }}</strong></p>
        <p style="color:#999;">Role: {{ role|upper }}</p>
    </div>
</div>
"""

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    conn = get_db()
    user_id = session['user_id']

    my_posts = conn.execute("SELECT * FROM posts WHERE user_id = ? ORDER BY created_at DESC", (user_id,)).fetchall()
    total_views = sum(p['views'] for p in my_posts) if my_posts else 0
    published = sum(1 for p in my_posts if p.get('published', 0))

    # Total comments di semua post user
    comment_count = 0
    if my_posts:
        post_ids = [p['id'] for p in my_posts]
        placeholders = ','.join('?' * len(post_ids))
        result = conn.execute(f"SELECT COUNT(*) as count FROM comments WHERE post_id IN ({placeholders})", post_ids).fetchone()
        comment_count = result['count']

    conn.close()

    return render_template_string(BASE_TEMPLATE + DASHBOARD_CONTENT, title="Dashboard",
                                  user_id=user_id, nama=session.get('nama', ''), role=session.get('role', ''),
                                  total_posts=len(my_posts), published=published,
                                  total_views=total_views, total_comments=comment_count, my_posts=my_posts)


# ============================================
# ROUTE: CRUD Posts (Create, Edit, Delete, Publish)
# ============================================

@app.route('/posts/new', methods=['GET', 'POST'])
def new_post():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        conn = get_db()
        judul = request.form['judul']
        slug = judul.lower().replace(' ', '-').replace("'", '')
        isi = request.form['isi']
        kategori = request.form.get('kategori', 'Umum')

        conn.execute(
            "INSERT INTO posts (user_id, judul, slug, isi, kategori) VALUES (?, ?, ?, ?, ?)",
            (session['user_id'], judul, slug, isi, kategori)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('dashboard'))

    return render_template_string(BASE_TEMPLATE + """
    <div class="card">
        <h2>✍️ Tulis Artikel Baru</h2>
        <form method="POST" style="margin-top:20px;">
            <div class="form-group"><label>Judul:</label><input type="text" name="judul" required></div>
            <div class="form-group"><label>Kategori:</label>
                <select name="kategori">
                    <option value="Programming">Programming</option>
                    <option value="Web Development">Web Development</option>
                    <option value="Tutorial">Tutorial</option>
                    <option value="Umum">Umum</option>
                </select>
            </div>
            <div class="form-group"><label>Isi Artikel:</label><textarea name="isi" rows="10" required></textarea></div>
            <button type="submit" class="btn btn-primary">Simpan Draft</button>
            <a href="/dashboard" class="btn" style="margin-left:10px;">Batal</a>
        </form>
    </div>""", title="New Post", user_id=session.get('user_id'), nama=session.get('nama', ''), role='')


@app.route('/posts/<int:post_id>/edit', methods=['GET', 'POST'])
def edit_post(post_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    conn = get_db()
    post = conn.execute("SELECT * FROM posts WHERE id = ? AND user_id = ?", (post_id, session['user_id'])).fetchone()
    conn.close()

    if request.method == 'POST':
        conn = get_db()
        conn.execute("UPDATE posts SET judul=?, slug=?, isi=? WHERE id=?",
                     (request.form['judul'], request.form['slug'], request.form['isi'], post_id))
        conn.commit()
        conn.close()
        return redirect(url_for('dashboard'))

    return render_template_string(BASE_TEMPLATE + f"""
    <div class="card">
        <h2>✏️ Edit Artikel</h2>
        <form method="POST" style="margin-top:20px;">
            <div class="form-group"><label>Judul:</label><input type="text" name="judul" value="{post['judul']}" required></div>
            <div class="form-group"><label>Slug:</label><input type="text" name="slug" value="{post['slug']}" required></div>
            <div class="form-group"><label>Isi:</label><textarea name="isi" rows="10" required>{post['isi']}</textarea></div>
            <button type="submit" class="btn btn-primary">Simpan</button>
        </form>
    </div>""", title="Edit Post", user_id=session.get('user_id'), nama=session.get('nama', ''), role='')


@app.route('/posts/<int:post_id>/delete')
def delete_post(post_id):
    conn = get_db()
    conn.execute("DELETE FROM posts WHERE id = ? AND user_id = ?", (post_id, session['user_id']))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))


@app.route('/posts/<int:post_id>/publish')
def publish_post(post_id):
    conn = get_db()
    conn.execute("UPDATE posts SET published = 1 WHERE id = ? AND user_id = ?", (post_id, session['user_id']))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))


# ============================================
# ROUTE: Comment
# ============================================

@app.route('/posts/<int:post_id>/comment', methods=['POST'])
def add_comment(post_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    conn = get_db()
    conn.execute("INSERT INTO comments (post_id, user_id, isi) VALUES (?, ?, ?)",
                 (post_id, session['user_id'], request.form['isi']))
    conn.commit()
    conn.close()
    return redirect(url_for('post_detail', slug=request.args.get('slug', '')))


# ============================================
# REST API Endpoints (JSON)
# ============================================

@app.route('/api/posts', methods=['GET'])
def api_get_posts():
    """REST API - Ambil semua artikel published"""
    conn = get_db()
    posts = conn.execute('''
        SELECT posts.id, posts.judul, posts.slug, posts.kategori, posts.views, posts.created_at, users.nama_lengkap as author
        FROM posts JOIN users ON posts.user_id = users.id WHERE posts.published = 1
        ORDER BY posts.created_at DESC
    ''').fetchall()

    result = [dict(p) for p in posts]
    conn.close()
    return jsonify({"success": True, "data": result, "count": len(result)})


@app.route('/api/posts/<int:post_id>', methods=['GET'])
def api_get_post(post_id):
    """REST API - Ambil detail satu artikel"""
    conn = get_db()
    post = conn.execute('''
        SELECT posts.*, users.nama_lengkap as author
        FROM posts JOIN users ON posts.user_id = users.id WHERE posts.id = ? AND posts.published = 1
    ''', (post_id,)).fetchone()

    if not post:
        return jsonify({"success": False, "message": "Artikel tidak ditemukan"}), 404

    comments = conn.execute('''
        SELECT comments.isi, users.nama_lengkap as author, comments.created_at
        FROM comments JOIN users ON comments.user_id = users.id WHERE comments.post_id = ?
    ''', (post_id,)).fetchall()

    result = dict(post)
    result['comments'] = [dict(c) for c in comments]
    conn.close()
    return jsonify({"success": True, "data": result})


@app.route('/api/posts/search', methods=['GET'])
def api_search_posts():
    """REST API - Cari artikel"""
    q = request.args.get('q', '')
    conn = get_db()
    posts = conn.execute('''
        SELECT id, judul, slug, kategori FROM posts WHERE published = 1 AND judul LIKE ? LIMIT 10
    ''', (f'%{q}%',)).fetchall()

    result = [dict(p) for p in posts]
    conn.close()
    return jsonify({"success": True, "data": result, "query": q})


# ============================================
# JALANKAN APLIKASI
# ============================================

if __name__ == '__main__':
    init_db()

    print("=" * 50)
    print("   FULL-STACK BLOG APP")
    print("   Flask + SQLite + REST API + Templates")
    print("=" * 50)
    print("\nServer: http://localhost:5003")
    print("\nLogin Demo:")
    print("  Admin: admin / admin123")
    print("  Writer: writer / writer123\n")

    routes = [
        "GET  /                → Home (daftar artikel)",
        "GET  /posts/<slug>    → Detail artikel + komentar",
        "GET/POST /login       → Login page",
        "GET  /dashboard       → Dashboard penulis",
        "GET/POST /posts/new   → Tulis artikel baru",
        "GET  /api/posts       → REST API (JSON)",
        "GET  /api/posts/<id>  → Detail via API",
        "GET  /api/posts/search?q=... → Search via API",
    ]
    print("Routes:")
    for r in routes:
        print(f"  {r}")

    app.run(debug=True, port=5003)

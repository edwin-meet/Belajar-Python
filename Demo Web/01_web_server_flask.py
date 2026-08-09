# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
WEB SERVER SEDERHANA dengan Flask
============================================
Jalankan: python 01_web_server_flask.py
Akses di browser: http://localhost:5000
"""

from flask import Flask, render_template_string, request, redirect, url_for, jsonify, session

app = Flask(__name__)
app.secret_key = 'rahasia-flask-123'  # untuk session

# ============================================
# ROUTE 1: Halaman Utama (Home)
# ============================================

@app.route('/')
def home():
    """Halaman utama - menampilkan HTML langsung"""
    html = """
    <h1>🐍 Selamat Datang di Flask!</h1>
    <p>Ini adalah web server sederhana menggunakan Python + Flask.</p>
    <ul>
        <li><a href="/hello/Budi">/hello/Budi</a></li>
        <li><a href="/about">/about</a></li>
        <li><a href="/api/status">/api/status (JSON)</a></li>
        <li><a href="/counter">/counter (Session Demo)</a></li>
    </ul>
    """
    return html

# ============================================
# ROUTE 2: Route dengan Parameter Dinamis
# ============================================

@app.route('/hello/<nama>')
def hello(nama):
    """Route yang menerima parameter dari URL"""
    return f"<h1>Halo, {nama}! 👋</h1><p>Selamat datang di Flask.</p>"

# ============================================
# ROUTE 3: Halaman About (Template String)
# ============================================

about_template = """
<!DOCTYPE html>
<html>
<head><title>About</title></head>
<body style="font-family: Arial; max-width: 600px; margin: 50px auto;">
    <h1>Tentang Aplikasi Ini</h1>
    <table border="1" cellpadding="10" style="border-collapse: collapse;">
        <tr><th>Fitur</th><th>Status</th></tr>
        {% for fitur in fitur_list %}
        <tr><td>{{ fitur.nama }}</td><td>{{ fitur.status }}</td></tr>
        {% endfor %}
    </table>
    <p><a href="/">← Kembali ke Home</a></p>
</body>
</html>
"""

@app.route('/about')
def about():
    """Menggunakan Jinja2 template untuk rendering data dinamis"""
    fitur_list = [
        {"nama": "Routing", "status": "✅ Aktif"},
        {"nama": "Template Engine", "status": "✅ Aktif"},
        {"nama": "Session Management", "status": "✅ Aktif"},
        {"nama": "JSON API", "status": "✅ Aktif"},
    ]
    return render_template_string(about_template, fitur_list=fitur_list)

# ============================================
# ROUTE 4: JSON API Endpoint
# ============================================

@app.route('/api/status')
def api_status():
    """Mengembalikan data dalam format JSON (untuk API)"""
    return jsonify({
        "status": "running",
        "version": "1.0.0",
        "framework": "Flask",
        "language": "Python"
    })

# ============================================
# ROUTE 5: Session Demo - Counter
# ============================================

@app.route('/counter')
def counter():
    """Demo session - menghitung jumlah kunjungan"""
    if 'visit_count' not in session:
        session['visit_count'] = 0
    session['visit_count'] += 1

    html = f"""
    <h1>📊 Counter</h1>
    <p>Kamu sudah mengunjungi halaman ini {session['visit_count']} kali.</p>
    <a href="/counter">Refresh (count naik)</a><br>
    <a href="/counter/reset">Reset Counter</a><br>
    <a href="/">← Home</a>
    """
    return html

@app.route('/counter/reset')
def counter_reset():
    """Reset session counter"""
    session.pop('visit_count', None)
    return redirect(url_for('counter'))

# ============================================
# ROUTE 6: Form Handling (GET & POST)
# ============================================

form_template = """
<!DOCTYPE html>
<html>
<head><title>Kalkulator</title></head>
<body style="font-family: Arial; max-width: 400px; margin: 50px auto;">
    <h1>🧮 Kalkulator Sederhana</h1>

    {% if hasil is not none %}
    <div style="background: #d4edda; padding: 15px; border-radius: 5px; margin-bottom: 20px;">
        <strong>Hasil:</strong> {{ a }} {{ operator }} {{ b }} = <b>{{ hasil }}</b>
    </div>
    {% endif %}

    <form method="POST">
        <label>Angka 1:</label><br>
        <input type="number" name="a" step="any" required style="width: 100%; padding: 8px;"><br><br>

        <label>Operator:</label><br>
        <select name="operator" style="width: 100%; padding: 8px;">
            <option value="+">+ (Tambah)</option>
            <option value="-">- (Kurang)</option>
            <option value="*">* (Kali)</option>
            <option value="/">/ (Bagi)</option>
        </select><br><br>

        <label>Angka 2:</label><br>
        <input type="number" name="b" step="any" required style="width: 100%; padding: 8px;"><br><br>

        <button type="submit" style="padding: 10px 20px; background: #007bff; color: white; border: none; cursor: pointer;">
            Hitung
        </button>
    </form>
</body>
</html>
"""

@app.route('/calculator', methods=['GET', 'POST'])
def calculator():
    """Menangani form GET (tampilkan) dan POST (proses)"""
    hasil = None

    if request.method == 'POST':
        try:
            a = float(request.form['a'])
            b = float(request.form['b'])
            op = request.form['operator']

            if op == '+':
                hasil = a + b
            elif op == '-':
                hasil = a - b
            elif op == '*':
                hasil = a * b
            elif op == '/':
                if b != 0:
                    hasil = round(a / b, 4)
                else:
                    hasil = "∞ (bagi dengan nol!)"

        except Exception as e:
            hasil = f"Error: {e}"

    return render_template_string(form_template, a=request.form.get('a', ''),
                                  operator=request.form.get('operator', '+'),
                                  b=request.form.get('b', ''),
                                  hasil=hasil)

# ============================================
# ROUTE 7: Error Handling (404 & 500)
# ============================================

@app.errorhandler(404)
def not_found(error):
    return """<h1>🔍 404 - Halaman Tidak Ditemukan</h1><a href="/">Home</a>""", 404

@app.errorhandler(500)
def server_error(error):
    return """<h1>💥 500 - Server Error</h1><a href="/">Home</a>""", 500

# ============================================
# JALANKAN SERVER
# ============================================

if __name__ == '__main__':
    print("=" * 40)
    print("   FLASK WEB SERVER")
    print("=" * 40)
    print("\nServer berjalan di: http://localhost:5000")
    print("Tekan Ctrl+C untuk menghentikan.\n")

    # Routes yang tersedia:
    routes = [
        "GET  /              → Halaman utama",
        "GET  /hello/<nama>  → Sapa pengguna",
        "GET  /about         → Tentang aplikasi",
        "GET  /api/status    → JSON API endpoint",
        "GET  /counter       → Session counter demo",
        "GET/POST /calculator→ Kalkulator form",
    ]
    print("Routes:")
    for r in routes:
        print(f"  {r}")

    app.run(debug=True, port=5000)

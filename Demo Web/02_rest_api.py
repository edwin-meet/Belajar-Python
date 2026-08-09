# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
REST API dengan Flask (CRUD Lengkap)
============================================
Jalankan: python 02_rest_api.py
Test di browser/Postman: http://localhost:5001/api/users
"""

from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# ============================================
# DATABASE SEMENTARA (In-Memory)
# Nanti diganti dengan SQLite/MySQL
# ============================================

users_db = [
    {"id": 1, "nama": "Budi Santoso", "email": "budi@mail.com", "role": "admin"},
    {"id": 2, "nama": "Siti Rahayu", "email": "siti@mail.com", "role": "user"},
    {"id": 3, "nama": "Ahmad Fauzi", "email": "ahmad@mail.com", "role": "user"},
]

next_id = 4  # auto-increment ID


# ============================================
# HELPER FUNCTIONS
# ============================================

def find_user(user_id):
    """Cari user berdasarkan ID"""
    return next((u for u in users_db if u["id"] == user_id), None)


def validate_user_data(data, required_fields):
    """Validasi data input"""
    missing = [f for f in required_fields if f not in data]
    if missing:
        return False, f"Field wajib hilang: {', '.join(missing)}"
    return True, None


# ============================================
# ROUTE 1: GET - Ambil Semua User (Read All)
# ============================================

@app.route('/api/users', methods=['GET'])
def get_users():
    """
    Mengambil semua user.
    Query params opsional: ?role=admin untuk filter
    """
    role_filter = request.args.get('role')

    if role_filter:
        filtered = [u for u in users_db if u["role"] == role_filter]
        return jsonify({
            "success": True,
            "data": filtered,
            "count": len(filtered),
            "filter": f"role={role_filter}"
        })

    return jsonify({
        "success": True,
        "data": users_db,
        "count": len(users_db)
    })


# ============================================
# ROUTE 2: GET - Ambil Satu User (Read One)
# ============================================

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Mengambil user berdasarkan ID"""
    user = find_user(user_id)

    if user is None:
        return jsonify({
            "success": False,
            "message": f"User dengan ID {user_id} tidak ditemukan",
            "data": None
        }), 404

    return jsonify({"success": True, "data": user})


# ============================================
# ROUTE 3: POST - Tambah User Baru (Create)
# ============================================

@app.route('/api/users', methods=['POST'])
def create_user():
    """Menambahkan user baru"""
    global next_id

    # Ambil data JSON dari request body
    data = request.get_json()

    if not data:
        return jsonify({"success": False, "message": "Body kosong!"}), 400

    # Validasi input
    valid, msg = validate_user_data(data, ["nama", "email"])
    if not valid:
        return jsonify({"success": False, "message": msg}), 400

    # Cek email unik
    if any(u["email"] == data["email"] for u in users_db):
        return jsonify({
            "success": False,
            "message": f"Email '{data['email']}' sudah terdaftar!"
        }), 409  # Conflict

    # Buat user baru
    new_user = {
        "id": next_id,
        "nama": data["nama"],
        "email": data["email"],
        "role": data.get("role", "user"),  # default: user
        "created_at": datetime.now().isoformat()
    }
    users_db.append(new_user)
    next_id += 1

    return jsonify({
        "success": True,
        "message": "User berhasil dibuat!",
        "data": new_user
    }), 201  # Created


# ============================================
# ROUTE 4: PUT - Update User (Update All)
# ============================================

@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Mengupdate seluruh data user"""
    data = request.get_json()

    if not data:
        return jsonify({"success": False, "message": "Body kosong!"}), 400

    # Cari user
    user = find_user(user_id)
    if user is None:
        return jsonify({"success": False, "message": "User tidak ditemukan"}), 404

    # Update semua field yang ada di request
    user["nama"] = data.get("nama", user["nama"])
    user["email"] = data.get("email", user["email"])
    user["role"] = data.get("role", user["role"])
    user["updated_at"] = datetime.now().isoformat()

    return jsonify({
        "success": True,
        "message": "User berhasil diupdate!",
        "data": user
    })


# ============================================
# ROUTE 5: PATCH - Update Sebagian (Partial)
# ============================================

@app.route('/api/users/<int:user_id>', methods=['PATCH'])
def patch_user(user_id):
    """Mengupdate sebagian data user"""
    data = request.get_json()

    if not data:
        return jsonify({"success": False, "message": "Body kosong!"}), 400

    # Cari user
    user = find_user(user_id)
    if user is None:
        return jsonify({"success": False, "message": "User tidak ditemukan"}), 404

    # Update hanya field yang dikirim
    for key in data:
        if key in user:
            user[key] = data[key]

    return jsonify({
        "success": True,
        "message": "User berhasil diupdate!",
        "data": user
    })


# ============================================
# ROUTE 6: DELETE - Hapus User (Delete)
# ============================================

@app.route('/api/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Menghapus user berdasarkan ID"""
    global users_db

    # Cari user
    user = find_user(user_id)
    if user is None:
        return jsonify({"success": False, "message": "User tidak ditemukan"}), 404

    # Hapus dari database
    users_db = [u for u in users_db if u["id"] != user_id]

    return jsonify({
        "success": True,
        "message": f"User '{user['nama']}' berhasil dihapus!",
        "data": None
    })


# ============================================
# ROUTE 7: Dokumentasi API (Swagger-like)
# ============================================

@app.route('/api/docs')
def api_docs():
    """Menampilkan dokumentasi API"""
    docs = {
        "title": "User Management REST API",
        "version": "1.0.0",
        "base_url": "/api/users",
        "endpoints": [
            {"method": "GET",     "path": "/",           "desc": "Ambil semua user"},
            {"method": "GET",     "path": "/<id>",       "desc": "Ambil satu user"},
            {"method": "POST",    "path": "/",           "desc": "Tambah user baru"},
            {"method": "PUT",     "path": "/<id>",       "desc": "Update seluruh data"},
            {"method": "PATCH",   "path": "/<id>",       "desc": "Update sebagian data"},
            {"method": "DELETE",  "path": "/<id>",       "desc": "Hapus user"},
        ],
        "example_request": {
            "POST /api/users": {
                "body": '{"nama": "Andi", "email": "andi@mail.com"}'
            }
        },
        "example_response": {
            "success": True,
            "data": {"id": 1, "nama": "Budi", "email": "budi@mail.com", "role": "admin"}
        }
    }
    return jsonify(docs)


# ============================================
# ERROR HANDLING
# ============================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({"success": False, "message": "Endpoint tidak ditemukan"}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({"success": False, "message": "Internal Server Error"}), 500


# ============================================
# JALANKAN SERVER
# ============================================

if __name__ == '__main__':
    print("=" * 45)
    print("   REST API - User Management")
    print("=" * 45)
    print("\nServer: http://localhost:5001")
    print("Dokumentasi: http://localhost:5001/api/docs\n")

    print("Contoh testing dengan cURL:")
    examples = [
        "# GET semua user",
        "curl http://localhost:5001/api/users",
        "",
        "# POST tambah user baru",
        'curl -X POST http://localhost:5001/api/users \\',
        '  -H "Content-Type: application/json" \\',
        '  -d \'{"nama": "Andi", "email": "andi@mail.com"}\'',
        "",
        "# GET user dengan ID tertentu",
        "curl http://localhost:5001/api/users/1",
        "",
        "# DELETE hapus user",
        "curl -X DELETE http://localhost:5001/api/users/1",
    ]
    for line in examples:
        print(f"  {line}")

    app.run(debug=True, port=5001)

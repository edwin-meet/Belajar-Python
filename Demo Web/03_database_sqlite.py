# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
DATABASE dengan SQLite (SQL Dasar)
============================================
Jalankan: python 03_database_sqlite.py
File database akan dibuat: demo.db
"""

import sqlite3
from datetime import datetime


# ============================================
# KONEKSI DATABASE
# ============================================

def get_connection():
    """Membuat koneksi ke SQLite database"""
    conn = sqlite3.connect('demo.db')
    conn.row_factory = sqlite3.Row  # agar bisa akses kolom dengan nama (bukan index)
    return conn


# ============================================
# 1. CREATE - Membuat Tabel
# ============================================

def create_tables():
    """Membuat tabel-tabel yang diperlukan"""
    conn = get_connection()
    cursor = conn.cursor()

    # Tabel Users
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Tabel Posts (artikel)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            judul TEXT NOT NULL,
            isi TEXT NOT NULL,
            published BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    # Tabel Comments
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            isi TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    conn.commit()
    conn.close()
    print("[OK] Tabel berhasil dibuat!")


# ============================================
# 2. INSERT - Menambahkan Data
# ============================================

def insert_users():
    """Menambahkan data user (dengan parameter untuk mencegah SQL injection)"""
    conn = get_connection()
    cursor = conn.cursor()

    users_data = [
        ("Budi Santoso", "budi@mail.com", "password123", "admin"),
        ("Siti Rahayu", "siti@mail.com", "secret456", "user"),
        ("Ahmad Fauzi", "ahmad@mail.com", "pass789", "user"),
    ]

    for nama, email, password, role in users_data:
        try:
            cursor.execute(
                'INSERT INTO users (nama, email, password, role) VALUES (?, ?, ?, ?)',
                (nama, email, password, role)
            )
            print(f"  [OK] User '{nama}' ditambahkan")
        except sqlite3.IntegrityError:
            print(f"  [INFO] User '{email}' sudah ada, dilewati...")

    conn.commit()
    conn.close()


def insert_posts():
    """Menambahkan data artikel/post"""
    conn = get_connection()
    cursor = conn.cursor()

    posts_data = [
        (1, "Belajar Python Dasar", "Python adalah bahasa pemrograman yang mudah dipelajari..."),
        (1, "Flask Web Framework", "Flask adalah micro-framework untuk membuat web app dengan Python..."),
        (2, "Tutorial SQL", "SQL digunakan untuk mengelola database relasional..."),
    ]

    for user_id, judul, isi in posts_data:
        cursor.execute(
            'INSERT INTO posts (user_id, judul, isi) VALUES (?, ?, ?)',
            (user_id, judul, isi)
        )
        print(f"  [OK] Post '{judul}' ditambahkan")

    conn.commit()
    conn.close()


# ============================================
# 3. SELECT - Membaca Data
# ============================================

def select_all_users():
    """Mengambil semua user"""
    conn = get_connection()
    cursor = conn.cursor()

    print("\n--- SEMUA USER ---")
    cursor.execute('SELECT id, nama, email, role FROM users')
    rows = cursor.fetchall()

    for row in rows:
        # Akses kolom dengan nama (karena row_factory = sqlite3.Row)
        print(f"  ID:{row['id']} | {row['nama']} | {row['email']} | Role: {row['role']}")

    conn.close()


def select_with_filter():
    """Query dengan WHERE, LIKE, ORDER BY"""
    conn = get_connection()
    cursor = conn.cursor()

    # Filter berdasarkan role
    print("\n--- USER DENGAN ROLE 'admin' ---")
    cursor.execute("SELECT nama, email FROM users WHERE role = ?", ('admin',))
    for row in cursor.fetchall():
        print(f"  {row['nama']} - {row['email']}")

    # Pencarian dengan LIKE (fuzzy search)
    print("\n--- USER YANG NAMA NYA ADA 'BU' ---")
    cursor.execute("SELECT nama, email FROM users WHERE nama LIKE ?", ('%Bu%',))
    for row in cursor.fetchall():
        print(f"  {row['nama']} - {row['email']}")

    # Sorting (ORDER BY)
    print("\n--- USER DIURUTKAN MENURUT NAMA ---")
    cursor.execute("SELECT nama, email FROM users ORDER BY nama ASC")
    for row in cursor.fetchall():
        print(f"  {row['nama']} - {row['email']}")

    # LIMIT (batasi hasil)
    print("\n--- 2 USER PERTAMA ---")
    cursor.execute("SELECT nama, email FROM users LIMIT 2")
    for row in cursor.fetchall():
        print(f"  {row['nama']} - {row['email']}")

    conn.close()


def select_with_join():
    """Query dengan JOIN (gabungkan tabel)"""
    conn = get_connection()
    cursor = conn.cursor()

    print("\n--- POST DENGAN NAMA PENULIS (JOIN) ---")
    query = '''
        SELECT posts.judul, users.nama as penulis, posts.created_at
        FROM posts
        JOIN users ON posts.user_id = users.id
        ORDER BY posts.created_at DESC
    '''
    cursor.execute(query)
    for row in cursor.fetchall():
        print(f"  [{row['created_at']}] \"{row['judul']}\" oleh {row['penulis']}")

    # Count posts per user (GROUP BY)
    print("\n--- JUMLAH POST PER USER ---")
    query = '''
        SELECT users.nama, COUNT(posts.id) as jumlah_post
        FROM users
        LEFT JOIN posts ON users.id = posts.user_id
        GROUP BY users.id
    '''
    cursor.execute(query)
    for row in cursor.fetchall():
        print(f"  {row['nama']}: {row['jumlah_post']} post")

    conn.close()


# ============================================
# 4. UPDATE - Mengubah Data
# ============================================

def update_user():
    """Mengupdate data user"""
    conn = get_connection()
    cursor = conn.cursor()

    # Ubah role user tertentu
    cursor.execute(
        "UPDATE users SET role = ? WHERE email = ?",
        ('moderator', 'siti@mail.com')
    )
    print(f"\n[OK] Role '{cursor.rowcount}' baris diubah")

    conn.commit()
    conn.close()


# ============================================
# 5. DELETE - Menghapus Data
# ============================================

def delete_user():
    """Menghapus user (dan post-nya karena CASCADE)"""
    conn = get_connection()
    cursor = conn.cursor()

    # Hapus user dengan email tertentu
    cursor.execute("DELETE FROM users WHERE email = ?", ('ahmad@mail.com',))
    print(f"\n[OK] {cursor.rowcount} user dihapus (bersama post-nya)")

    conn.commit()
    conn.close()


# ============================================
# 6. TRANSAKSI (Atomic Operations)
# ============================================

def demo_transaksi():
    """Demo transaksi - semua berhasil atau semua gagal"""
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Tambah user baru
        cursor.execute(
            "INSERT INTO users (nama, email, password, role) VALUES (?, ?, ?, ?)",
            ("Dewi Lestari", "dewi@mail.com", "newpass123", "user")
        )
        new_user_id = cursor.lastrowid

        # Tambah post untuk user baru
        cursor.execute(
            "INSERT INTO posts (user_id, judul, isi) VALUES (?, ?, ?)",
            (new_user_id, "Hello dari Dewi!", "Ini adalah post pertama saya.")
        )

        conn.commit()
        print(f"\n[OK] Transaksi berhasil! User ID={new_user_id} + Post ditambahkan")

    except sqlite3.Error as e:
        conn.rollback()  # batalkan semua perubahan jika ada error
        print(f"\n[ERROR] Transaksi gagal: {e}")

    finally:
        conn.close()


# ============================================
# HELPER: Tampilkan Skema Database
# ============================================

def show_schema():
    """Menampilkan struktur tabel"""
    conn = get_connection()
    cursor = conn.cursor()

    print("\n--- STRUKTUR DATABASE ---")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()

    for table in tables:
        table_name = table['name']
        print(f"\n  Table: {table_name}")
        cursor.execute(f"PRAGMA table_info({table_name})")
        for col in cursor.fetchall():
            nullable = "NULL" if col['notnull'] == 0 else "NOT NULL"
            pk = " (PK)" if col['pk'] else ""
            print(f"    - {col['name']} ({col['type']}) {nullable}{pk}")

    conn.close()


# ============================================
# HELPER: Hapus Database (Reset)
# ============================================

def reset_database():
    """Hapus semua tabel untuk mulai dari awal"""
    import os
    if os.path.exists('demo.db'):
        os.remove('demo.db')
        print("[OK] Database direset!")


# ============================================
# JALANKAN DEMO
# ============================================

if __name__ == '__main__':
    print("=" * 45)
    print("   SQLite DATABASE - Demo Lengkap")
    print("=" * 45)

    # Reset database (hapus yang lama, buat baru)
    reset_database()

    # 1. Buat tabel
    print("\n[1] CREATE TABLE:")
    create_tables()

    # Tampilkan skema
    show_schema()

    # 2. Insert data
    print("\n[2] INSERT DATA:")
    insert_users()
    insert_posts()

    # 3. Select (baca) data - berbagai jenis query
    print("\n[3] SELECT DATA:")
    select_all_users()
    select_with_filter()
    select_with_join()

    # 4. Update data
    print("\n[4] UPDATE DATA:")
    update_user()
    select_all_users()  # lihat perubahan

    # 5. Delete data
    print("\n[5] DELETE DATA:")
    delete_user()
    select_all_users()  # lihat perubahan

    # 6. Transaksi
    print("\n[6] TRANSAKSI:")
    demo_transaksi()

    # Final state
    print("\n[FINAL] State database setelah semua operasi:")
    select_all_users()
    select_with_join()

    print("\n" + "=" * 45)
    print("   Demo selesai! File: demo.db")
    print("=" * 45)

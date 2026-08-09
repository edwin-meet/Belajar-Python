# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

# ============================================
# HALO DUNIA - Program Python Pertama Anda
# ============================================

print("=" * 40)
print("   SELAMAT DATANG DI PYTHON!")
print("=" * 40)

# --- print(): menampilkan output ke layar ---
print("\n[1] Fungsi print() digunakan untuk menampilkan teks")
print("    Ini adalah contoh pesan dari Python.")

# --- Variabel: wadah untuk menyimpan data ---
print("\n[2] Variabel")
nama = "Budi"          # String (teks)
umur = 25              # Integer (bilangan bulat)
tinggi_badan = 175.5   # Float (desimal)
is_student = True      # Boolean (True/False)

print(f"    Nama: {nama}")
print(f"    Umur: {umur} tahun")
print(f"    Tinggi: {tinggi_badan} cm")
print(f"    Apakah mahasiswa? {'Ya' if is_student else 'Tidak'}")

# --- Input dari user (dibagi komentar untuk latihan pertama) ---
# Uncomment baris di bawah ini setelah Anda paham konsepnya!
# nama_user = input("\nMasukkan nama Anda: ")
# print(f"Halo, {nama_user}! Selamat belajar Python!")

print("\n[OK] Program selesai!")

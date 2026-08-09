# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

# ============================================
# LATIHAN: Fungsi (Functions)
# ============================================

print("=" * 40)
print("   BELAJAR FUNGSI")
print("=" * 40)

# --- Contoh 1: Fungsi Dasar ---
def sapa(nama):
    """Menampilkan pesan sapaan"""
    return f"Halo, {nama}! Selamat datang di Python. 🐍"

print(sapa("Budi"))

# --- Contoh 2: Parameter Default ---
def pangkat(angka, exp=2):
    """Menghitung pangkat (default = kuadrat)"""
    return angka ** exp

print(f"\n📌 Pangkat:")
print(f"  5² = {pangkat(5)}")       # exp default = 2
print(f"  5³ = {pangkat(5, 3)}")   # exp = 3

# --- Contoh 3: Fungsi dengan *args (banyak argumen) ---
def hitung_total(*angka):
    """Menjumlahkan semua angka yang diberikan"""
    return sum(angka)

print(f"\n📌 Total:")
print(f"  1+2+3 = {hitung_total(1, 2, 3)}")
print(f"  10+20+30+40 = {hitung_total(10, 20, 30, 40)}")

# --- Contoh 4: Fungsi dengan **kwargs (keyword arguments) ---
def buat_profil(**data):
    """Membuat profil dari keyword arguments"""
    for key, value in data.items():
        print(f"  {key}: {value}")

print("\n📌 Profil:")
buat_profil(nama="Budi", umur=25, kota="Jakarta")

# --- Contoh 5: Lambda (Fungsi Anonim) ---
kuadrat = lambda x: x ** 2
genap   = lambda x: x % 2 == 0

print(f"\n📌 Lambda:")
print(f"  kuadrat(7) = {kuadrat(7)}")
print(f"  genap(4) = {genap(4)}")

# --- Contoh Praktis: Kalkulator Lengkap ---
print("\n" + "=" * 40)
print("   KALKULATOR LENGKAP")
print("=" * 40)

def kalkulator(a, operator, b):
    """Kalkulator dengan berbagai operasi"""
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b != 0:
            return a / b
        return "Error: Tidak bisa membagi dengan nol!"
    else:
        return "Operator tidak dikenali!"

# Test kalkulator
print(f"10 + 3 = {kalkulator(10, '+', 3)}")
print(f"10 - 3 = {kalkulator(10, '-', 3)}")
print(f"10 * 3 = {kalkulator(10, '*', 3)}")
print(f"10 / 3 = {kalkulator(10, '/', 3):.2f}")

# --- Contoh Praktis: Validasi Password ---
def validasi_password(password):
    """Cek kekuatan password"""
    hasil = []

    if len(password) >= 8:
        hasil.append("✅ Panjang ≥ 8 karakter")
    else:
        hasil.append("❌ Kurang dari 8 karakter")

    if any(c.isupper() for c in password):
        hasil.append("✅ Ada huruf besar")
    else:
        hasil.append("❌ Tidak ada huruf besar")

    if any(c.isdigit() for c in password):
        hasil.append("✅ Ada angka")
    else:
        hasil.append("❌ Tidak ada angka")

    return hasil

print("\n📌 Validasi Password:")
for pw in ["abc", "Hello123", "PYTHON"]:
    print(f"\nPassword: '{pw}'")
    for check in validasi_password(pw):
        print(f"  {check}")

# ============================================
# 🏋️ LATIHAN (Uncomment dan selesaikan!)
# ============================================

# def faktorial(n):
#     """Hitung faktorial dari n"""
#     # TODO: Implementasikan menggunakan rekursi atau loop
#     # 5! = 5 × 4 × 3 × 2 × 1 = 120
#     pass
#
# print(f"5! = {faktorial(5)}")

# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

# ============================================
# LATIHAN: Kondisional (if / elif / else)
# ============================================

print("=" * 40)
print("   SISTEM PENILAIAN AKADEMIK")
print("=" * 40)

# --- Contoh 1: Penilaian berdasarkan nilai angka ---
def cek_nilai(nilai):
    """Mengubah nilai angka menjadi huruf (A-E)"""
    if nilai >= 90:
        return "A"
    elif nilai >= 80:
        return "B"
    elif nilai >= 70:
        return "C"
    elif nilai >= 60:
        return "D"
    else:
        return "E"

# Test dengan beberapa nilai
test_nilai = [95, 82, 74, 58, 100]
for n in test_nilai:
    grade = cek_nilai(n)
    status = "✅ LULUS" if grade != "E" else "❌ TIDAK LULUS"
    print(f"Nilai {n} → Grade: {grade} | {status}")

# --- Contoh 2: Sistem Login Sederhana ---
print("\n" + "=" * 40)
print("   SISTEM LOGIN")
print("=" * 40)

def login(username, password):
    """Cek apakah username dan password benar"""
    if username == "admin" and password == "rahasia123":
        return "Login berhasil! Selamat datang, Admin 👋"
    elif username != "admin":
        return "Username tidak ditemukan! ❌"
    else:
        return "Password salah! ❌"

# Test login
print(login("admin", "rahasia123"))
print(login("user", "rahasia123"))
print(login("admin", "salah"))

# --- Contoh 3: Kalkulator BMI (Body Mass Index) ---
print("\n" + "=" * 40)
print("   KALKULATOR BMI")
print("=" * 40)

def hitung_bmi(berat_kg, tinggi_cm):
    """Hitung dan kategorikan BMI"""
    bmi = berat_kg / ((tinggi_cm / 100) ** 2)

    if bmi < 18.5:
        kategori = "Kurus"
    elif bmi < 25:
        kategori = "Normal ✅"
    elif bmi < 30:
        kategori = "Gemuk ⚠️"
    else:
        kategori = "Obesitas ❌"

    return round(bmi, 1), kategori

# Test BMI
print(f"BMI: {hitung_bmi(60, 170)}")   # Normal
print(f"BMI: {hitung_bmi(45, 170)}")   # Kurus
print(f"BMI: {hitung_bmi(85, 170)}")   # Obesitas

# --- Contoh 4: Ternary Operator (if-else dalam satu baris) ---
print("\n📌 Ternary Operator:")
umur = 20
status_umur = "Dewasa" if umur >= 18 else "Anak-anak"
print(f"Umur {umur} → {status_umur}")

# ============================================
# 🏋️ LATIHAN (Uncomment dan selesaikan!)
# ============================================

# def cek_bilangan(angka):
#     """Cek apakah angka positif, negatif, atau nol"""
#     # TODO: Implementasikan menggunakan if/elif/else
#     pass
#
# print(cek_bilangan(5))    # Positif
# print(cek_bilangan(-3))   # Negatif
# print(cek_bilangan(0))    # Nol

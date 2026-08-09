# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

# ============================================
# LATIHAN: Data Structures (List, Dict, Set)
# ============================================

print("=" * 40)
print("   BELAJAR DATA STRUCTURES")
print("=" * 40)

# --- Contoh 1: List Operations ---
print("\n📌 LIST:")
buah = ["Apel", "Mangga", "Jeruk"]
print(f"  Awal: {buah}")

buah.append("Pisang")       # tambah di akhir
print(f"  append('Pisang'): {buah}")

buah.insert(1, "Anggur")    # insert di index tertentu
print(f"  insert(1,'Anggur'): {buah}")

buah.remove("Mangga")       # hapus berdasarkan nilai
print(f"  remove('Mangga'): {buah}")

item_terakhir = buah.pop()  # hapus & return elemen terakhir
print(f"  pop(): '{item_terakhir}' → Sisa: {buah}")

# Slice (potongan list)
angka = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"\n  Slice:")
print(f"  angka[2:5]   = {angka[2:5]}")    # [2, 3, 4]
print(f"  angka[:3]    = {angka[:3]}")     # [0, 1, 2]
print(f"  angka[-3:]   = {angka[-3:]}")    # [7, 8, 9]
print(f"  angka[::2]   = {angka[::2]}")    # [0, 2, 4, 6, 8]

# List Comprehension
genap = [x for x in range(20) if x % 2 == 0]
print(f"\n  Genap (0-19): {genap}")


# --- Contoh 2: Dictionary Operations ---
print("\n📌 DICTIONARY:")
mahasiswa = {
    "nama": "Budi Santoso",
    "nim": "2024001",
    "jurusan": "Informatika",
    "ipk": 3.75
}

# Akses data
print(f"  Nama: {mahasiswa['nama']}")
print(f"  IPK: {mahasiswa.get('ipk')}")
print(f"  Alamat (belum ada): {mahasiswa.get('alamat', 'N/A')}")

# Menambah & mengubah
mahasiswa["semester"] = 6
mahasiswa["ipk"] = 3.80

# Loop dictionary
print("\n  Data Mahasiswa:")
for key, value in mahasiswa.items():
    print(f"    {key}: {value}")

# Dictionary Comprehension
kuadrat_dict = {x: x**2 for x in range(6)}
print(f"\n  Kuadrat dict: {kuadrat_dict}")


# --- Contoh 3: Set Operations ---
print("\n📌 SET:")
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print(f"  A = {A}")
print(f"  B = {B}")
print(f"  Union (A | B)     = {A | B}")       # gabung semua
print(f"  Intersection (A & B) = {A & B}")    # irisan
print(f"  Difference (A - B) = {A - B}")      # A tanpa B

# Hapus duplikat dari list
data_kotor = [1, 2, 2, 3, 3, 3, 4]
unik = list(set(data_kotor))
print(f"\n  Hapus duplikat: {data_kotor} → {unik}")


# --- Contoh Praktis: Kontak Manager ---
print("\n" + "=" * 40)
print("   KONTAK MANAGER")
print("=" * 40)

kontak = {}  # dictionary kosong

def tambah_kontak(nama, telepon):
    if nama in kontak:
        print(f"  ⚠️ '{nama}' sudah ada! Data diperbarui.")
    kontak[nama] = telepon
    print(f"  ✅ Kontak '{nama}' tersimpan.")

def cari_kontak(nama):
    if nama in kontak:
        return f"  📞 {nama}: {kontak[nama]}"
    # Pencarian partial (fuzzy)
    matches = [n for n in kontak if nama.lower() in n.lower()]
    if matches:
        print(f"  🔍 Ditemukan:")
        for m in matches:
            print(f"    📞 {m}: {kontak[m]}")
        return None
    return f"  ❌ '{nama}' tidak ditemukan."

def tampilkan_semua():
    if not kontak:
        print("  📋 Daftar kosong.")
        return
    print("\n  📋 DAFTAR KONTAK:")
    for nama, telepon in kontak.items():
        print(f"    {nama}: {telepon}")

# Test Kontak Manager
tambah_kontak("Budi", "08123456789")
tambah_kontak("Siti", "08987654321")
tambah_kontak("Ahmad", "08765432109")
tampilkan_semua()
print(cari_kontak("Budi"))
print(cari_kontak("bu"))       # partial search
print(cari_kontak("Andi"))     # tidak ditemukan


# ============================================
# 🏋️ LATIHAN (Uncomment dan selesaikan!)
# ============================================

# def hitung_frekuensi(teks):
#     """Hitung frekuensi setiap kata dalam teks"""
#     # TODO: Gunakan dictionary untuk menyimpan frekuensi
#     # Contoh: "apel mangga apel jeruk mangga apel"
#     # Output: {'apel': 3, 'mangga': 2, 'jeruk': 1}
#     pass
#
# print(hitung_frekuensi("apel mangga apel jeruk"))

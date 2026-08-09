# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

# ============================================
# LATIHAN: Perulangan (for / while)
# ============================================

print("=" * 40)
print("   BELAJAR PERULANGAN")
print("=" * 40)

# --- Contoh 1: For Loop dengan range() ---
print("\n📌 For Loop - Menghitung 1 sampai 10:")
for i in range(1, 11):
    print(f"  {i}", end=" ")
print()  # newline

# --- Contoh 2: Iterasi List ---
print("\n📌 Iterasi List:")
buah = ["Apel", "Mangga", "Jeruk", "Pisang"]
for idx, item in enumerate(buah):
    print(f"  {idx + 1}. {item}")

# --- Contoh 3: While Loop - Hitung Mundur ---
print("\n📌 While Loop - Hitung Mundur:")
countdown = 5
while countdown > 0:
    print(f"  {countdown}...", end=" ")
    countdown -= 1
print("GO! 🚀")

# --- Contoh 4: Break dan Continue ---
print("\n📌 Break & Continue - Angka ganjil sampai 15:")
for i in range(1, 20):
    if i > 15:
        break          # berhenti jika lebih dari 15
    if i % 2 == 0:
        continue       # lewati angka genap
    print(f"  {i}", end=" ")
print()

# --- Contoh 5: Nested Loop (Loop Bersarang) - Tabel Perkalian ---
print("\n📌 Tabel Perkalian:")
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i*j:4}", end="")
    print()

# --- Contoh 6: List Comprehension (Cara Pythonic) ---
print("\n📌 List Comprehension:")
kuadrat = [x**2 for x in range(10)]
genap   = [x for x in range(20) if x % 2 == 0]

print(f"Kuadrat: {kuadrat}")
print(f"Genap:   {genap}")

# --- Contoh Praktis: Program Tabung Sederhana ---
print("\n" + "=" * 40)
print("   PROGRAM TABUNG SEDERHANA")
print("=" * 40)

saldo = 1_000_000  # 1 juta rupiah (bawah = thousands separator)
print(f"Saldo awal: Rp{saldo:,}")

transaksi = [
    ("deposit", 500_000),
    ("withdraw", 200_000),
    ("deposit", 300_000),
    ("withdraw", 100_000),
]

for jenis, jumlah in transaksi:
    if jenis == "deposit":
        saldo += jumlah
        print(f"  ✅ Deposit: Rp{jumlah:,} → Saldo: Rp{saldo:,}")
    elif jenis == "withdraw":
        if jumlah <= saldo:
            saldo -= jumlah
            print(f"  💸 Withdraw: Rp{jumlah:,} → Saldo: Rp{saldo:,}")
        else:
            print(f"  ❌ Saldo tidak cukup!")

print(f"\nSaldo akhir: Rp{saldo:,}")

# ============================================
# 🏋️ LATIHAN (Uncomment dan selesaikan!)
# ============================================

# def fibonacci(n):
#     """Generate deret Fibonacci sebanyak n suku"""
#     # TODO: Implementasikan menggunakan while loop
#     # Deret: 0, 1, 1, 2, 3, 5, 8, 13, ...
#     pass
#
# print(fibonacci(10))

# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
NUMPY - Komputasi Numerik dengan Python
============================================
Jalankan: python 01_numpy_basics.py
Instalasi: pip install numpy
"""

import numpy as np

print("=" * 50)
print("   NUMPY - KOMPUTASI NUMERIK")
print("=" * 50)


# ============================================
# 1. MEMBUAT ARRAY NUMPY
# ============================================

print("\n" + "=" * 40)
print("[1] MEMBUAT ARRAY")
print("=" * 40)

# Dari list Python biasa
arr = np.array([1, 2, 3, 4, 5])
print(f"\nArray dari list: {arr}")
print(f"  Tipe: {type(arr)}")
print(f"  dtype (tipe data): {arr.dtype}")

# Array khusus
zeros_arr = np.zeros((3, 3))
ones_arr = np.ones((2, 4))
random_arr = np.random.rand(3, 3)

print(f"\nArray nol (3x3):\n{zeros_arr}")
print(f"\nArray satu (2x4):\n{ones_arr}")
print(f"\nRandom (0-1) (3x3):\n{np.round(random_arr, 2)}")

# Range dan linspace
range_arr = np.arange(0, 20, 2)       # [0, 2, 4, ..., 18]
linspace_arr = np.linspace(0, 1, 6)   # 6 titik dari 0 ke 1

print(f"\narange(0, 20, 2): {range_arr}")
print(f"linspace(0, 1, 6): {linspace_arr}")

# Identity matrix (matriks identitas)
identity = np.eye(3)
print(f"\nIdentity matrix (3x3):\n{identity}")


# ============================================
# 2. PROPERTI ARRAY
# ============================================

print("\n" + "=" * 40)
print("[2] PROPERTI ARRAY")
print("=" * 40)

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(f"\nMatriks:\n{matrix}")
print(f"  shape (baris, kolom): {matrix.shape}")
print(f"  ndim (jumlah dimensi): {matrix.ndim}")
print(f"  size (total elemen): {matrix.size}")
print(f"  dtype: {matrix.dtype}")
print(f"  nbytes (ukuran memori): {matrix.nbytes} bytes")


# ============================================
# 3. INDEXING & SLICING
# ============================================

print("\n" + "=" * 40)
print("[3] INDEXING & SLICING")
print("=" * 40)

data = np.array([10, 20, 30, 40, 50])

print(f"\nArray: {data}")
print(f"  data[0]:    {data[0]}")       # elemen pertama
print(f"  data[-1]:   {data[-1]}")      # elemen terakhir
print(f"  data[1:4]:  {data[1:4]}")     # slice (index 1-3)
print(f"  data[:3]:   {data[:3]}")      # 3 elemen pertama
print(f"  data[2::2]: {data[2::2]}")    # mulai index 2, step 2

# Boolean indexing (filter)
print(f"\nBoolean indexing:")
print(f"  data[data > 25]: {data[data > 25]}")   # elemen > 25
print(f"  data[data % 10 == 0]: {data[data % 10 == 0]}")  # kelipatan 10

# Matriks 2D indexing
print(f"\nMatriks:\n{matrix}")
print(f"  matrix[0, :]:   {matrix[0, :]}")    # baris pertama
print(f"  matrix[:, 1]:   {matrix[:, 1]}")    # kolom kedua
print(f"  matrix[1:, 1:]:\n{matrix[1:, 1:]}") # sub-matriks


# ============================================
# 4. OPERASI ARITMATIKA (VEKTORISASI)
# ============================================

print("\n" + "=" * 40)
print("[4] OPERASI ARITMATIKA - Vektorisasi!")
print("=" * 40)

a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

print(f"a = {a}")
print(f"b = {b}")
print(f"\na + b = {a + b}")          # [6, 8, 10, 12]
print(f"a * b = {a * b}")           # [5, 12, 21, 32] (element-wise)
print(f"a ** 2 = {a ** 2}")         # [1, 4, 9, 16]
print(f"a / 2 = {a / 2}")          # [0.5, 1.0, 1.5, 2.0]

# Fungsi matematika
print(f"\nFungsi matematika:")
print(f"  np.sqrt(a)   = {np.sqrt(a)}")    # akar kuadrat
print(f"  np.exp(a)    = {np.round(np.exp(a), 2)}")  # eksponensial
print(f"  np.log(b)    = {np.round(np.log(b), 2)}")  # natural log
print(f"  np.sin(a)    = {np.round(np.sin(a), 2)}")  # sinus


# ============================================
# 5. STATISTIK DASAR
# ============================================

print("\n" + "=" * 40)
print("[5] STATISTIK DASAR")
print("=" * 40)

data_stats = np.array([10, 20, 30, 40, 50, 60, 70, 80])

print(f"\nData: {data_stats}")
print(f"  mean (rata-rata):   {data_stats.mean()}")
print(f"  median:             {np.median(data_stats)}")
print(f"  std (standar deviasi): {data_stats.std():.2f}")
print(f"  variance:           {data_stats.var():.2f}")
print(f"  min:                {data_stats.min()}")
print(f"  max:                {data_stats.max()}")
print(f"  sum:                {data_stats.sum()}")
print(f"  percentile 25%:     {np.percentile(data_stats, 25)}")
print(f"  percentile 75%:     {np.percentile(data_stats, 75)}")


# ============================================
# 6. MATRIX OPERATIONS (Aljabar Linear)
# ============================================

print("\n" + "=" * 40)
print("[6] ALJABAR LINEAR - Matrix Operations")
print("=" * 40)

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(f"\nMatriks A:\n{A}")
print(f"Matriks B:\n{B}")

# Matrix multiplication (bukan element-wise!)
C = A @ B  # atau np.dot(A, B)
print(f"\nA @ B (matrix multiply):\n{C}")

# Transpose
print(f"\nA.T (transpose):\n{A.T}")

# Inverse matrix
try:
    inv_A = np.linalg.inv(A)
    print(f"inv(A) (inverse):\n{np.round(inv_A, 4)}")
except np.linalg.LinAlgError:
    print("Matriks tidak bisa di-invers (singular)")

# Determinan
det_A = np.linalg.det(A)
print(f"\ndet(A): {det_A:.2f}")

# Eigenvalues & eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(A)
print(f"Eigenvalues: {np.round(eigenvalues, 4)}")


# ============================================
# 7. RESHAPING & BROADCASTING
# ============================================

print("\n" + "=" * 40)
print("[7] RESHAPING & BROADCASTING")
print("=" * 40)

# Reshaping
arr = np.arange(1, 13)  # [1, 2, 3, ..., 12]
print(f"\nArray original: {arr}")
print(f"Shape: {arr.shape}")

reshaped_3x4 = arr.reshape(3, 4)
print(f"\nReshape ke 3x4:\n{reshaped_3x4}")

reshaped_2x2x3 = arr.reshape(2, 2, 3)
print(f"Shape setelah reshape: {reshaped_2x2x3.shape}")

# Broadcasting (operasi antar array berbeda ukuran)
matrix = np.array([[1, 2, 3], [4, 5, 6]])
vector = np.array([10, 20, 30])

print(f"\nMatrix:\n{matrix}")
print(f"Vector: {vector}")
print(f"\nMatrix + Vector (broadcasting):\n{matrix + vector}")


# ============================================
# 8. RANDOM DATA GENERATION
# ============================================

print("\n" + "=" * 40)
print("[8] RANDOM DATA GENERATION")
print("=" * 40)

np.random.seed(42)  # seed untuk reproducibility (hasil sama setiap kali)

# Distribusi normal (bell curve)
normal_data = np.random.normal(loc=100, scale=15, size=1000)
print(f"\nDistribusi Normal (mean=100, std=15):")
print(f"  Actual mean: {normal_data.mean():.2f}")
print(f"  Actual std:  {normal_data.std():.2f}")

# Distribusi uniform
uniform_data = np.random.uniform(low=0, high=100, size=100)
print(f"\nDistribusi Uniform (0-100):")
print(f"  Sample: {np.round(uniform_data[:5], 2)}")

# Integer random
int_random = np.random.randint(1, 100, size=10)
print(f"\nInteger Random (1-99): {int_random}")

# Shuffle data
original = np.array([1, 2, 3, 4, 5])
np.random.shuffle(original)
print(f"\nShuffle [1,2,3,4,5]: {original}")


# ============================================
# 9. PERFORMA: NumPy vs List Python Biasa
# ============================================

print("\n" + "=" * 40)
print("[9] BANDINGKAN KECEPATAN")
print("=" * 40)

import time

size = 1_000_000  # 1 juta elemen

# List Python biasa
start = time.time()
list_data = list(range(size))
result_list = [x ** 2 for x in list_data]
time_list = time.time() - start

# NumPy array
start = time.time()
np_data = np.arange(size)
result_np = np_data ** 2
time_np = time.time() - start

print(f"\nOperasi: kuadrat {size:,} elemen")
print(f"  List Python: {time_list:.4f} detik")
print(f"  NumPy:       {time_np:.4f} detik")
print(f"  NumPy {time_list/time_np:.0f}x lebih cepat!")


# ============================================
# 10. CONTOH PRAKTIS: Analisis Data Sederhana
# ============================================

print("\n" + "=" * 40)
print("[10] CONTOH PRAKTIS - Analisis Data")
print("=" * 40)

# Simulasi data penjualan harian selama 30 hari
np.random.seed(42)
hari = np.arange(1, 31)
penjualan = np.random.normal(loc=5000, scale=1000, size=30)
penjualan = np.maximum(penjualan, 0)  # pastikan tidak negatif

print(f"\nData Penjualan (30 hari):")
print(f"  Mean:         Rp {penjualan.mean():,.0f}")
print(f"  Median:       Rp {np.median(penjualan):,.0f}")
print(f"  Std Deviasi:  Rp {penjualan.std():,.0f}")
print(f"  Min:          Rp {penjualan.min():,.0f} (hari ke-{np.argmin(penjualan)+1})")
print(f"  Max:          Rp {penjualan.max():,.0f} (hari ke-{np.argmax(penjualan)+1})")

# Moving average (rata-rata bergerak 7 hari)
window = 7
moving_avg = np.convolve(penjualan, np.ones(window)/window, mode='valid')
print(f"\nMoving Average ({window}-day):")
print(f"  Hari ke-{window}: Rp {moving_avg[0]:,.0f}")
print(f"  Terakhir:     Rp {moving_avg[-1]:,.0f}")

# Z-score (deteksi outlier)
z_scores = np.abs((penjualan - penjualan.mean()) / penjualan.std())
outliers = hari[z_scores > 2]
if len(outliers) > 0:
    print(f"\nOutlier (z-score > 2): Hari ke-{', '.join(map(str, outliers))}")
else:
    print(f"\nTidak ada outlier signifikan.")


# ============================================
# SELESAI
# ============================================

print("\n" + "=" * 50)
print("   NumPy Demo Selesai!")
print("=" * 50)

# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
PANDAS - Manipulasi & Analisis Data
============================================
Jalankan: python 02_pandas_dataframes.py
Instalasi: pip install pandas numpy
"""

import pandas as pd
import numpy as np

print("=" * 50)
print("   PANDAS - MANIPULASI & ANALISIS DATA")
print("=" * 50)


# ============================================
# 1. MEMBUAT DATAFRAME
# ============================================

print("\n" + "=" * 40)
print("[1] MEMBUAT DATAFRAME")
print("=" * 40)

# Dari dictionary
data = {
    'nama': ['Budi', 'Siti', 'Ahmad', 'Dewi', 'Eko', 'Fani'],
    'umur': [25, 30, 35, 28, 42, 31],
    'gaji': [5_000_000, 7_000_000, 9_000_000, 6_000_000, 12_000_000, 8_000_000],
    'departemen': ['IT', 'HR', 'IT', 'Finance', 'IT', 'Marketing'],
    'kota': ['Jakarta', 'Bandung', 'Jakarta', 'Surabaya', 'Jakarta', 'Medan']
}

df = pd.DataFrame(data)

print("\n📋 DataFrame - Data Karyawan:")
print(df.to_string(index=False))  # tanpa index untuk tampilan bersih

# Info struktur data
print(f"\n📊 Info Struktur:")
print(f"  Shape: {df.shape[0]} baris x {df.shape[1]} kolom")
print(f"  Kolom: {list(df.columns)}")


# ============================================
# 2. EXPLORATORY DATA ANALYSIS (EDA)
# ============================================

print("\n" + "=" * 40)
print("[2] EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 40)

# Lihat beberapa baris pertama/terakhir
print(f"\n📌 head() - 3 baris pertama:")
print(df.head(3).to_string(index=False))

# Statistik deskriptif (hanya kolom numerik)
print(f"\n📌 describe() - Statistik Deskriptif:")
print(df.describe().round(2))

# Info tipe data & missing values
print(f"\n📌 info():")
print(f"  nama:         {df['nama'].dtype} ({df['nama'].notna().sum()} non-null)")
print(f"  umur:         {df['umur'].dtype} ({df['umur'].notna().sum()} non-null)")
print(f"  gaji:         {df['gaji'].dtype} ({df['gaji'].notna().sum()} non-null)")


# ============================================
# 3. INDEXING & SELECTION
# ============================================

print("\n" + "=" * 40)
print("[3] INDEXING & SELECTION")
print("=" * 40)

# Akses kolom tunggal (menghasilkan Series)
print(f"\n📌 Satu kolom (Series):")
print(df['nama'].to_string())

# Akses banyak kolom (menghasilkan DataFrame)
print(f"\n📌 Banyak kolom:")
print(df[['nama', 'gaji']].head(3).to_string(index=False))

# Filter baris berdasarkan kondisi
print(f"\n📌 Filter: gaji > 7.000.000")
high_salary = df[df['gaji'] > 7_000_000]
print(high_salary[['nama', 'gaji']].to_string(index=False))

# Kondisi ganda (gunakan & untuk AND, | untuk OR)
print(f"\n📌 Filter: IT DAN gaji > 6.000.000")
it_high = df[(df['departemen'] == 'IT') & (df['gaji'] > 6_000_000)]
print(it_high[['nama', 'departemen', 'gaji']].to_string(index=False))

# loc - label-based indexing
print(f"\n📌 loc[baris, kolom]:")
print(f"  df.loc[0, 'nama'] = {df.loc[0, 'nama']}")

# iloc - position-based indexing
print(f"\n📌 iloc[pos_baris, pos_kolom]:")
print(df.iloc[:3, :3].to_string(index=False))  # 3 baris pertama, 3 kolom pertama


# ============================================
# 4. MANIPULASI DATA
# ============================================

print("\n" + "=" * 40)
print("[4] MANIPULASI DATA")
print("=" * 40)

# Tambah kolom baru (feature engineering)
df['gaji_per_jam'] = df['gaji'] / 173  # asumsi 173 jam kerja/bulan
df['kategori_gaji'] = pd.cut(
    df['gaji'],
    bins=[0, 6_000_000, 9_000_000, float('inf')],
    labels=['Rendah', 'Sedang', 'Tinggi']
)

print(f"\n📌 Kolom baru ditambahkan:")
print(df[['nama', 'gaji_per_jam', 'kategori_gaji']].to_string(index=False))

# Rename kolom
df_renamed = df.rename(columns={
    'nama': 'Nama_Karyawan',
    'departemen': 'Divisi'
})
print(f"\n📌 Kolom di-rename:")
print(f"  Sebelum: {list(df.columns)}")
print(f"  Sesudah: {list(df_renamed.columns)}")

# Sort data
df_sorted = df.sort_values('gaji', ascending=False)
print(f"\n📌 Sort by gaji (descending):")
print(df_sorted[['Nama_Karyawan' if 'Nama_Karyawan' in df_sorted.columns else 'nama', 'gaji']].head(3).to_string(index=False))


# ============================================
# 5. HANDLING MISSING DATA
# ============================================

print("\n" + "=" * 40)
print("[5] HANDLING MISSING DATA")
print("=" * 40)

# Buat DataFrame dengan missing values
df_missing = pd.DataFrame({
    'nama': ['Budi', 'Siti', None, 'Dewi', 'Eko'],
    'umur': [25, None, 35, 28, None],
    'gaji': [5_000_000, 7_000_000, None, 6_000_000, 12_000_000]
})

print(f"\n📌 DataFrame dengan missing values:")
print(df_missing.to_string(index=False))

# Cek missing values
null_counts = df_missing.isnull().sum()
print(f"\n📌 Jumlah null per kolom:")
for col, count in null_counts.items():
    if count > 0:
        print(f"  {col}: {count} null")

# Opsi 1: Hapus baris dengan missing data
df_dropped = df_missing.dropna()
print(f"\n📌 Setelah dropna(): {len(df_dropped)} baris (dari {len(df_missing)})")

# Opsi 2: Isi dengan nilai tertentu (imputation)
df_filled = df_missing.copy()
df_filled['umur'] = df_filled['umur'].fillna(df_filled['umur'].median())
df_filled['nama'] = df_filled['nama'].fillna('Tidak Diketahui')
print(f"\n📌 Setelah fillna():")
print(df_filled.to_string(index=False))


# ============================================
# 6. GROUPBY & AGGREGATIONS
# ============================================

print("\n" + "=" * 40)
print("[6] GROUPBY - Analisis Per Kelompok")
print("=" * 40)

# Group by departemen, hitung rata-rata gaji
dept_stats = df.groupby('departemen')['gaji'].agg(['mean', 'min', 'max', 'count'])
print(f"\n📌 Statistik per Departemen:")
print(dept_stats.round(2).to_string())

# Multiple aggregations dengan nama custom
dept_summary = df.groupby('departemen').agg(
    rata_rata_gaji=('gaji', 'mean'),
    gaji_tertinggi=('gaji', 'max'),
    jumlah_karyawan=('nama', 'count'),
    rata_rata_umur=('umur', 'mean')
).round(2)

print(f"\n📌 Ringkasan per Departemen:")
print(dept_summary.to_string())

# Filter group (hanya departemen dengan >= 2 karyawan)
large_depts = df.groupby('departemen').filter(lambda x: len(x) >= 2)
print(f"\n📌 Departemen dengan >= 2 karyawan: {len(large_depts)} baris")


# ============================================
# 7. PIVOT TABLE & CROSSTAB
# ============================================

print("\n" + "=" * 40)
print("[7] PIVOT TABLE & CROSSTAB")
print("=" * 40)

# Pivot table (seperti di Excel)
pivot = df.pivot_table(
    values='gaji',
    index='departemen',
    columns='kota',
    aggfunc='mean',
    fill_value=0  # isi NaN dengan 0
).round(2)

print(f"\n📌 Pivot Table - Rata-rata Gaji (Departemen x Kota):")
print(pivot.to_string())

# Cross tabulation
crosstab = pd.crosstab(df['departemen'], df['kota'])
print(f"\n📌 Crosstab - Jumlah Karyawan:")
print(crosstab.to_string())


# ============================================
# 8. APPLY & LAMBDA (Custom Functions)
# ============================================

print("\n" + "=" * 40)
print("[8] APPLY & LAMBDA")
print("=" * 40)

# Apply function ke setiap baris
df['bonus'] = df['gaji'].apply(
    lambda x: x * 0.2 if x > 10_000_000 else (x * 0.15 if x > 7_000_000 else x * 0.1)
)

print(f"\n📌 Bonus berdasarkan gaji:")
print(df[['nama', 'gaji', 'bonus']].to_string(index=False))

# Vectorized operation (lebih cepat dari apply!)
df['gaji_miliar'] = df['gaji'] / 1_000_000_000
print(f"\n📌 Gaji dalam miliar:")
print(df[['nama', 'gaji_miliar']].to_string(index=False))


# ============================================
# 9. MERGE & JOIN (Gabungkan DataFrame)
# ============================================

print("\n" + "=" * 40)
print("[9] MERGE & JOIN")
print("=" * 40)

# Dua DataFrame terpisah
df_karyawan = pd.DataFrame({
    'id': [1, 2, 3],
    'nama': ['Budi', 'Siti', 'Ahmad']
})

df_gaji = pd.DataFrame({
    'id': [1, 2, 4],
    'gaji': [5_000_000, 7_000_000, 9_000_000]
})

print(f"\n📌 df_karyawan:")
print(df_karyawan.to_string(index=False))
print(f"\n📌 df_gaji:")
print(df_gaji.to_string(index=False))

# Inner join (hanya yang ada di kedua tabel)
inner = pd.merge(df_karyawan, df_gaji, on='id', how='inner')
print(f"\n📌 INNER JOIN ({len(inner)} baris):")
print(inner.to_string(index=False))

# Left join (semua dari kiri)
left = pd.merge(df_karyawan, df_gaji, on='id', how='left')
print(f"\n📌 LEFT JOIN ({len(left)} baris):")
print(left.to_string(index=False))


# ============================================
# 10. TIME SERIES ANALYSIS
# ============================================

print("\n" + "=" * 40)
print("[10] TIME SERIES ANALYSIS")
print("=" * 40)

# Buat data time series (penjualan harian selama 90 hari)
np.random.seed(42)
dates = pd.date_range('2024-01-01', periods=90, freq='D')
sales_data = pd.DataFrame({
    'tanggal': dates,
    'penjualan': np.random.normal(loc=5_000_000, scale=1_000_000, size=90).cumsum()
})

# Set tanggal sebagai index
sales_data.set_index('tanggal', inplace=True)
sales_data['penjualan'] = sales_data['penjualan'].clip(lower=0)  # pastikan tidak negatif

print(f"\n📌 Data Penjualan (90 hari):")
print(sales_data.head(5).to_string())

# Resampling (ubah frekuensi)
monthly_avg = sales_data.resample('ME').mean()  # ME = Month End
print(f"\n📌 Rata-rata Bulanan:")
print(monthly_avg.round(2).to_string())

# Rolling window (moving average 7 hari)
sales_data['ma_7'] = sales_data['penjualan'].rolling(window=7).mean()
print(f"\n📌 Moving Average 7-hari (contoh):")
print(sales_data[['penjualan', 'ma_7']].tail(10).round(2).to_string())


# ============================================
# 11. MENYIMPAN DATA KE FILE
# ============================================

print("\n" + "=" * 40)
print("[11] EXPORT DATA")
print("=" * 40)

# Simpan ke CSV (tidak benar-benar disimpan untuk demo ini)
print(f"\n📌 Perintah export:")
print(f"  df.to_csv('data_karyawan.csv', index=False)")
print(f"  df.to_excel('data_karyawan.xlsx', index=False)")
print(f"  df.to_json('data_karyawan.json')")

# Simpan untuk demo (akan dibuat di folder yang sama)
df.to_csv('demo_data.csv', index=False)
print(f"\n[OK] File 'demo_data.csv' berhasil dibuat!")


# ============================================
# SELESAI
# ============================================

print("\n" + "=" * 50)
print("   Pandas Demo Selesai!")
print("=" * 50)

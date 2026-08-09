# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
VISUALISASI DATA - Matplotlib & Seaborn
============================================
Jalankan: python 03_visualization.py
Instalasi: pip install matplotlib seaborn numpy pandas
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Konfigurasi tampilan
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

print("=" * 50)
print("   VISUALISASI DATA - Matplotlib & Seaborn")
print("=" * 50)


# ============================================
# PERSIAPAN DATA DEMO
# ============================================

np.random.seed(42)

# Data karyawan (untuk visualisasi kategorikal)
df = pd.DataFrame({
    'nama': ['Budi', 'Siti', 'Ahmad', 'Dewi', 'Eko', 'Fani', 'Gita', 'Hadi'],
    'umur': [25, 30, 35, 28, 42, 31, 27, 38],
    'gaji': [5_000_000, 7_000_000, 9_000_000, 6_000_000, 12_000_000, 8_000_000, 5_500_000, 10_000_000],
    'departemen': ['IT', 'HR', 'IT', 'Finance', 'IT', 'Marketing', 'HR', 'IT'],
    'skor_kepuasan': [4.2, 3.8, 4.5, 3.5, 4.8, 4.0, 3.9, 4.6]
})
df['gaji_juta'] = df['gaji'] / 1e6  # Gaji dalam juta (untuk seaborn yang butuh kolom eksis)

# Data time series (penjualan bulanan)
months = pd.date_range('2024-01', periods=24, freq='MS')
sales_trend = pd.DataFrame({
    'bulan': months,
    'penjualan': np.random.normal(50_000_000, 10_000_000, 24).cumsum() + 100_000_000,
    'biaya': np.random.normal(30_000_000, 5_000_000, 24).cumsum() + 50_000_000
})


# ============================================
# 1. LINE CHART (Grafik Garis)
# ============================================

print("\n[1] Line Chart - Tren Penjualan")

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(sales_trend['bulan'], sales_trend['penjualan'],
        label='Penjualan', linewidth=2, marker='o', markersize=4)
ax.plot(sales_trend['bulan'], sales_trend['biaya'],
        label='Biaya', linewidth=2, linestyle='--', marker='s', markersize=4)

# Moving average (smoothed line)
ma = sales_trend['penjualan'].rolling(window=3).mean()
ax.plot(sales_trend['bulan'], ma,
        label='Moving Avg (3 bulan)', linewidth=2, alpha=0.5)

ax.set_title('Tren Penjualan vs Biaya (24 Bulan)', fontsize=16, fontweight='bold')
ax.set_xlabel('Bulan', fontsize=12)
ax.set_ylabel('Rupiah', fontsize=12)
ax.legend(loc='upper left')
ax.grid(True, alpha=0.3)

# Format y-axis sebagai Rupiah
import matplotlib.ticker as ticker
ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'Rp {x/1e6:.0f}M'))

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('demo_line_chart.png', dpi=100, bbox_inches='tight')
print(f"  [OK] Grafik disimpan ke 'demo_line_chart.png'")
plt.close()


# ============================================
# 2. BAR CHART (Grafik Batang)
# ============================================

print("[2] Bar Chart - Gaji per Departemen")

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Bar chart: rata-rata gaji per departemen
dept_avg = df.groupby('departemen')['gaji'].mean()
colors = sns.color_palette("husl", len(dept_avg))
axes[0].bar(dept_avg.index, dept_avg.values / 1e6, color=colors)
axes[0].set_title('Rata-rata Gaji per Departemen', fontweight='bold')
axes[0].set_ylabel('Gaji (Juta Rupiah)')
axes[0].tick_params(axis='x', rotation=45)

# Horizontal bar chart: gaji individual
top_employees = df.nlargest(8, 'gaji')
axes[1].barh(top_employees['nama'], top_employees['gaji'] / 1e6, color=sns.color_palette("coolwarm", 8))
axes[1].set_title('Gaji Individual (Juta Rupiah)', fontweight='bold')
axes[1].set_xlabel('Gaji (Juta Rupiah)')

plt.tight_layout()
plt.savefig('demo_bar_chart.png', dpi=100, bbox_inches='tight')
print(f"  [OK] Grafik disimpan ke 'demo_bar_chart.png'")
plt.close()


# ============================================
# 3. SCATTER PLOT (Grafik Scatter)
# ============================================

print("[3] Scatter Plot - Umur vs Gaji")

fig, ax = plt.subplots(figsize=(10, 6))

scatter = ax.scatter(
    df['umur'], df['gaji'] / 1e6,
    c=df['skor_kepuasan'],           # warna berdasarkan kepuasan
    s=df['gaji'] / 500_000,          # ukuran berdasarkan gaji
    cmap='viridis',                  # color map
    alpha=0.7,                       # transparansi
    edgecolors='black',              # border hitam
    linewidth=2
)

# Tambahkan label nama di setiap titik
for _, row in df.iterrows():
    ax.annotate(row['nama'], (row['umur'], row['gaji']/1e6),
                textcoords="offset points", xytext=(8, 5), fontsize=9)

ax.set_title('Umur vs Gaji (warna = kepuasan, ukuran = gaji)', fontweight='bold')
ax.set_xlabel('Umur (tahun)')
ax.set_ylabel('Gaji (Juta Rupiah)')

# Colorbar
cbar = plt.colorbar(scatter)
cbar.set_label('Skor Kepuasan', rotation=270, labelpad=20)

plt.tight_layout()
plt.savefig('demo_scatter.png', dpi=100, bbox_inches='tight')
print(f"  [OK] Grafik disimpan ke 'demo_scatter.png'")
plt.close()


# ============================================
# 4. HISTOGRAM & KDE (Distribusi Data)
# ============================================

print("[4] Histogram - Distribusi Gaji")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histogram biasa
axes[0].hist(df['gaji'] / 1e6, bins=15, edgecolor='black', alpha=0.7)
axes[0].set_title('Distribusi Gaji (Histogram)', fontweight='bold')
axes[0].set_xlabel('Gaji (Juta Rupiah)')
axes[0].set_ylabel('Frekuensi')

# Histogram dengan KDE (Kernel Density Estimate - garis smooth)
sns.histplot(df['gaji'] / 1e6, kde=True, ax=axes[1], bins=15)
axes[1].set_title('Distribusi Gaji + KDE', fontweight='bold')
axes[1].set_xlabel('Gaji (Juta Rupiah)')

plt.tight_layout()
plt.savefig('demo_histogram.png', dpi=100, bbox_inches='tight')
print(f"  [OK] Grafik disimpan ke 'demo_histogram.png'")
plt.close()


# ============================================
# 5. BOX PLOT & VIOLIN PLOT (Distribusi per Kategori)
# ============================================

print("[5] Box Plot - Distribusi Gaji per Departemen")

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Box plot
sns.boxplot(x='departemen', y='gaji_juta', data=df, ax=axes[0], palette='Set3')
axes[0].set_title('Box Plot - Gaji per Departemen', fontweight='bold')
axes[0].set_ylabel('Gaji (Juta Rupiah)')

# Violin plot (lebih detail dari box plot)
sns.violinplot(x='departemen', y='gaji_juta', data=df, ax=axes[1], palette='Set3', inner='quartile')
axes[1].set_title('Violin Plot - Gaji per Departemen', fontweight='bold')
axes[1].set_ylabel('Gaji (Juta Rupiah)')

plt.tight_layout()
plt.savefig('demo_boxplot.png', dpi=100, bbox_inches='tight')
print(f"  [OK] Grafik disimpan ke 'demo_boxplot.png'")
plt.close()


# ============================================
# 6. HEATMAP (Korelasi Matriks)
# ============================================

print("[6] Heatmap - Korelasi Antar Variabel")

# Buat data numerik untuk korelasi
df_numeric = pd.DataFrame({
    'umur': df['umur'],
    'gaji_juta': df['gaji'] / 1e6,
    'skor_kepuasan': df['skor_kepuasan'],
    'tenure_simulasi': np.random.randint(1, 10, len(df))
})

corr_matrix = df_numeric.corr()

fig, ax = plt.subplots(figsize=(8, 6))
sns.heatmap(
    corr_matrix,
    annot=True,              # tampilkan nilai korelasi
    annot_kws={"size": 14},
    cmap='coolwarm',         # color map: biru (negatif) → merah (positif)
    vmin=-1, vmax=1,
    center=0,                # pusat di 0
    square=True,             # sel berbentuk kotak
    linewidths=2,            # garis antar sel
    cbar_kws={"shrink": 0.8} # ukuran colorbar
)

ax.set_title('Matriks Korelasi', fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('demo_heatmap.png', dpi=100, bbox_inches='tight')
print(f"  [OK] Grafik disimpan ke 'demo_heatmap.png'")

# Interpretasi korelasi
print(f"\n📌 Interpretasi Korelasi:")
for i in range(len(corr_matrix.columns)):
    for j in range(i+1, len(corr_matrix.columns)):
        corr_val = corr_matrix.iloc[i, j]
        strength = "Kuat" if abs(corr_val) > 0.7 else ("Sedang" if abs(corr_val) > 0.4 else "Lemah")
        direction = "positif" if corr_val > 0 else "negatif"
        print(f"  {corr_matrix.columns[i]} ↔ {corr_matrix.columns[j]}: {corr_val:.2f} ({strength} {direction})")

plt.close()


# ============================================
# 7. PAIRPLOT (Relasi Antar Semua Variabel)
# ============================================

print("[7] Pairplot - Relasi Antar Variabel Numerik")

pairplot = sns.pairplot(
    df_numeric,
    diag_kind='kde',         # diagonal: distribusi (KDE)
    plot_kws={'alpha': 0.6}  # transparansi scatter points
)
pairplot.fig.suptitle('Pairplot - Relasi Antar Variabel', y=1.02, fontweight='bold')
plt.savefig('demo_pairplot.png', dpi=100, bbox_inches='tight')
print(f"  [OK] Grafik disimpan ke 'demo_pairplot.png'")
plt.close()


# ============================================
# 8. STACKED AREA CHART (Komposisi)
# ============================================

print("[8] Stacked Area Chart - Komposisi Penjualan")

fig, ax = plt.subplots(figsize=(12, 6))

# Simulasi data penjualan per kategori produk
categories = ['Elektronik', 'Fashion', 'Makanan']
data_categories = {cat: np.random.randint(5_000_000, 20_000_000, 12) for cat in categories}

ax.stackplot(
    range(1, 13),
    *[data_categories[cat] / 1e6 for cat in categories],
    labels=categories,
    alpha=0.8,
    colors=sns.color_palette("husl", len(categories))
)

ax.set_title('Komposisi Penjualan per Kategori (Bulanan)', fontweight='bold')
ax.set_xlabel('Bulan')
ax.set_ylabel('Penjualan (Juta Rupiah)')
ax.legend(loc='upper left')
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('demo_stacked_area.png', dpi=100, bbox_inches='tight')
print(f"  [OK] Grafik disimpan ke 'demo_stacked_area.png'")
plt.close()


# ============================================
# 9. DASHBOARD-STYLE (Multiple Subplots)
# ============================================

print("[9] Dashboard - Multiple Subplots")

fig = plt.figure(figsize=(16, 12))
fig.suptitle('DASHBOARD ANALISIS DATA', fontsize=20, fontweight='bold', y=0.98)

# Grid layout: 3x2
gs = fig.add_gridspec(3, 2, hspace=0.4, wspace=0.3)

# [0,0] Line chart - tren penjualan
ax1 = fig.add_subplot(gs[0, :])
ax1.plot(sales_trend['bulan'], sales_trend['penjualan'] / 1e6, linewidth=2, label='Penjualan')
ax1.fill_between(sales_trend['bulan'], sales_trend['penjualan'] / 1e6, alpha=0.3)
ax1.set_title('Tren Penjualan (Juta Rupiah)', fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3)
plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)

# [1,0] Pie chart - distribusi departemen
ax2 = fig.add_subplot(gs[1, 0])
dept_counts = df['departemen'].value_counts()
colors_pie = sns.color_palette("husl", len(dept_counts))
wedges, texts, autotexts = ax2.pie(
    dept_counts, labels=dept_counts.index, autopct='%1.0f%%',
    colors=colors_pie, startangle=90
)
for text in autotexts:
    text.set_fontsize(10)
ax2.set_title('Distribusi Karyawan per Departemen', fontweight='bold')

# [1,1] Bar chart - rata-rata gaji
ax3 = fig.add_subplot(gs[1, 1])
dept_avg_gaji = df.groupby('departemen')['gaji'].mean() / 1e6
bars = ax3.bar(dept_avg_gaji.index, dept_avg_gaji.values, color=sns.color_palette("coolwarm", len(dept_avg_gaji)))
ax3.set_title('Rata-rata Gaji per Departemen (Juta)', fontweight='bold')
ax3.tick_params(axis='x', rotation=45)

# [2,0] Box plot - gaji per departemen
ax4 = fig.add_subplot(gs[2, 0])
sns.boxplot(x='departemen', y='gaji_juta', data=df, ax=ax4, palette='Set3')
ax4.set_title('Distribusi Gaji (Box Plot)', fontweight='bold')

# [2,1] Scatter - umur vs gaji
ax5 = fig.add_subplot(gs[2, 1])
ax5.scatter(df['umur'], df['gaji_juta'], c=df['skor_kepuasan'], cmap='viridis', s=200, alpha=0.7)
ax5.set_title('Umur vs Gaji (warna = kepuasan)', fontweight='bold')

plt.savefig('demo_dashboard.png', dpi=100, bbox_inches='tight')
print(f"  [OK] Dashboard disimpan ke 'demo_dashboard.png'")
plt.close()


# ============================================
# TIPS VISUALISASI
# ============================================

print("\n" + "=" * 40)
print("TIPS VISUALISASI")
print("=" * 40)
tips = """
1. Pilih grafik yang sesuai dengan tujuan:
   - Tren waktu    → Line chart
   - Perbandingan  → Bar chart
   - Distribusi    → Histogram / Box plot
   - Relasi        → Scatter plot
   - Komposisi     → Pie chart / Stacked bar

2. Gunakan warna secara konsisten dan bermakna

3. Selalu sertakan: judul, label sumbu, legend

4. Hindari grafik yang terlalu ramai (cluttered)

5. Untuk presentasi: gunakan tema/warna perusahaan

6. Simpan dengan resolusi tinggi (dpi=150-300)
"""
print(tips)


# ============================================
# SELESAI
# ============================================

print("\n" + "=" * 50)
print("   Visualisasi Demo Selesai!")
print(f"   File gambar disimpan di folder yang sama.")
print("=" * 50)

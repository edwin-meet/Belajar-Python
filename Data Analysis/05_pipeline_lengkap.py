# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
PIPELINE ANALISIS DATA LENGKAP
Load → Explore → Clean → Analyze → Visualize → Model
============================================
Jalankan: python 05_pipeline_lengkap.py
Instalasi: pip install numpy pandas matplotlib seaborn scikit-learn
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import r2_score, mean_squared_error, accuracy_score

print("=" * 55)
print("   PIPELINE ANALISIS DATA LENGKAP")
print("=" * 55)


# ============================================
# STEP 1: LOAD & GENERATE DATA
# ============================================

print("\n" + "=" * 45)
print("[STEP 1] LOAD & GENERATE DATA")
print("=" * 45)

np.random.seed(42)
n = 500

# Simulasi data karyawan dengan berbagai fitur
data = pd.DataFrame({
    'id_karyawan': range(1, n + 1),
    'nama': [f'Karyawan_{i}' for i in range(1, n + 1)],
    'umur': np.random.randint(22, 60, n),
    'pengalaman_tahun': np.random.randint(0, 35, n).clip(0),
    'pendidikan': np.random.choice(['SMA', 'D3', 'S1', 'S2'], n, p=[0.1, 0.15, 0.5, 0.25]),
    'departemen': np.random.choice(['IT', 'HR', 'Finance', 'Marketing', 'Sales', 'Operations'], n),
    'kota': np.random.choice(['Jakarta', 'Bandung', 'Surabaya', 'Medan', 'Yogyakarta'], n),
    'skor_performance': np.random.normal(75, 15, n).clip(40, 100),
})

# Target: gaji (dipengaruhi oleh berbagai faktor)
pendidikan_map = {'SMA': 1, 'D3': 2, 'S1': 3, 'S2': 4}
data['pendidikan_level'] = data['pendidikan'].map(pendidikan_map)

data['gaji_juta'] = (
    3 +                              # base salary
    0.5 * data['pengalaman_tahun'] +   # pengalaman
    1.5 * data['pendidikan_level'] +   # pendidikan
    0.05 * data['skor_performance'] +  # performance score
    np.where(data['departemen'] == 'IT', 2, 0) +      # bonus IT
    np.where(data['kota'] == 'Jakarta', 1.5, 0) +     # lokasi Jakarta
    np.random.normal(0, 3, n)                    # noise
).clip(lower=2)

# Tambahkan beberapa missing values secara acak
missing_idx = np.random.choice(n, size=int(n * 0.05), replace=False)
data.loc[missing_idx, 'skor_performance'] = np.nan

print(f"\n📊 Dataset: {len(data)} karyawan x {len(data.columns)} fitur")
print(f"   Target: gaji_juta (juta rupiah)")
print(f"\n📌 Kolom:")
for col in data.columns:
    print(f"     - {col} ({data[col].dtype})")


# ============================================
# STEP 2: EXPLORATORY DATA ANALYSIS (EDA)
# ============================================

print("\n" + "=" * 45)
print("[STEP 2] EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 45)

# Statistik deskriptif
print(f"\n📌 Statistik Deskriptif (kolom numerik):")
numeric_stats = data.select_dtypes(include=[np.number]).describe().round(2)
print(numeric_stats.to_string())

# Missing values
null_counts = data.isnull().sum()
null_pct = (null_counts / len(data) * 100).round(2)
missing_info = pd.DataFrame({'Jumlah': null_counts, 'Persentase': null_pct})
print(f"\n📌 Missing Values:")
for col in missing_info[missing_info['Jumlah'] > 0].index:
    print(f"     {col}: {missing_info.loc[col, 'Jumlah']} ({missing_info.loc[col, 'Persentase']}%)")

# Distribusi kategorikal
print(f"\n📌 Distribusi Departemen:")
for dept, count in data['departemen'].value_counts().items():
    bar = "█" * int(count / 10)
    print(f"     {dept:<12}: {count:3d} ({count/n*100:.1f}%) {bar}")

print(f"\n📌 Distribusi Pendidikan:")
for edu, count in data['pendidikan'].value_counts().items():
    bar = "█" * int(count / 10)
    print(f"     {edu:<6}: {count:3d} ({count/n*100:.1f}%) {bar}")


# ============================================
# STEP 3: DATA CLEANING & PREPROCESSING
# ============================================

print("\n" + "=" * 45)
print("[STEP 3] DATA CLEANING")
print("=" * 45)

df = data.copy()

# Handle missing values (isi dengan median)
missing_before = df['skor_performance'].isnull().sum()
df['skor_performance'] = df['skor_performance'].fillna(df['skor_performance'].median())
print(f"\n📌 Missing 'skor_performance': {missing_before} → 0")

# Feature engineering (tambah fitur baru)
df['gaji_per_pengalaman'] = df['gaji_juta'] / (df['pengalaman_tahun'] + 1)  # +1 untuk hindari div by zero
df['umur_kategori'] = pd.cut(df['umur'], bins=[0, 30, 40, 50, 100], labels=['Muda', 'Menengah', 'Senior', 'Veteran'])

print(f"\n📌 Fitur baru ditambahkan:")
print(f"     - gaji_per_pengalaman")
print(f"     - umur_kategori")

# Encode variabel kategorikal ke numerik
le_pendidikan = LabelEncoder()
df['pendidikan_encoded'] = le_pendidikan.fit_transform(df['pendidikan'])

le_dept = LabelEncoder()
df['departemen_encoded'] = le_dept.fit_transform(df['departemen'])

print(f"\n📌 Encoding kategorikal:")
print(f"     Pendidikan: {list(le_pendidikan.classes_)}")
print(f"     Departemen: {list(le_dept.classes_)}")


# ============================================
# STEP 4: ANALISIS & INSIGHTS
# ============================================

print("\n" + "=" * 45)
print("[STEP 4] ANALISIS & INSIGHTS")
print("=" * 45)

# Analisis per departemen
dept_analysis = df.groupby('departemen').agg(
    jumlah_karyawan=('id_karyawan', 'count'),
    rata_rata_gaji=('gaji_juta', 'mean'),
    gaji_tertinggi=('gaji_juta', 'max'),
    rata_rata_umur=('umur', 'mean'),
    rata_rata_performance=('skor_performance', 'mean')
).round(2)

print(f"\n📊 Analisis per Departemen:")
print(dept_analysis.to_string())

# Korelasi antar variabel numerik
numeric_cols = ['umur', 'pengalaman_tahun', 'pendidikan_level',
                'skor_performance', 'gaji_juta']
corr_matrix = df[numeric_cols].corr()

print(f"\n📊 Korelasi dengan Gaji:")
for col in numeric_cols:
    if col != 'gaji_juta':
        corr_val = corr_matrix.loc[col, 'gaji_juta']
        strength = "Kuat" if abs(corr_val) > 0.5 else ("Sedang" if abs(corr_val) > 0.3 else "Lemah")
        direction = "positif ↑" if corr_val > 0 else "negatif ↓"
        print(f"     {col:<20}: {corr_val:+.3f} ({strength} {direction})")

# Outlier detection (IQR method)
Q1 = df['gaji_juta'].quantile(0.25)
Q3 = df['gaji_juta'].quantile(0.75)
IQR = Q3 - Q1
outliers = df[(df['gaji_juta'] < Q1 - 1.5*IQR) | (df['gaji_juta'] > Q3 + 1.5*IQR)]
print(f"\n📌 Outlier Detection (IQR method):")
print(f"     Q1: Rp {Q1:.1f} juta, Q3: Rp {Q3:.1f} juta")
print(f"     IQR: Rp {IQR:.1f} juta")
print(f"     Outliers ditemukan: {len(outliers)} ({len(outliers)/n*100:.1f}%)")


# ============================================
# STEP 5: VISUALISASI (simulasi - tidak ditampilkan)
# ============================================

print("\n" + "=" * 45)
print("[STEP 5] VISUALISASI")
print("=" * 45)

fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('ANALISIS DATA KARYAWAN', fontsize=16, fontweight='bold')

# [0,0] Histogram gaji
axes[0, 0].hist(df['gaji_juta'], bins=30, edgecolor='black', alpha=0.7, color='steelblue')
axes[0, 0].set_title('Distribusi Gaji')
axes[0, 0].set_xlabel('Gaji (Juta)')

# [0,1] Box plot gaji per departemen
sns.boxplot(x='departemen', y='gaji_juta', data=df, ax=axes[0, 1], palette='Set3')
axes[0, 1].set_title('Gaji per Departemen')
axes[0, 1].tick_params(axis='x', rotation=45)

# [0,2] Scatter: umur vs gaji
scatter = axes[0, 2].scatter(df['umur'], df['gaji_juta'], c=df['skor_performance'],
                             cmap='viridis', alpha=0.5, s=30)
axes[0, 2].set_title('Umur vs Gaji (warna = performance)')
plt.colorbar(scatter, ax=axes[0, 2], label='Performance Score')

# [1,0] Bar: rata-rata gaji per kota
kota_avg = df.groupby('kota')['gaji_juta'].mean().sort_values(ascending=False)
axes[1, 0].bar(kota_avg.index, kota_avg.values, color='coral')
axes[1, 0].set_title('Rata-rata Gaji per Kota')
axes[1, 0].tick_params(axis='x', rotation=45)

# [1,1] Heatmap korelasi
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', ax=axes[1, 1], vmin=-1, vmax=1)
axes[1, 1].set_title('Korelasi Matriks')

# [1,2] Pie chart: distribusi departemen
dept_counts = df['departemen'].value_counts()
axes[1, 2].pie(dept_counts, labels=dept_counts.index, autopct='%1.0f%%',
               colors=sns.color_palette('husl', len(dept_counts)))
axes[1, 2].set_title('Distribusi Departemen')

plt.tight_layout()
plt.savefig('pipeline_dashboard.png', dpi=100, bbox_inches='tight')
print(f"\n📌 Dashboard visualisasi disimpan ke 'pipeline_dashboard.png'")
plt.close()


# ============================================
# STEP 6: MACHINE LEARNING MODELING
# ============================================

print("\n" + "=" * 45)
print("[STEP 6] MACHINE LEARNING - Prediksi Gaji")
print("=" * 45)

# Pilih fitur dan target
features = ['umur', 'pengalaman_tahun', 'pendidikan_encoded',
            'skor_performance', 'departemen_encoded']
X = df[features]
y = df['gaji_juta']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\n📌 Data Split:")
print(f"   Training: {len(X_train)} sampel")
print(f"   Testing:  {len(X_test)} sampel")
print(f"   Fitur:    {', '.join(features)}")

# Scaling
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Training model
model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
model.fit(X_train_scaled, y_train)

# Evaluasi
y_pred = model.predict(X_test_scaled)
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"\n📊 Hasil Model:")
print(f"   R² Score:  {r2:.4f}")
print(f"   RMSE:      Rp {rmse:.2f} juta")
print(f"   MAE:       Rp {np.mean(np.abs(y_test - y_pred)):.2f} juta")

# Feature importance
importances = model.feature_importances_
print(f"\n📌 Feature Importance:")
for feat, imp in sorted(zip(features, importances), key=lambda x: -x[1]):
    bar = "█" * int(imp * 50)
    print(f"     {feat:<20}: {bar} ({imp:.3f})")

# Prediksi contoh
contoh_baru = pd.DataFrame({
    'umur': [35],
    'pengalaman_tahun': [10],
    'pendidikan_encoded': [le_pendidikan.transform(['S1'])[0]],
    'skor_performance': [85],
    'departemen_encoded': [le_dept.transform(['IT'])[0]]
})

prediksi = model.predict(scaler.transform(contoh_baru))[0]
print(f"\n📌 Prediksi Contoh:")
print(f"   Umur: 35, Pengalaman: 10 tahun, Pendidikan: S1")
print(f"   Performance: 85, Departemen: IT")
print(f"   Gaji Diprediksi: Rp {prediksi:.1f} juta")


# ============================================
# STEP 7: KLASIFIKASI - Prediksi Resignasi
# ============================================

print("\n" + "=" * 45)
print("[STEP 7] KLASIFIKASI - Prediksi Resignasi")
print("=" * 45)

# Buat target biner: resign jika gaji rendah dan performance tinggi
df['resign_risiko'] = (
    (df['gaji_juta'] < df['gaji_juta'].median()) &
    (df['skor_performance'] > df['skor_performance'].quantile(0.7))
).astype(int)

print(f"\n📊 Distribusi Risiko Resignasi:")
for label, count in zip(['Aman', 'Risiko'], df['resign_risiko'].value_counts().sort_index()):
    print(f"     {label}: {count} ({count/n*100:.1f}%)")

# Training klasifikasi
X_class = df[['umur', 'pengalaman_tahun', 'pendidikan_encoded', 'skor_performance']]
y_class = df['resign_risiko']

X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X_class, y_class, test_size=0.2, random_state=42)

classifier = RandomForestClassifier(n_estimators=50, max_depth=5, random_state=42)
classifier.fit(X_train_c, y_train_c)

y_pred_class = classifier.predict(X_test_c)
accuracy = accuracy_score(y_test_c, y_pred_class)

print(f"\n📊 Hasil Klasifikasi:")
print(f"   Accuracy: {accuracy:.4f}")
print(f"   True Positives (risiko terdeteksi): {(y_test_c == 1) & (y_pred_class == 1)}.sum()")


# ============================================
# STEP 8: KESIMPULAN & REKOMENDASI
# ============================================

print("\n" + "=" * 45)
print("[STEP 8] KESIMPULAN & REKOMENDASI")
print("=" * 45)

# Temuan utama
avg_gaji = df['gaji_juta'].mean()
median_gaji = df['gaji_juta'].median()
top_dept = dept_analysis['rata_rata_gaji'].idxmax()
top_gaji = dept_analysis.loc[top_dept, 'rata_rata_gaji']

print(f"""
📊 TEMUAN UTAMA:

1. Gaji Karyawan:
   - Rata-rata: Rp {avg_gaji:.1f} juta/bulan
   - Median:    Rp {median_gaji:.1f} juta/bulan
   - Range:     Rp {df['gaji_juta'].min():.1f} - Rp {df['gaji_juta'].max():.1f} juta

2. Departemen dengan Gaji Tertinggi:
   - {top_dept}: Rp {top_gaji:.1f} juta/bulan

3. Faktor yang Paling Mempengaruhi Gaji:
""")
for feat, imp in sorted(zip(features, importances), key=lambda x: -x[1])[:3]:
    print(f"     • {feat} (importance: {imp:.3f})")

print(f"""
4. Model Prediksi Gaji:
   - R² Score: {r2:.4f} ({'Bagus' if r2 > 0.7 else ('Cukup' if r2 > 0.5 else 'Perlu perbaikan')})
   - RMSE: Rp {rmse:.1f} juta

💡 REKOMENDASI:
""")

if corr_matrix.loc['pengalaman_tahun', 'gaji_juta'] > 0.3:
    print("     • Pertimbangkan sistem seniority bonus untuk karyawan berpengalaman")

if len(outliers) / n * 100 > 5:
    print(f"     • Review {len(outliers)} outlier gaji untuk konsistensi kompensasi")

print(f"""     • Evaluasi model ML secara berkala (retrain setiap 6 bulan)
     • Monitor risiko resignasi menggunakan model klasifikasi
""")


# ============================================
# SELESAI
# ============================================

print("\n" + "=" * 55)
print("   PIPELINE ANALISIS DATA LENGKAP - SELESAI!")
print("=" * 55)
print(f"""
Ringkasan Pipeline:
  ✅ Step 1: Load & Generate Data       ({len(data)} records)
  ✅ Step 2: Exploratory Data Analysis
  ✅ Step 3: Data Cleaning              ({missing_before} missing values handled)
  ✅ Step 4: Analisis & Insights        (korrelasi, outlier detection)
  ✅ Step 5: Visualisasi                (dashboard saved to PNG)
  ✅ Step 6: ML Regresi                 (R² = {r2:.4f})
  ✅ Step 7: ML Klasifikasi             (Accuracy = {accuracy:.4f})
  ✅ Step 8: Kesimpulan & Rekomendasi

File output: pipeline_dashboard.png
""")

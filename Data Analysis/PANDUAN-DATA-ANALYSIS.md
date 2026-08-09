# 📊 Panduan Python untuk Data Analysis (Bahasa Indonesia)

## Daftar Isi
1. [Ekosistem Data Science Python](#1-ekosistem-data-science-python)
2. [NumPy - Komputasi Numerik](#2-numpy--komputasi-numerik)
3. [Pandas - Manipulasi & Analisis Data](#3-pandas--manipulasi--analisis-data)
4. [Matplotlib & Seaborn - Visualisasi Data](#4-matplotlib--seaborn--visualisasi-data)
5. [Scikit-learn - Machine Learning](#5-scikit-learn--machine-learning)
6. [SciPy - Komputasi Ilmiah](#6-sciPy--komputasi-ilmiah)
7. [Dask - Big Data Processing](#7-dask--big-data-processing)
8. [Library Tambahan yang Penting](#8-library-tambahan-yang-penting)
9. [Pipeline Analisis Data Lengkap](#9-pipeline-analisis-data-lengkap)

---

## 1. Ekosistem Data Science Python

### Stack Data Science Python

```
┌─────────────────────┬─────────────────────┬─────────────────────┬─────────────────────┐
│        INPUT        │       PROCESS       │      VISUALIZE      │   MODEL & PREDICT   │
├─────────────────────┼─────────────────────┼─────────────────────┼─────────────────────┤
│ Pandas              │ NumPy               │ Matplotlib          │ Scikit-learn        │
│ Dask                │ SciPy               │ Seaborn             │ XGBoost             │
│ SQL                 │ Polars              │ Plotly              │ TensorFlow/PyTorch  │
│ API                 │                     │                     │                     │
└─────────────────────┴─────────────────────┴─────────────────────┴─────────────────────┘
```

### Instalasi Semua Library

```bash
# Cara cepat (rekomendasi)
pip install numpy pandas matplotlib seaborn scikit-learn scipy

# Untuk big data
pip install dask[dataframe]

# Untuk visualisasi interaktif
pip install plotly

# Untuk exploratory data analysis
pip install jupyter notebook
```

### Perbandingan Library Utama

| Library | Fokus | Ukuran Data | Kecepatan |
|---------|-------|-------------|-----------|
| **NumPy** | Array numerik, matematika | Medium | ⚡ Sangat cepat (C backend) |
| **Pandas** | Tabel data (DataFrame) | Medium-Large | Cepat |
| **Polars** | Tabel data (alternatif Pandas) | Large | ⚡⚡ Lebih cepat dari Pandas |
| **Dask** | Big data (lebih besar dari RAM) | Very Large | Paralel processing |

---

## 2. NumPy - Komputasi Numerik

### Apa itu NumPy?

NumPy (Numerical Python) adalah library fundamental untuk komputasi numerik di Python. Inti dari hampir semua library data science.

**Mengapa NumPy?**
- Array multidimensi yang efisien (lebih cepat 50x dari list Python biasa)
- Operasi vektorisasi (tanpa loop)
- Fungsi matematika lengkap
- Foundation untuk Pandas, Scikit-learn, dll

### Instalasi & Import

```bash
pip install numpy
```

```python
import numpy as np  # konvensi: selalu pakai alias 'np'
```

### Membuat Array NumPy

```python
# Dari list Python
arr = np.array([1, 2, 3, 4, 5])

# Array khusus
zeros = np.zeros((3, 3))          # matriks 3x3 berisi nol
ones = np.ones((2, 4))            # matriks 2x4 berisi satu
random_arr = np.random.rand(3, 3) # random 0-1
range_arr = np.arange(0, 10, 2)   # seperti range(): [0,2,4,6,8]
linspace_arr = np.linspace(0, 1, 5)  # 5 titik dari 0 ke 1: [0.0, 0.25, 0.5, 0.75, 1.0]

# Identity matrix (matriks identitas)
identity = np.eye(3)
```

### Operasi Array

```python
a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

# Aritmatika (vektorisasi - tanpa loop!)
print(a + b)      # [ 6  8 10 12]
print(a * 2)      # [2 4 6 8]
print(np.sqrt(a)) # [1.  1.41 1.73 2.]
print(np.exp(a))  # eksponensial

# Statistik
data = np.array([10, 20, 30, 40, 50])
print(data.mean())    # 30.0 (rata-rata)
print(data.std())     # 14.14 (standar deviasi)
print(data.max())     # 50 (maksimum)
print(data.min())     # 10 (minimum)
print(data.median())  # 30.0 (median)
```

### Array Multidimensi (Matriks)

```python
# Matriks 2D
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(matrix.shape)     # (3, 3) - baris, kolom
print(matrix.ndim)      # 2 - dimensi
print(matrix.size)      # 9 - total elemen
print(matrix.dtype)     # int64 - tipe data

# Indexing & Slicing
print(matrix[0, :])     # Baris pertama: [1 2 3]
print(matrix[:, 1])     # Kolom kedua: [2 5 8]
print(matrix[1:, 1:])   # Sub-matriks dari baris 1, kolom 1

# Reshaping
arr = np.arange(12)
matrix_reshaped = arr.reshape(3, 4)  # ubah jadi 3x4

# Transpose
print(matrix.T)  # transpose matriks

# Matrix multiplication (aljabar linear)
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(A @ B)     # matrix multiply: [[19, 22], [43, 50]]
print(np.dot(A, B))  # sama dengan A @ B
```

### Broadcasting (Operasi Antar Array Berbeda Ukuran)

```python
matrix = np.array([[1, 2, 3], [4, 5, 6]])
vector = np.array([10, 20, 30])

# NumPy otomatis "broadcast" vector ke setiap baris
print(matrix + vector)
# [[11, 22, 33],
#  [14, 25, 36]]
```

### Fungsi Matematika Lanjutan

```python
data = np.array([1.5, 2.7, 3.2, 4.8, 5.1])

# Trigonometri
print(np.sin(data))
print(np.cos(data))

# Logaritma & eksponen
print(np.log(data))     # natural log
print(np.log10(data))   # base-10 log
print(np.exp(data))     # e^x

# Pembulatan
print(np.round(data, 1))    # 1 desimal
print(np.ceil(data))        # bulat ke atas
print(np.floor(data))       # bilangan ke bawah

# Korespondensi kuartil (percentile)
print(np.percentile(data, [25, 50, 75]))  # Q1, median, Q3
```

---

## 3. Pandas - Manipulasi & Analisis Data

### Apa itu Pandas?

Pandas adalah library untuk manipulasi dan analisis data berbasis tabel (seperti Excel/SQL tapi di Python).

**Struktur Utama:**
- **Series** → 1 kolom data (seperti list)
- **DataFrame** → Tabel lengkap (banyak kolom + baris)

### Instalasi & Import

```bash
pip install pandas
```

```python
import pandas as pd  # konvensi: selalu pakai alias 'pd'
import numpy as np
```

### Membuat DataFrame

```python
# Dari dictionary
data = {
    'nama': ['Budi', 'Siti', 'Ahmad', 'Dewi'],
    'umur': [25, 30, 35, 28],
    'gaji': [5000000, 7000000, 9000000, 6000000],
    'departemen': ['IT', 'HR', 'IT', 'Finance']
}
df = pd.DataFrame(data)

# Lihat data
print(df.head())       # 5 baris pertama
print(df.tail())       # 5 baris terakhir
print(df.info())       # info struktur (tipe, null values)
print(df.describe())   # statistik deskriptif (mean, std, min, max)
```

### Membaca Data dari File

```python
# CSV
df = pd.read_csv('data.csv')

# Excel
df = pd.read_excel('data.xlsx', sheet_name='Sheet1')

# SQL Database
import sqlite3
conn = sqlite3.connect('database.db')
df = pd.read_sql_query("SELECT * FROM users", conn)

# JSON
df = pd.read_json('data.json')

# Dengan parameter tambahan
df = pd.read_csv(
    'data.csv',
    sep=';',              # separator bukan koma
    encoding='utf-8',     # encoding file
    parse_dates=['tanggal'],  # parse kolom sebagai tanggal
    na_values=['-', 'N/A']   # tandai sebagai missing value
)
```

### Indexing & Selection

```python
# Akses kolom
df['nama']              # Series (satu kolom)
df[['nama', 'gaji']]    # DataFrame (banyak kolom)

# Filter baris
df[df['umur'] > 25]                    # umur lebih dari 25
df[(df['umur'] > 25) & (df['gaji'] > 6000000)]  # kondisi ganda

# loc (label-based indexing)
df.loc[0, 'nama']           # baris index 0, kolom 'nama'
df.loc[df['departemen'] == 'IT', ['nama', 'gaji']]  # filter + select columns

# iloc (position-based indexing)
df.iloc[0:3]                # 3 baris pertama
df.iloc[:, 1:3]             # kolom index 1 sampai 2
```

### Manipulasi Data

```python
# Tambah kolom baru
df['gaji_per_jam'] = df['gaji'] / 173  # asumsi 173 jam/bulan

# Hapus kolom
df = df.drop('departemen', axis=1)

# Rename kolom
df = df.rename(columns={'nama': 'Nama_Karyawan', 'umur': 'Umur'})

# Sort data
df_sorted = df.sort_values('gaji', ascending=False)  # gaji terbesar dulu

# Reset index setelah filter/sort
df_sorted = df_sorted.reset_index(drop=True)
```

### Handling Missing Data (Data Hilang)

```python
# Cek missing values
print(df.isnull().sum())     # jumlah null per kolom
print(df.isnull().mean())    # persentase null

# Hapus baris dengan data hilang
df_clean = df.dropna()

# Isi dengan nilai tertentu
df['umur'] = df['umur'].fillna(df['umur'].median())  # isi dengan median
df['nama'] = df['nama'].fillna('Tidak Diketahui')    # isi dengan string

# Interpolasi (isi berdasarkan pola)
df['gaji'] = df['gaji'].interpolate()
```

### GroupBy & Aggregations (Analisis Per Kelompok)

```python
# Group by departemen, hitung rata-rata gaji
dept_stats = df.groupby('departemen')['gaji'].mean()

# Multiple aggregations
dept_summary = df.groupby('departemen').agg(
    avg_gaji=('gaji', 'mean'),
    max_gaji=('gaji', 'max'),
    min_gaji=('gaji', 'min'),
    total_karyawan=('nama', 'count')
)

# Filter group (hanya departemen dengan > 5 karyawan)
large_depts = df.groupby('departemen').filter(lambda x: len(x) > 5)

# Group by multiple columns
df.groupby(['departemen', 'kota'])['gaji'].mean()
```

### Pivot Table & Cross Tabulation

```python
# Pivot table (seperti di Excel)
pivot = df.pivot_table(
    values='gaji',          # nilai yang dihitung
    index='departemen',     # baris
    columns='kota',         # kolom
    aggfunc='mean'          # fungsi agregasi
)

# Cross tabulation
crosstab = pd.crosstab(df['departemen'], df['kota'])
```

### Merge & Join (Gabungkan DataFrame)

```python
df1 = pd.DataFrame({'id': [1, 2, 3], 'nama': ['Budi', 'Siti', 'Ahmad']})
df2 = pd.DataFrame({'id': [1, 2, 4], 'gaji': [5000, 7000, 9000]})

# Inner join (hanya yang ada di kedua tabel)
merged = pd.merge(df1, df2, on='id', how='inner')

# Left join (semua dari df1)
merged = pd.merge(df1, df2, on='id', how='left')

# Outer join (semua dari keduanya)
merged = pd.merge(df1, df2, on='id', how='outer')
```

### Time Series Analysis

```python
# Buat date range
dates = pd.date_range('2024-01-01', periods=100, freq='D')  # harian
ts_data = pd.DataFrame({
    'tanggal': dates,
    'nilai': np.random.randn(100).cumsum() + 100
})

# Set sebagai index
ts_data.set_index('tanggal', inplace=True)

# Resampling (ubah frekuensi)
monthly_avg = ts_data.resample('M').mean()   # rata-rata bulanan
weekly_sum = ts_data.resample('W').sum()     # total mingguan

# Rolling window (moving average)
ts_data['ma_7'] = ts_data['nilai'].rolling(window=7).mean()  # 7-day moving avg
```

### Apply & Transform (Custom Functions)

```python
# Apply function ke setiap baris
df['kategori_gaji'] = df['gaji'].apply(
    lambda x: 'Tinggi' if x > 8000 else ('Sedang' if x > 5000 else 'Rendah')
)

# Transform kolom
df['gaji_log'] = np.log1p(df['gaji'])  # log transform untuk normalisasi

# Vectorized operations (lebih cepat dari apply)
df['bonus'] = df['gaji'] * 0.1  # bonus 10% dari gaji
```

---

## 4. Matplotlib & Seaborn - Visualisasi Data

### Matplotlib - Grafik Dasar

```python
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8')  # style yang lebih bagus
plt.rcParams['font.size'] = 12

# Line chart
x = np.linspace(0, 10, 100)
y = np.sin(x)
plt.plot(x, y, label='sin(x)', linewidth=2)
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.title('Sinus Wave')
plt.legend()
plt.grid(True)
plt.show()

# Scatter plot
plt.scatter(df['umur'], df['gaji'], c=df['departemen'])
plt.xlabel('Umur')
plt.ylabel('Gaji')
plt.title('Umur vs Gaji')
plt.show()

# Bar chart
dept_avg = df.groupby('departemen')['gaji'].mean()
plt.bar(dept_avg.index, dept_avg.values)
plt.xticks(rotation=45)
plt.title('Rata-rata Gaji per Departemen')
plt.show()

# Histogram
plt.hist(df['gaji'], bins=20, edgecolor='black', alpha=0.7)
plt.xlabel('Gaji')
plt.ylabel('Frekuensi')
plt.title('Distribusi Gaji')
plt.show()

# Multiple subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes[0, 0].plot(x, np.sin(x))
axes[0, 1].scatter(df['umur'], df['gaji'])
axes[1, 0].bar(dept_avg.index, dept_avg.values)
axes[1, 1].hist(df['gaji'], bins=20)
plt.tight_layout()
plt.show()
```

### Seaborn - Visualisasi Statistik yang Cantik

```python
import seaborn as sns

# Load dataset contoh
tips = sns.load_dataset('tips')      # data restoran
iris = sns.load_dataset('iris')      # data bunga iris

# Pairplot (relasi antar variabel)
sns.pairplot(iris, hue='species')
plt.show()

# Heatmap (korelasi matriks)
corr_matrix = df[['umur', 'gaji']].corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm')
plt.show()

# Box plot (distribusi per kategori)
sns.boxplot(x='departemen', y='gaji', data=df)
plt.title('Distribusi Gaji per Departemen')
plt.show()

# Violin plot (lebih detail dari box plot)
sns.violinplot(x='departemen', y='gaji', data=df)
plt.show()

# Count plot (frekuensi kategori)
sns.countplot(x='departemen', data=df)
plt.show()

# Joint plot (scatter + histogram di sumbu)
sns.jointplot(data=df, x='umur', y='gaji', kind='hex')
plt.show()
```

---

## 5. Scikit-learn - Machine Learning

### Pipeline ML dengan Scikit-Learn

```python
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, mean_squared_error, classification_report
from sklearn.pipeline import Pipeline

# --- Regresi (Prediksi Nilai Kontinu) ---
X = df[['umur']].values          # fitur
y = df['gaji'].values            # target

# Split data: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Training model
model = LinearRegression()
model.fit(X_train, y_train)

# Prediksi & evaluasi
y_pred = model.predict(X_test)
print(f"R² Score: {model.score(X_test, y_test):.3f}")
print(f"MSE: {mean_squared_error(y_test, y_pred):.2f}")

# --- Klasifikasi (Prediksi Kategori) ---
from sklearn.datasets import load_iris
iris_data = load_iris()
X = iris_data.data
y = iris_data.target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Random Forest Classifier
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

y_pred = rf_model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
print(classification_report(y_test, y_pred))

# Feature importance (fitur mana yang paling berpengaruh)
importances = rf_model.feature_importances_
for name, imp in zip(iris_data.feature_names, importances):
    print(f"  {name}: {imp:.3f}")
```

### Preprocessing Data untuk ML

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler, OneHotEncoder

# Scaling (normalisasi fitur)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_train)

# One-hot encoding (untuk variabel kategorikal)
df_encoded = pd.get_dummies(df, columns=['departemen'], prefix='dept')

# Pipeline (otomatis preprocessing + model)
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('model', RandomForestClassifier())
])
pipeline.fit(X_train, y_train)
```

### Clustering (Unsupervised Learning)

```python
from sklearn.cluster import KMeans

# K-Means clustering
kmeans = KMeans(n_clusters=3, random_state=42)
clusters = kmeans.fit_predict(X)

# Tambahkan cluster ke dataframe
df['cluster'] = clusters
print(df.groupby('cluster').mean())  # profil setiap cluster
```

### Dimensionality Reduction (PCA)

```python
from sklearn.decomposition import PCA

# PCA untuk mengurangi dimensi data
pca = PCA(n_components=2)  # turunkan ke 2 komponen utama
X_pca = pca.fit_transform(X_scaled)

print(f"Variance explained: {pca.explained_variance_ratio_}")
```

---

## 6. SciPy - Komputasi Ilmiah

### Modul-modul Utama SciPy

```python
from scipy import stats, optimize, signal, spatial, ndimage

# --- Statistik Lanjutan ---
data = np.random.normal(100, 15, 100)  # data random normal

# Test statistik
t_stat, p_value = stats.ttest_1sample(data, 100)  # t-test: apakah mean = 100?
print(f"p-value: {p_value:.4f}")

# Distribusi probabilitas
pdf_values = stats.norm.pdf(np.linspace(70, 130, 100), loc=100, scale=15)

# Korelasi Spearman (non-parametrik)
spearman_corr, spearman_p = stats.spearmanr(df['umur'], df['gaji'])

# --- Optimisasi ---
def fungsi_kuadrat(x):
    return (x - 3)**2 + 10  # minimum di x=3

result = optimize.minimize(fungsi_kuadrat, x0=0)  # mulai dari x=0
print(f"Minimum ditemukan di x={result.x[0]:.4f}, f(x)={result.fun:.4f}")

# --- Interpolasi ---
from scipy.interpolate import interp1d
x = np.array([0, 1, 2, 3])
y = np.array([0, 1, 4, 9])
f = interp1d(x, y, kind='cubic')  # interpolasi kubik
print(f"f(1.5) ≈ {f(1.5):.4f}")

# --- Fourier Transform (analisis sinyal) ---
from scipy.fft import fft, fftfreq
t = np.linspace(0, 1, 1000)
signal_data = np.sin(2*np.pi*5*t) + 0.5*np.sin(2*np.pi*20*t)
spectrum = np.abs(fft(signal_data))
```

---

## 7. Dask - Big Data Processing

### Apa itu Dask?

Dask adalah library untuk paralel computing dan big data di Python. Bisa memproses data yang lebih besar dari RAM komputer Anda.

**Kapan pakai Dask?**
- Data CSV > 1 GB
- Butuh komputasi paralel
- Ingin API seperti Pandas tapi skalabel

```python
import dask.dataframe as dd

# Baca file besar (lazy loading - tidak langsung dimuat ke memori)
df_large = dd.read_csv('data_besar.csv')

# Operasi sama seperti Pandas!
result = df_large.groupby('departemen')['gaji'].mean()
print(result.compute())  # .compute() untuk eksekusi sebenarnya

# Parallel processing dengan Dask Arrays
import dask.array as da
large_array = da.from_delayed(..., shape=(1000000, 1000000), dtype=np.float64)
result = large_array.mean(axis=0).compute()
```

---

## 8. Library Tambahan yang Penting

### 📊 Polars (Alternatif Pandas yang Lebih Cepat)

```python
import polars as pl

# Baca CSV (lebih cepat dari Pandas!)
df = pl.read_csv('data.csv')

# Query data
result = df.filter(pl.col('umur') > 25).group_by('departemen').agg(
    pl.col('gaji').mean().alias('avg_gaji')
)
```

### 📊 Plotly (Visualisasi Interaktif)

```python
import plotly.express as px

# Scatter plot interaktif (bisa zoom, hover, dll di browser)
fig = px.scatter(df, x='umur', y='gaji', color='departemen')
fig.show()  # buka di browser

# Line chart dengan animasi
fig = px.line(ts_data, x='tanggal', y='nilai', title='Time Series')
fig.show()
```

### 🧹 Missingno (Deteksi Missing Data)

```python
import missingno as msno

# Visualisasi pattern missing data
msno.matrix(df)  # matrix view
msno.heatmap(df) # heatmap korelasi missing values
```

### 📝 Jupyter Notebook (Environment Interaktif)

```bash
jupyter notebook   # buka di browser
# atau
jupyter lab        # interface lebih modern
```

Jupyter memungkinkan Anda:
- Tulis kode sel per sel
- Lihat output langsung di bawah kode
- Tampilkan grafik inline
- Simpan sebagai file `.ipynb` (bisa dibagikan)

### 🗄️ SQLAlchemy (Database Abstraction)

```python
from sqlalchemy import create_engine, text

# Koneksi ke database
engine = create_engine('sqlite:///app.db')

# Query langsung jadi DataFrame
df = pd.read_sql(text("SELECT * FROM users WHERE role = 'admin'"), engine)
```

---

## 9. Pipeline Analisis Data Lengkap

### Alur Kerja Standar (Standard Workflow)

```
1. LOAD DATA      → Baca dari CSV/SQL/API
       ↓
2. EXPLORE        → Info, describe, cek missing values
       ↓
3. CLEAN          → Handle missing data, outlier, tipe data
       ↓
4. TRANSFORM      → Feature engineering, encoding, scaling
       ↓
5. ANALYZE        → Statistik deskriptif, groupby, pivot
       ↓
6. VISUALIZE      → Plot grafik untuk insight
       ↓
7. MODEL (opsional)→ Machine learning prediction/classification
       ↓
8. REPORT         → Kesimpulan & rekomendasi
```

### Contoh Pipeline Lengkap

Lihat file `09_pipeline_lengkap.py` untuk implementasi penuh yang mencakup:
- ✅ Load data dari CSV/SQL
- ✅ Exploratory Data Analysis (EDA)
- ✅ Data cleaning & preprocessing
- ✅ Feature engineering
- ✅ Visualisasi interaktif
- ✅ Machine learning model
- ✅ Evaluasi & reporting

---

## 📚 Sumber Belajar Tambahan

| Topik | Link |
|-------|------|
| NumPy Docs | https://numpy.org/doc/ |
| Pandas Docs | https://pandas.pydata.org/docs/ |
| Matplotlib Gallery | https://matplotlib.org/stable/gallery/index.html |
| Seaborn Tutorial | https://seaborn.pydata.org/tutorial.html |
| Scikit-learn User Guide | https://scikit-learn.org/stable/user_guide.html |
| Kaggle (dataset + tutorial) | https://www.kaggle.com/ |

---

> 📝 *Panduan ini dibuat untuk membantu Anda memulai data analysis dengan Python. Selamat belajar! 🚀*

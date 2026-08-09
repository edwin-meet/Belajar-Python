# 📊 Data Analysis - Analisis Data dengan Python

## Panduan
| File | Topik | Deskripsi |
|------|-------|-----------|
| [PANDUAN-DATA-ANALYSIS.md](PANDUAN-DATA-ANALYSIS.md) | **Panduan Lengkap** | 9 bab: NumPy, Pandas, Visualisasi, ML, SciPy, Dask + library tambahan |

## Contoh Program (Jalankan Langsung)

### Level 1 - Dasar
| File | Topik | Cara Jalankan |
|------|-------|---------------|
| [01_numpy_basics.py](01_numpy_basics.py) | **NumPy** - Array, operasi numerik, statistik, aljabar linear | `python 01_numpy_basics.py` |

### Level 2 - Manipulasi Data & Visualisasi
| File | Topik | Cara Jalankan |
|------|-------|---------------|
| [02_pandas_dataframes.py](02_pandas_dataframes.py) | **Pandas** - DataFrame, groupby, merge, time series | `python 02_pandas_dataframes.py` |
| [03_visualization.py](03_visualization.py) | **Matplotlib & Seaborn** - Line chart, scatter, heatmap, dashboard | `python 03_visualization.py` |

### Level 3 - Machine Learning & Pipeline
| File | Topik | Cara Jalankan |
|------|-------|---------------|
| [04_scikit_learn_ml.py](04_scikit_learn_ml.py) | **Scikit-learn** - Regresi, klasifikasi, clustering, PCA | `python 04_scikit_learn_ml.py` |
| [05_pipeline_lengkap.py](05_pipeline_lengkap.py) | **Pipeline Lengkap** - Load → Clean → Analyze → Visualize → ML Model | `python 05_pipeline_lengkap.py` |

---

## 📋 Library yang Digunakan

| Library | Fungsi | Instalasi |
|---------|--------|-----------|
| **NumPy** | Komputasi numerik, array multidimensi | `pip install numpy` |
| **Pandas** | Manipulasi & analisis data (DataFrame) | `pip install pandas` |
| **Matplotlib** | Visualisasi grafik dasar | `pip install matplotlib` |
| **Seaborn** | Visualisasi statistik yang cantik | `pip install seaborn` |
| **Scikit-learn** | Machine learning (regresi, klasifikasi, clustering) | `pip install scikit-learn` |

### Library Tambahan (di panduan)
| Library | Fungsi |
|---------|--------|
| **SciPy** | Komputasi ilmiah (optimisasi, statistik lanjutan) |
| **Dask** | Big data processing (data > RAM) |
| **Plotly** | Visualisasi interaktif (bisa zoom/hover di browser) |
| **Polars** | Alternatif Pandas yang lebih cepat |

---

## 🚀 Cara Memulai

### Instalasi Dependencies
```bash
pip install numpy pandas matplotlib seaborn scikit-learn
```

### Alur Belajar
1. Baca `PANDUAN-DATA-ANALYSIS.md` sebagai referensi utama
2. Jalankan `01_numpy_basics.py` sampai paham konsep array
3. Lanjut ke `02_pandas_dataframes.py` untuk manipulasi data
4. Pelajari visualisasi di `03_visualization.py`
5. Eksplorasi ML di `04_scikit_learn_ml.py`
6. Gabungkan semua di `05_pipeline_lengkap.py`

---

## 📊 Output yang Dihasilkan

| File | Output |
|------|--------|
| 02_pandas_dataframes.py | `demo_data.csv` (data karyawan) |
| 03_visualization.py | Multiple PNG files (line chart, bar chart, scatter, heatmap, dashboard) |
| 05_pipeline_lengkap.py | `pipeline_dashboard.png` + analisis lengkap di console |

# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
SCIKIT-LEARN - Machine Learning dengan Python
============================================
Jalankan: python 04_scikit_learn_ml.py
Instalasi: pip install scikit-learn numpy pandas matplotlib seaborn
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.cluster import KMeans
from sklearn.metrics import (accuracy_score, mean_squared_error, r2_score,
                             classification_report, confusion_matrix)
from sklearn.datasets import load_iris, fetch_california_housing
import matplotlib.pyplot as plt
import seaborn as sns

print("=" * 50)
print("   SCIKIT-LEARN - MACHINE LEARNING")
print("=" * 50)


# ============================================
# 1. REGRESI LINEAR (Prediksi Nilai Kontinu)
# ============================================

print("\n" + "=" * 40)
print("[1] REGRESI LINEAR - Prediksi Gaji")
print("=" * 40)

# Buat data simulasi: hubungan antara pengalaman kerja dan gaji
np.random.seed(42)
n_samples = 200

data_regresi = pd.DataFrame({
    'pengalaman_tahun': np.random.randint(0, 30, n_samples),
    'pendidikan': np.random.choice([1, 2, 3], n_samples),  # 1=SMA, 2=S1, 3=S2
    'skor_test': np.random.normal(75, 15, n_samples).clip(40, 100)
})

# Target: gaji (dipengaruhi oleh fitur + noise)
data_regresi['gaji_juta'] = (
    3 +                              # base salary
    1.5 * data_regresi['pengalaman_tahun'] +   # pengalaman berpengaruh positif
    2 * data_regresi['pendidikan'] +            # pendidikan berpengaruh positif
    0.1 * data_regresi['skor_test'] +           # skor test berpengaruh kecil
    np.random.normal(0, 3, n_samples)           # noise/randomness
).clip(lower=3)  # pastikan tidak negatif

print(f"\n📊 Dataset Regresi: {len(data_regresi)} sampel")
print(f"   Fitur: pengalaman_tahun, pendidikan, skor_test")
print(f"   Target: gaji_juta (juta rupiah)")
print(f"\n📌 Statistik target:")
print(f"   Mean: Rp {data_regresi['gaji_juta'].mean():.1f} juta")
print(f"   Min:  Rp {data_regresi['gaji_juta'].min():.1f} juta")
print(f"   Max:  Rp {data_regresi['gaji_juta'].max():.1f} juta")

# Split data: 80% training, 20% testing
X = data_regresi[['pengalaman_tahun', 'pendidikan', 'skor_test']]
y = data_regresi['gaji_juta']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\n📌 Split Data:")
print(f"   Training: {len(X_train)} sampel")
print(f"   Testing:  {len(X_test)} sampel")

# Scaling fitur (normalisasi)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Training model Linear Regression
model_regresi = LinearRegression()
model_regresi.fit(X_train_scaled, y_train)

# Evaluasi model
y_pred = model_regresi.predict(X_test_scaled)

print(f"\n📊 Hasil Evaluasi Model Regresi:")
print(f"   R² Score:    {r2_score(y_test, y_pred):.4f} (1 = sempurna)")
print(f"   MSE:         {mean_squared_error(y_test, y_pred):.2f}")
print(f"   RMSE:        {np.sqrt(mean_squared_error(y_test, y_pred)):.2f}")

# Coefficients (pengaruh setiap fitur)
print(f"\n📌 Koefisien Model:")
for feature, coef in zip(X.columns, model_regresi.coef_):
    print(f"   {feature}: {coef:+.4f}")
print(f"   Intercept:  {model_regresi.intercept_:.4f}")

# Prediksi contoh
contoh = pd.DataFrame({
    'pengalaman_tahun': [10],
    'pendidikan': [2],
    'skor_test': [80]
})
contoh_scaled = scaler.transform(contoh)
prediksi_gaji = model_regresi.predict(contoh_scaled)[0]
print(f"\n📌 Prediksi Contoh:")
print(f"   Pengalaman: 10 tahun, Pendidikan: S1, Skor Test: 80")
print(f"   Gaji Diprediksi: Rp {prediksi_gaji:.1f} juta")


# ============================================
# 2. RANDOM FOREST REGRESSOR (Lebih Powerful)
# ============================================

print("\n" + "=" * 40)
print("[2] RANDOM FOREST REGRESSOR")
print("=" * 40)

rf_regressor = GradientBoostingRegressor(n_estimators=100, random_state=42)
rf_regressor.fit(X_train_scaled, y_train)

y_pred_rf = rf_regressor.predict(X_test_scaled)

print(f"\n📊 Hasil Evaluasi Random Forest:")
print(f"   R² Score:    {r2_score(y_test, y_pred_rf):.4f}")
print(f"   RMSE:        {np.sqrt(mean_squared_error(y_test, y_pred_rf)):.2f}")

# Feature importance (fitur mana yang paling berpengaruh)
importances = rf_regressor.feature_importances_
print(f"\n📌 Feature Importance:")
for feature, imp in sorted(zip(X.columns, importances), key=lambda x: -x[1]):
    bar = "█" * int(imp * 50)
    print(f"   {feature}: {bar} ({imp:.3f})")


# ============================================
# 3. KLASIFIKASI (Prediksi Kategori)
# ============================================

print("\n" + "=" * 40)
print("[3] KLASIFIKASI - Dataset Iris (Bunga)")
print("=" * 40)

# Load dataset Iris (built-in di scikit-learn)
iris = load_iris()
X_iris = pd.DataFrame(iris.data, columns=iris.feature_names)
y_iris = iris.target

print(f"\n📊 Dataset Iris: {len(X_iris)} sampel")
print(f"   Fitur: {', '.join(iris.feature_names)}")
print(f"   Kelas: {', '.join(iris.target_names)}")
print(f"   Distribusi kelas:")
for name, count in zip(iris.target_names, np.bincount(y_iris)):
    print(f"     {name}: {count} sampel")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_iris, y_iris, test_size=0.2, random_state=42, stratify=y_iris
)

print(f"\n📌 Split Data:")
print(f"   Training: {len(X_train)} sampel")
print(f"   Testing:  {len(X_test)} sampel")


# --- Model 1: Logistic Regression ---
print("\n--- Model 1: Logistic Regression ---")
lr_model = LogisticRegression(max_iter=200, random_state=42)
lr_model.fit(X_train, y_train)

y_pred_lr = lr_model.predict(X_test)
accuracy_lr = accuracy_score(y_test, y_pred_lr)

print(f"   Accuracy: {accuracy_lr:.4f}")
print(f"\n   Classification Report:")
report = classification_report(y_test, y_pred_lr, target_names=iris.target_names)
for line in report.split('\n'):
    print(f"     {line}")


# --- Model 2: Random Forest Classifier ---
print("\n--- Model 2: Random Forest Classifier ---")
rf_classifier = RandomForestClassifier(n_estimators=100, random_state=42)
rf_classifier.fit(X_train, y_train)

y_pred_rf_class = rf_classifier.predict(X_test)
accuracy_rf = accuracy_score(y_test, y_pred_rf_class)

print(f"   Accuracy: {accuracy_rf:.4f}")

# Feature importance untuk klasifikasi
print(f"\n📌 Feature Importance (Random Forest):")
for feature, imp in sorted(zip(iris.feature_names, rf_classifier.feature_importances_), key=lambda x: -x[1]):
    bar = "█" * int(imp * 50)
    print(f"   {feature}: {bar} ({imp:.3f})")


# --- Cross-Validation (Evaluasi Lebih Robust) ---
print("\n--- Cross-Validation (5-fold) ---")
cv_scores_lr = cross_val_score(LogisticRegression(max_iter=200), X_iris, y_iris, cv=5)
cv_scores_rf = cross_val_score(RandomForestClassifier(n_estimators=100), X_iris, y_iris, cv=5)

print(f"   Logistic Regression: {cv_scores_lr.mean():.4f} ± {cv_scores_lr.std():.4f}")
print(f"   Random Forest:       {cv_scores_rf.mean():.4f} ± {cv_scores_rf.std():.4f}")


# ============================================
# 4. HYPERPARAMETER TUNING (Grid Search)
# ============================================

print("\n" + "=" * 40)
print("[4] HYPERPARAMETER TUNING - GridSearchCV")
print("=" * 40)

# Parameter yang akan diuji
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [3, 5, 10, None],
    'min_samples_split': [2, 5]
}

grid_search = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid,
    cv=5,              # 5-fold cross-validation
    scoring='accuracy',
    n_jobs=-1          # gunakan semua CPU cores
)

print(f"\n🔍 Testing {len(param_grid['n_estimators'])} x {len(param_grid['max_depth'])} x {len(param_grid['min_samples_split'])} = "
      f"{len(param_grid['n_estimators'])*len(param_grid['max_depth'])*len(param_grid['min_samples_split'])} kombinasi parameter...")

grid_search.fit(X_train, y_train)

print(f"\n📊 Hasil Grid Search:")
print(f"   Best Parameters: {grid_search.best_params_}")
print(f"   Best CV Score:   {grid_search.best_score_:.4f}")

# Test dengan model terbaik
best_model = grid_search.best_estimator_
y_pred_best = best_model.predict(X_test)
print(f"   Test Accuracy:   {accuracy_score(y_test, y_pred_best):.4f}")


# ============================================
# 5. CLUSTERING (Unsupervised Learning)
# ============================================

print("\n" + "=" * 40)
print("[5] CLUSTERING - K-Means")
print("=" * 40)

# Buat data simulasi untuk clustering
np.random.seed(42)
data_cluster = pd.DataFrame({
    'fitur_1': np.concatenate([
        np.random.normal(5, 1, 50),   # cluster 1
        np.random.normal(10, 1, 50),  # cluster 2
        np.random.normal(15, 1, 50)   # cluster 3
    ]),
    'fitur_2': np.concatenate([
        np.random.normal(5, 1, 50),
        np.random.normal(10, 1, 50),
        np.random.normal(15, 1, 50)
    ])
})

# K-Means clustering dengan k=3
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
clusters = kmeans.fit_predict(data_cluster)

data_cluster['cluster'] = clusters

print(f"\n📊 Hasil Clustering:")
for cluster_id in range(3):
    cluster_data = data_cluster[data_cluster['cluster'] == cluster_id]
    print(f"   Cluster {cluster_id}:")
    print(f"     Ukuran:  {len(cluster_data)} titik")
    print(f"     Center:  ({kmeans.cluster_centers_[cluster_id][0]:.2f}, "
          f"{kmeans.cluster_centers_[cluster_id][1]:.2f})")

# Silhouette score (seberapa baik clustering)
from sklearn.metrics import silhouette_score
sil_score = silhouette_score(data_cluster[['fitur_1', 'fitur_2']], clusters)
print(f"\n   Silhouette Score: {sil_score:.4f} (1 = sempurna)")


# ============================================
# 6. DIMENSIONALITY REDUCTION (PCA)
# ============================================

print("\n" + "=" * 40)
print("[6] PCA - Dimensionality Reduction")
print("=" * 40)

from sklearn.decomposition import PCA

# Scaling data Iris
scaler_iris = StandardScaler()
X_scaled = scaler_iris.fit_transform(X_iris)

# PCA: turunkan dari 4 fitur ke 2 komponen utama
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

print(f"\n📊 Hasil PCA:")
print(f"   Variance explained by PC1: {pca.explained_variance_ratio_[0]:.2%}")
print(f"   Variance explained by PC2: {pca.explained_variance_ratio_[1]:.2%}")
print(f"   Total variance retained:   {sum(pca.explained_variance_ratio_):.2%}")

# Cumulative variance (berapa komponen yang dibutuhkan untuk 95% variance)
cumulative = np.cumsum(pca.explained_variance_ratio_)
n_for_95 = np.argmax(cumulative >= 0.95) + 1
print(f"   Komponen untuk 95% variance: {n_for_95}")


# ============================================
# 7. PREPROCESSING DATA UNTUK ML
# ============================================

print("\n" + "=" * 40)
print("[7] PREPROCESSING - Feature Engineering")
print("=" * 40)

# Data dengan variabel kategorikal dan numerik
df_ml = pd.DataFrame({
    'umur': [25, 30, 35, 28, 42, 31],
    'gaji_juta': [5, 7, 9, 6, 12, 8],
    'departemen': ['IT', 'HR', 'IT', 'Finance', 'IT', 'Marketing'],
    'kota': ['Jakarta', 'Bandung', 'Jakarta', 'Surabaya', 'Jakarta', 'Medan']
})

print(f"\n📌 Data Original:")
print(df_ml.to_string(index=False))

# One-hot encoding (untuk variabel kategorikal)
df_encoded = pd.get_dummies(df_ml, columns=['departemen', 'kota'], prefix=['dept', 'city'])
print(f"\n📌 Setelah One-Hot Encoding ({len(df_encoded.columns)} kolom):")
print(df_encoded.head(3).to_string(index=False))

# Scaling (normalisasi fitur numerik)
numerical_cols = ['umur', 'gaji_juta']
scaler_ml = StandardScaler()
df_encoded[numerical_cols] = scaler_ml.fit_transform(df_encoded[numerical_cols])
print(f"\n📌 Setelah Scaling:")
print(df_encoded[numerical_cols].describe().round(2).to_string())


# ============================================
# 8. EVALUASI MODEL - Confusion Matrix
# ============================================

print("\n" + "=" * 40)
print("[8] CONFUSION MATRIX")
print("=" * 40)

cm = confusion_matrix(y_test, y_pred_rf_class)
print(f"\n📊 Confusion Matrix:")
print(f"   Predicted →")
print(f"   Actual ↓")
for i, actual in enumerate(iris.target_names):
    row = ""
    for j, predicted in enumerate(iris.target_names):
        tp = "TP " if i == j else ""
        row += f"  {cm[i][j]:3d} {tp}"
    print(f"   {actual[:10]:<10}{row}")

# Accuracy per kelas (recall)
print(f"\n📌 Recall per Kelas:")
for i, name in enumerate(iris.target_names):
    recall = cm[i][i] / cm[i].sum() if cm[i].sum() > 0 else 0
    print(f"   {name}: {recall:.2%}")


# ============================================
# RINGKASAN ALUR ML
# ============================================

print("\n" + "=" * 40)
print("RINGKASAN: Alur Kerja Machine Learning")
print("=" * 40)
workflow = """
1. LOAD DATA          → Baca dari CSV/SQL/API/dataset built-in
       ↓
2. EXPLORE            → Info, describe, cek distribusi & missing values
       ↓
3. PREPROCESS         → Handle missing data, encoding kategorikal, scaling
       ↓
4. SPLIT DATA         → Training (80%) + Testing (20%)
       ↓
5. CHOOSE MODEL       → Regresi / Klasifikasi / Clustering
       ↓
6. TRAIN              → model.fit(X_train, y_train)
       ↓
7. EVALUATE           → Accuracy, R², MSE, Cross-validation
       ↓
8. TUNE PARAMETERS    → GridSearchCV untuk hyperparameter optimal
       ↓
9. PREDICT            → model.predict(X_test) atau data baru
"""
print(workflow)


# ============================================
# SELESAI
# ============================================

print("\n" + "=" * 50)
print("   Scikit-Learn Demo Selesai!")
print("=" * 50)

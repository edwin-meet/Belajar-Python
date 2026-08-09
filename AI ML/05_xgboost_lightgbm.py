# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
ML KLASIK - XGBoost vs LightGBM Comparison
============================================
Jalankan: python 05_xgboost_lightgbm.py
Instalasi: pip install xgboost lightgbm scikit-learn numpy pandas matplotlib
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, roc_auc_score, confusion_matrix,
                             classification_report)
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.datasets import make_classification, load_breast_cancer
import time

print("=" * 55)
print("   📊 ML KLASIK - XGBoost vs LightGBM")
print("=" * 55)

# ============================================
# 1. MEMBUAT DATASET SYNTHETIC
# ============================================

print("\n" + "=" * 45)
print("[1] DATA PREPARATION - Dataset Sintetis")
print("=" * 45)

np.random.seed(42)

# Buat dataset klasifikasi biner (2 kelas)
X, y = make_classification(
    n_samples=5000,           # Jumlah sample
    n_features=20,            # Jumlah fitur
    n_informative=15,         # Fitur yang informatif
    n_redundant=3,            # Fitur redundan
    n_classes=2,              # Binary classification
    weights=[0.7, 0.3],       # Class imbalance (70% kelas 0, 30% kelas 1)
    random_state=42
)

# Konversi ke DataFrame dengan nama fitur yang bermakna
feature_names = [f'fitur_{i}' for i in range(20)]
df = pd.DataFrame(X, columns=feature_names)
df['target'] = y

print(f"\n📌 Dataset Statistics:")
print(f"   Total samples: {len(df):,}")
print(f"   Features:      {X.shape[1]}")
print(f"   Classes:       {np.unique(y)}")
print(f"   Class 0:       {(y==0).sum():,} ({100*(y==0).mean():.1f}%)")
print(f"   Class 1:       {(y==1).sum():,} ({100*(y==1).mean():.1f}%)")

# Split data: 70% train, 15% val, 15% test
X_train_full, X_test, y_train_full, y_test = train_test_split(
    X, y, test_size=0.15, random_state=42, stratify=y
)
X_train, X_val, y_train, y_val = train_test_split(
    X_train_full, y_train_full, test_size=0.176, random_state=42, stratify=y_train_full
)  # 0.176 ≈ 15% dari total

print(f"\n📌 Data Split:")
print(f"   Training:  {len(X_train):,} samples")
print(f"   Validation:{len(X_val):,} samples")
print(f"   Testing:   {len(X_test):,} samples")

# ============================================
# 2. XGBOOST - Extreme Gradient Boosting
# ============================================

print("\n" + "=" * 45)
print("[2] XGBOOST - Training & Evaluasi")
print("=" * 45)

import xgboost as xgb

# Inisialisasi model XGBoost
xgb_model = xgb.XGBClassifier(
    n_estimators=100,          # Jumlah tree
    max_depth=6,               # Kedalaman maksimal per tree
    learning_rate=0.1,         # Learning rate (step size)
    subsample=0.8,             # 80% data per iteration
    colsample_bytree=0.8,      # 80% fitur per tree
    min_child_weight=3,        # Minimal weight di leaf node
    gamma=0.1,                 # Minimal loss reduction untuk split
    reg_alpha=0.1,             # L1 regularization (Lasso)
    reg_lambda=1.0,            # L2 regularization (Ridge)
    eval_metric='auc',         # Metrik evaluasi: AUC-ROC
    use_label_encoder=False,   # Untuk versi terbaru XGBoost
    random_state=42,
    n_jobs=-1                  # Pakai semua CPU cores
)

print(f"\n📌 XGBoost Configuration:")
config = xgb_model.get_params()
for key in ['n_estimators', 'max_depth', 'learning_rate', 'subsample',
            'colsample_bytree', 'reg_alpha', 'reg_lambda']:
    print(f"   {key:<20}: {config[key]}")

# Training (XGBoost 3.x API)
start_time = time.time()
xgb_model.fit(
    X_train, y_train,
    eval_set=[(X_val, y_val)],     # Validation set untuk monitoring
    verbose=False                  # Tidak print setiap epoch
)

xgb_train_time = time.time() - start_time
# XGBoost 3.x: best_iteration mungkin tidak ada tanpa early stopping
best_xgb_iter = getattr(xgb_model, 'best_iteration', xgb_model.n_estimators - 1)

print(f"\n📌 XGBoost Training Results:")
print(f"   Training time:     {xgb_train_time:.2f} seconds")
print(f"   Best iteration:    {best_xgb_iter}")
print(f"   Trees used:        {best_xgb_iter + 1}")

# Evaluasi XGBoost
y_pred_xgb = xgb_model.predict(X_test)
y_proba_xgb = xgb_model.predict_proba(X_test)[:, 1]

xgb_accuracy = accuracy_score(y_test, y_pred_xgb)
xgb_auc = roc_auc_score(y_test, y_proba_xgb)
xgb_f1 = f1_score(y_test, y_pred_xgb)

print(f"\n📌 XGBoost Metrics:")
print(f"   Accuracy:  {xgb_accuracy:.4f}")
print(f"   AUC-ROC:   {xgb_auc:.4f}")
print(f"   F1 Score:  {xgb_f1:.4f}")

# Feature importance (XGBoost)
importances_xgb = xgb_model.feature_importances_
top_features_xgb = np.argsort(importances_xgb)[::-1][:5]

print(f"\n📌 XGBoost - Top 5 Fitur Penting:")
for i, idx in enumerate(top_features_xgb):
    bar_len = int(importances_xgb[idx] * 1000)
    bar = '█' * min(bar_len, 40)
    print(f"   {i+1}. {feature_names[idx]:<12}: {importances_xgb[idx]:.4f} |{bar}")

# ============================================
# 3. LIGHTGBM - Light Gradient Boosting Machine
# ============================================

print("\n" + "=" * 45)
print("[3] LIGHTGBM - Training & Evaluasi")
print("=" * 45)

import lightgbm as lgb

# Siapkan data untuk LightGBM
train_data = lgb.Dataset(X_train, label=y_train)
val_data = lgb.Dataset(X_val, label=y_val, reference=train_data)

# Parameter LightGBM
lgb_params = {
    'objective': 'binary',                    # Binary classification
    'metric': ['auc', 'binary_logloss'],      # Metrik evaluasi
    'verbose': -1,                            # Silent mode
    'num_leaves': 31,                         # Jumlah leaf per tree (2^max_depth)
    'learning_rate': 0.05,                    # Learning rate lebih kecil = stabil
    'feature_fraction': 0.8,                  # Sama dengan colsample_bytree
    'bagging_fraction': 0.8,                  # Sama dengan subsample
    'bagging_freq': 5,                        # Frekuensi bagging
    'min_child_samples': 20,                  # Minimal sample di leaf
    'reg_alpha': 0.1,                         # L1 regularization
    'reg_lambda': 1.0,                        # L2 regularization
    'seed': 42                                # Random seed
}

# Training dengan validation
start_time = time.time()
lgb_model = lgb.train(
    lgb_params,
    train_data,
    num_boost_round=200,          # Iterasi
    valid_sets=[val_data],        # Validation set untuk monitoring
)

lgb_train_time = time.time() - start_time
best_lgb_iter = getattr(lgb_model, 'best_iteration', 199)

print(f"\n📌 LightGBM Training Results:")
print(f"   Training time:     {lgb_train_time:.2f} seconds")
print(f"   Best iteration:    {best_lgb_iter}")
print(f"   Trees used:        {best_lgb_iter + 1}")

# Evaluasi LightGBM
y_pred_lgb = (lgb_model.predict(X_test) >= 0.5).astype(int)
y_proba_lgb = lgb_model.predict(X_test)

lgb_accuracy = accuracy_score(y_test, y_pred_lgb)
lgb_auc = roc_auc_score(y_test, y_proba_lgb)
lgb_f1 = f1_score(y_test, y_pred_lgb)

print(f"\n📌 LightGBM Metrics:")
print(f"   Accuracy:  {lgb_accuracy:.4f}")
print(f"   AUC-ROC:   {lgb_auc:.4f}")
print(f"   F1 Score:  {lgb_f1:.4f}")

# Feature importance (LightGBM)
importances_lgb = lgb_model.feature_importance(importance_type='gain')
top_features_lgb = np.argsort(importances_lgb)[::-1][:5]

print(f"\n📌 LightGBM - Top 5 Fitur Penting:")
for i, idx in enumerate(top_features_lgb):
    bar_len = int(importances_lgb[idx] / importances_lgb.max() * 40)
    bar = '█' * min(bar_len, 40)
    print(f"   {i+1}. {feature_names[idx]:<12}: {importances_lgb[idx]:.2f} |{bar}")

# ============================================
# 4. PERBANDINGAN XGBOOST vs LIGHTGBM
# ============================================

print("\n" + "=" * 45)
print("[4] COMPARISON - XGBoost vs LightGBM")
print("=" * 45)

# Buat tabel perbandingan
comparison = pd.DataFrame({
    'Metric': ['Accuracy', 'AUC-ROC', 'F1 Score', 'Training Time (s)', 'Best Iterations'],
    'XGBoost': [xgb_accuracy, xgb_auc, xgb_f1, xgb_train_time, best_xgb_iter + 1],
    'LightGBM': [lgb_accuracy, lgb_auc, lgb_f1, lgb_train_time, best_lgb_iter + 1]
})

print(f"\n📌 Perbandingan Lengkap:")
print(comparison.to_string(index=False))

# Speed comparison
speed_ratio = xgb_train_time / lgb_train_time if lgb_train_time > 0 else float('inf')
print(f"\n📌 Speed Comparison:")
print(f"   XGBoost:     {xgb_train_time:.3f}s")
print(f"   LightGBM:    {lgb_train_time:.3f}s")
print(f"   LightGBM {speed_ratio:.1f}x {'lebih cepat' if speed_ratio > 1 else 'lebih lambat'} dari XGBoost")

# ============================================
# 5. HYPERPARAMETER TUNING (XGBoost)
# ============================================

print("\n" + "=" * 45)
print("[5] HYPERPARAMETER TUNING - Grid Search")
print("=" * 45)

# Parameter grid untuk tuning
param_grid = {
    'max_depth': [3, 5, 7],
    'learning_rate': [0.01, 0.1],
    'n_estimators': [50, 100]
}

grid_search = GridSearchCV(
    xgb.XGBClassifier(
        use_label_encoder=False,
        eval_metric='logloss',
        random_state=42
    ),
    param_grid,
    cv=3,                    # 3-fold cross-validation
    scoring='roc_auc',       # Optimize untuk AUC-ROC
    n_jobs=-1,               # Parallel processing
    verbose=0
)

start_time = time.time()
grid_search.fit(X_train, y_train)
tuning_time = time.time() - start_time

print(f"\n📌 Grid Search Results:")
print(f"   Parameters tested: {len(param_grid['max_depth']) * len(param_grid['learning_rate']) * len(param_grid['n_estimators'])}")
print(f"   CV folds:          3")
print(f"   Tuning time:       {tuning_time:.2f}s")
print(f"\n📌 Best Parameters:")
for param, value in grid_search.best_params_.items():
    print(f"   {param:<20}: {value}")
print(f"   Best CV AUC-ROC:  {grid_search.best_score_:.4f}")

# Evaluasi model terbaik
best_model = grid_search.best_estimator_
y_pred_best = best_model.predict(X_test)
best_auc = roc_auc_score(y_test, best_model.predict_proba(X_test)[:, 1])

print(f"\n📌 Best Model Test Metrics:")
print(f"   Accuracy:  {accuracy_score(y_test, y_pred_best):.4f}")
print(f"   AUC-ROC:   {best_auc:.4f}")
print(f"   F1 Score:  {f1_score(y_test, y_pred_best):.4f}")

# ============================================
# 6. CONFUSION MATRIX & CLASSIFICATION REPORT
# ============================================

print("\n" + "=" * 45)
print("[6] DETAILED EVALUATION - Confusion Matrix")
print("=" * 45)

def print_confusion_matrix(y_true, y_pred, model_name):
    """Print confusion matrix dalam format text"""
    cm = confusion_matrix(y_true, y_pred)
    tn, fp, fn, tp = cm.ravel()

    print(f"\n📌 {model_name} - Confusion Matrix:")
    print(f"   Predicted →")
    print(f"   Actual  ↓    Positif   Negatif")
    print(f"     Positif      {tp:>6,}   {fn:>6,}")
    print(f"     Negatif      {fp:>6,}   {tn:>6,}")

    # Hitung metrics manual
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    specificity = tn / (tn + fp) if (tn + fp) > 0 else 0

    print(f"\n   Precision:   {precision:.4f} (TP / Predicted Positive)")
    print(f"   Recall:      {recall:.4f} (TP / Actual Positive)")
    print(f"   Specificity: {specificity:.4f} (TN / Actual Negative)")

print_confusion_matrix(y_test, y_pred_xgb, "XGBoost")
print_confusion_matrix(y_test, y_pred_lgb, "LightGBM")

# Classification report XGBoost
print(f"\n📌 XGBoost - Classification Report:")
report = classification_report(
    y_test, y_pred_xgb,
    target_names=['Kelas 0 (Negatif)', 'Kelas 1 (Positif)'],
    zero_division=0
)
for line in report.split('\n'):
    print(f"   {line}")

# ============================================
# 7. CROSS-VALIDATION COMPARISON
# ============================================

print("\n" + "=" * 45)
print("[7] CROSS-VALIDATION - Stabilitas Model")
print("=" * 45)

# XGBoost cross-validation
xgb_cv = xgb.XGBClassifier(
    n_estimators=100, max_depth=6, learning_rate=0.1,
    use_label_encoder=False, eval_metric='logloss', random_state=42
)
xgb_cv_scores = cross_val_score(xgb_cv, X, y, cv=5, scoring='roc_auc')

# LightGBM cross-validation (manual karena API berbeda)
lgb_cv_scores = []
from sklearn.model_selection import KFold
kf = KFold(n_splits=5, shuffle=True, random_state=42)

for train_idx, val_idx in kf.split(X):
    X_tr, X_va = X[train_idx], X[val_idx]
    y_tr, y_va = y[train_idx], y[val_idx]

    train_d = lgb.Dataset(X_tr, label=y_tr)
    model = lgb.train(lgb_params, train_d, num_boost_round=100)
    preds = model.predict(X_va)
    lgb_cv_scores.append(roc_auc_score(y_va, preds))

print(f"\n📌 5-Fold Cross-Validation (AUC-ROC):")
print(f"   {'Fold':<8} | {'XGBoost':>10} | {'LightGBM':>10}")
print(f"   {'-'*35}")
for i in range(5):
    print(f"   Fold {i+1:<3}  | {xgb_cv_scores[i]:>10.4f} | {lgb_cv_scores[i]:>10.4f}")

print(f"\n📌 Summary:")
print(f"   XGBoost:  mean={xgb_cv_scores.mean():.4f}, std={xgb_cv_scores.std():.4f}")
print(f"   LightGBM: mean={np.mean(lgb_cv_scores):.4f}, std={np.std(lgb_cv_scores):.4f}")

# ============================================
# RINGKASAN
# ============================================

print("\n" + "=" * 45)
print("📝 RINGKASAN - XGBoost vs LightGBM")
print("=" * 45)

summary = """
XGBoost (eXtreme Gradient Boosting):
✅ Kelebihan:
   • Stabil, jarang overfit dengan tuning yang tepat
   • Built-in handling untuk missing values
   • Regularization kuat (L1 + L2)
   • Dokumentasi lengkap & komunitas besar

⚠️ Kekurangan:
   • Lebih lambat pada dataset besar (> 1M rows)
   • Membutuhkan lebih banyak memori

LightGBM (Light Gradient Boosting Machine):
✅ Kelebihan:
   • ⚡ Jauh lebih cepat (histogram-based algorithm)
   • Hemat memori (Leaf-wise tree growth)
   • Native support untuk kategori features
   • Cocok untuk big data & kompetisi Kaggle

⚠️ Kekurangan:
   • Lebih mudah overfitting pada dataset kecil
   • Perlu tuning yang lebih hati-hati
   • Leaf-wise growth bisa bias ke satu arah

Kapan Pakai Apa?
• Dataset kecil (< 100K rows)    → XGBoost (lebih stabil)
• Dataset besar (> 1M rows)      → LightGBM (lebih cepat)
• Banyak fitur kategorikal       → LightGBM / CatBoost
• Production stability           → XGBoost (teruji lebih lama)
• Kaggle competition             → Coba keduanya, ensemble jika perlu

Tips Tuning:
1. Mulai dengan learning_rate=0.1, n_estimators=100
2. Tune max_depth/num_leaves terlebih dahulu
3. Turunkan learning_rate & naikkan n_estimators untuk fine-tuning
4. Gunakan early stopping untuk prevent overfitting
5. Cross-validation untuk evaluasi yang reliable
"""

print(summary)

print("=" * 45)
print("   ✅ XGBoost vs LightGBM Demo Selesai!")
print("=" * 45)

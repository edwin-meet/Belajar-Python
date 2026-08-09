# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
MODEL DEPLOYMENT - FastAPI + ONNX Runtime
============================================
Jalankan: python 06_model_deployment.py
Instalasi: pip install fastapi uvicorn onnxruntime scikit-learn joblib numpy
"""

import numpy as np
import json
import time

print("=" * 55)
print("   🚀 MODEL DEPLOYMENT - FastAPI + ONNX")
print("=" * 55)

# ============================================
# 1. TRAIN & SAVE MODEL (scikit-learn)
# ============================================

print("\n" + "=" * 45)
print("[1] TRAINING - Latih Model scikit-learn")
print("=" * 45)

from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.datasets import make_classification
import joblib

# Buat dataset
np.random.seed(42)
X, y = make_classification(
    n_samples=3000,
    n_features=10,
    n_informative=8,
    n_redundant=2,
    n_classes=3,              # Multi-class classification
    weights=[0.5, 0.3, 0.2],  # Class imbalance
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\n📌 Dataset:")
print(f"   Samples: {len(X):,}")
print(f"   Features: {X.shape[1]}")
print(f"   Classes: {np.unique(y)} (multi-class)")
print(f"   Train/Test split: {len(X_train):,} / {len(X_test):,}")

# Training 3 model berbeda untuk perbandingan
models = {
    'Logistic Regression': LogisticRegression(max_iter=1000),
    'Random Forest': RandomForestClassifier(n_estimators=50, random_state=42),
    'Gradient Boosting': GradientBoostingClassifier(n_estimators=50, random_state=42)
}

results = {}
for name, model in models.items():
    start = time.time()
    model.fit(X_train, y_train)
    train_time = time.time() - start

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    results[name] = {'model': model, 'accuracy': acc, 'train_time': train_time}

    print(f"\n📌 {name}:")
    print(f"   Training time: {train_time:.3f}s")
    print(f"   Test Accuracy: {acc:.4f}")

# Simpan model terbaik (Random Forest untuk demo)
best_model = results['Random Forest']['model']
joblib.dump(best_model, 'rf_model.pkl')
print(f"\n✅ Model disimpan ke 'rf_model.pkl'")

# ============================================
# 2. KONVERSI KE ONNX (Open Neural Network Exchange)
# ============================================

print("\n" + "=" * 45)
print("[2] ONNX - Konversi Model ke Format Universal")
print("=" * 45)

try:
    import sklearn_onnx
    from skl2onnx.common.data_types import FloatTensorType
    from skl2onnx import convert_sklearn

    # Konversi Random Forest ke ONNX
    initial_type = [('float_input', FloatTensorType([None, X.shape[1]]), 'floats')]
    onnx_model = convert_sklearn(
        best_model,
        'random_forest',
        initial_types=initial_type
    )

    # Simpan model ONNX
    with open('rf_model.onnx', 'wb') as f:
        f.write(onnx_model.SerializeToString())

    onnx_available = True
    print(f"\n✅ Model dikonversi ke ONNX")
    print(f"   Input shape:  [batch_size, {X.shape[1]}]")
    print(f"   Output file:  'rf_model.onnx'")

except ImportError:
    onnx_available = False
    print(f"\n💡 sklearn-onnx belum terinstall (opsional)")
    print(f"   Install: pip install sklearn-onnx")

# ============================================
# 3. ONNX RUNTIME - Inference dengan ONNX
# ============================================

print("\n" + "=" * 45)
print("[3] ONNX RUNTIME - Inference Lintas Framework")
print("=" * 45)

try:
    import onnxruntime as ort

    if onnx_available:
        # Load model ONNX
        session = ort.InferenceSession('rf_model.onnx')
        input_name = session.get_inputs()[0].name
        output_name = session.get_outputs()[0].name

        print(f"\n📌 ONNX Runtime Session:")
        print(f"   Input name:  {input_name}")
        print(f"   Output name: {output_name}")
        print(f"   Providers:   {session.get_providers()}")

        # Inference dengan ONNX Runtime
        test_sample = X_test[:5].astype(np.float32)

        start = time.time()
        onnx_predictions = session.run([output_name], {input_name: test_sample})[0]
        onnx_time = (time.time() - start) * 1000  # Convert to ms

        print(f"\n📌 ONNX Inference:")
        print(f"   Samples:     5")
        print(f"   Latency:     {onnx_time:.2f}ms")
        print(f"   Throughput:  {5/onnx_time*1000:.0f} samples/sec")

        # Bandingkan dengan scikit-learn langsung
        start = time.time()
        sklearn_predictions = best_model.predict(test_sample)
        sklearn_time = (time.time() - start) * 1000

        print(f"\n📌 Scikit-learn Inference:")
        print(f"   Latency:     {sklearn_time:.2f}ms")
        print(f"   Throughput:  {5/sklearn_time*1000:.0f} samples/sec")

        # Verifikasi prediksi sama
        match = np.array_equal(onnx_predictions, sklearn_predictions)
        print(f"\n✅ Prediksi ONNX == Scikit-learn: {match}")

    else:
        print(f"\n📌 Skipping (ONNX model not available)")

except ImportError as e:
    print(f"\n💡 ONNX Runtime error: {str(e)[:80]}")

# ============================================
# 4. FASTAPI - REST API untuk Model
# ============================================

print("\n" + "=" * 45)
print("[4] FASTAPI - Membangun REST API")
print("=" * 45)

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional

# Buat aplikasi FastAPI
app = FastAPI(
    title="ML Model API",
    description="REST API untuk prediksi model Machine Learning",
    version="1.0.0"
)

# Request/Response models (Pydantic)
class PredictionRequest(BaseModel):
    """Schema untuk request prediksi"""
    features: List[float] = Field(
        ...,
        description="Fitur input (10 dimensi)",
        example=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    )

class PredictionResponse(BaseModel):
    """Schema untuk response prediksi"""
    prediction: int = Field(..., description="Kelas yang diprediksi")
    probability: float = Field(..., description="Confidence score")
    class_name: str = Field(..., description="Nama kelas")

class BatchPredictionRequest(BaseModel):
    """Schema untuk batch prediction"""
    samples: List[PredictionRequest] = Field(
        ...,
        description="List sample untuk prediksi",
        min_items=1,
        max_items=100
    )

# Load model saat startup
@app.on_event("startup")
def load_model():
    global model
    model = joblib.load('rf_model.pkl')
    print(f"   Model loaded: Random Forest Classifier")

# Routes
@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "ML Model API is running!",
        "endpoints": [
            "GET  /             → Status",
            "POST /predict      → Single prediction",
            "POST /batch_predict→ Batch predictions",
            "GET  /health       → Health check"
        ]
    }

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    """Prediksi single sample"""
    try:
        # Validasi input
        if len(request.features) != 10:
            raise HTTPException(
                status_code=400,
                detail=f"Expected 10 features, got {len(request.features)}"
            )

        # Prediksi
        input_data = np.array([request.features])
        prediction = int(model.predict(input_data)[0])
        probability = float(model.predict_proba(input_data)[0].max())

        return PredictionResponse(
            prediction=prediction,
            probability=round(probability, 4),
            class_name=f"Kelas {prediction}"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/batch_predict")
def batch_predict(request: BatchPredictionRequest):
    """Prediksi multiple samples"""
    try:
        features = np.array([s.features for s in request.samples])
        predictions = model.predict(features)
        probabilities = model.predict_proba(features).max(axis=1)

        return {
            "predictions": [int(p) for p in predictions],
            "probabilities": [round(float(p), 4) for p in probabilities],
            "count": len(predictions)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "model_type": type(model).__name__
    }

print(f"\n📌 FastAPI App created:")
print(f"   Title:     ML Model API")
print(f"   Version:   1.0.0")
print(f"   Routes:    {len(app.routes)} endpoints")

# ============================================
# 5. TEST API (Simulasi Request)
# ============================================

print("\n" + "=" * 45)
print("[5] TESTING - Simulasi API Requests")
print("=" * 45)

from fastapi.testclient import TestClient
client = TestClient(app)

# Test GET /
response = client.get("/")
print(f"\n📌 GET /:")
print(f"   Status: {response.status_code}")
data = response.json()
for endpoint in data['endpoints']:
    print(f"   → {endpoint}")

# Test POST /predict (single sample)
test_data = PredictionRequest(features=X_test[0].tolist())
response = client.post("/predict", json=test_data.model_dump())
print(f"\n📌 POST /predict:")
print(f"   Status:     {response.status_code}")
result = response.json()
print(f"   Prediction: {result['prediction']}")
print(f"   Probability:{result['probability']:.4f}")
print(f"   Class name: {result['class_name']}")

# Test POST /batch_predict (multiple samples)
batch_data = BatchPredictionRequest(
    samples=[PredictionRequest(features=X_test[i].tolist()) for i in range(5)]
)
response = client.post("/batch_predict", json=batch_data.model_dump())
print(f"\n📌 POST /batch_predict (5 samples):")
print(f"   Status:      {response.status_code}")
result = response.json()
print(f"   Predictions: {result['predictions']}")
print(f"   Probabilities: {[f'{p:.3f}' for p in result['probabilities']]}")

# Test GET /health
response = client.get("/health")
print(f"\n📌 GET /health:")
print(f"   Status: {response.json()['status']}")
print(f"   Model loaded: {response.json()['model_loaded']}")

# ============================================
# 6. PERFORMANCE BENCHMARKING
# ============================================

print("\n" + "=" * 45)
print("[6] BENCHMARK - Performance Testing")
print("=" * 45)

# Latency testing (multiple requests)
num_requests = [1, 10, 50, 100]
latencies = {}

for n in num_requests:
    batch_data = BatchPredictionRequest(
        samples=[PredictionRequest(features=X_test[i % len(X_test)].tolist()) for i in range(n)]
    )

    start = time.time()
    for _ in range(5):  # Average over 5 runs
        client.post("/batch_predict", json=batch_data.model_dump())
    avg_time = (time.time() - start) / 5 * 1000  # ms

    latencies[n] = avg_time
    print(f"\n📌 {n} samples:")
    print(f"   Avg latency:  {avg_time:.2f}ms")
    print(f"   Per sample:   {avg_time/n:.3f}ms")
    print(f"   Throughput:   {n/(avg_time/1000):.0f} req/sec")

# ============================================
# 7. MODEL SERVICING PATTERNS
# ============================================

print("\n" + "=" * 45)
print("[7] DEPLOYMENT PATTERNS - Opsi Deployment")
print("=" * 45)

patterns = """
📌 Pattern 1: In-Process (Python)
   Model dimuat di memori aplikasi Python
   ✅ Paling cepat, latensi rendah
   ⚠️ Memori tinggi jika banyak model

📌 Pattern 2: REST API (FastAPI/Flask)
   Model sebagai microservice terpisah
   ✅ Fleksibel, bisa dipanggil dari mana saja
   ⚠️ Network overhead, perlu load balancing

📌 Pattern 3: ONNX Runtime
   Model dikonversi ke format universal
   ✅ Lintas framework (PyTorch → TF → sklearn)
   ⚠️ Konversi kadang butuh tuning

📌 Pattern 4: Batch Processing
   Prediksi dalam batch (bukan real-time)
   ✅ Efisien untuk data besar
   ⚠️ Tidak cocok untuk low-latency

📌 Pattern 5: Edge Deployment
   Model di device lokal (mobile, IoT)
   ✅ Offline capable, privasi terjaga
   ⚠️ Resource terbatas, perlu model kecil
"""

print(patterns)

# ============================================
# RINGKASAN
# ============================================

print("\n" + "=" * 45)
print("📝 RINGKASAN - Model Deployment")
print("=" * 45)

summary = """
Workflow Deployment Model ML:
1. Train model     → scikit-learn, PyTorch, TensorFlow
2. Evaluate        → Accuracy, AUC, F1, confusion matrix
3. Save model      → joblib (sklearn), torch.save(), model.save()
4. Convert (ops)   → ONNX untuk lintas framework
5. Wrap in API     → FastAPI (recommended), Flask
6. Test            → Unit test, load test, integration test
7. Deploy          → Docker, cloud (AWS/GCP/Azure), edge

FastAPI Tips:
• Gunakan Pydantic untuk validasi input/output
• Tambahkan health check endpoint (/health)
• Implementasikan rate limiting untuk production
• Gunakan async/await untuk I/O operations
• Document API dengan OpenAPI/Swagger (otomatis di FastAPI)

ONNX Runtime Benefits:
• Satu model, banyak framework
• Optimized inference (quantization, pruning)
• GPU acceleration tanpa CUDA setup rumit
• Support untuk CPU, GPU, TPU, NPU

Production Checklist:
□ Model monitoring (drift detection)
□ A/B testing untuk model baru
□ Auto-scaling berdasarkan load
□ Logging & tracing requests
□ Fallback model jika primary down
□ Security: auth, rate limit, input validation
"""

print(summary)

# Bersihkan file sementara
import os
for f in ['rf_model.pkl', 'rf_model.onnx']:
    if os.path.exists(f):
        os.remove(f)
        print(f"📌 File '{f}' dihapus (temporary)")

print("\n" + "=" * 45)
print("   ✅ Model Deployment Demo Selesai!")
print("=" * 45)

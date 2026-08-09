# 🤖 AI & Machine Learning dengan Python

## 📚 Panduan Lengkap
Baca [PANDUAN-AI-ML.md](PANDUAN-AI-ML.md) untuk penjelasan detail semua topik.

## 📂 Struktur File

| File | Topik | Library |
|------|-------|---------|
| [01_pytorch_basics.py](01_pytorch_basics.py) | PyTorch: Tensor, Autograd, Neural Network | PyTorch |
| [02_cnn_image_classifier.py](02_cnn_image_classifier.py) | CNN + Transfer Learning untuk klasifikasi gambar | PyTorch, TorchVision |
| [03_computer_vision_opencv.py](03_computer_vision_opencv.py) | OpenCV: filter, edge detection, face detection | OpenCV |
| [04_nlp_transformers.py](04_nlp_transformers.py) | NLP: BERT, spaCy, text classification | Transformers, spaCy |
| [05_xgboost_lightgbm.py](05_xgboost_lightgbm.py) | ML Klasik: XGBoost vs LightGBM | XGBoost, LightGBM |
| [06_model_deployment.py](06_model_deployment.py) | FastAPI + ONNX Runtime deployment | FastAPI, ONNX |

## 🚀 Instalasi Cepat

```bash
# Semua library AI/ML
pip install torch torchvision torchaudio opencv-python ultralytics \
    transformers spacy xgboost lightgbm onnxruntime fastapi uvicorn

# Download model spaCy
python -m spacy download pt_core_news_sm
```

## 📖 Cara Belajar

1. **Mulai dari 01_pytorch_basics.py** → Pahami tensor dan neural network dasar
2. **Lanjut ke 03_computer_vision_opencv.py** → Computer vision dengan OpenCV
3. **Coba 04_nlp_transformers.py** → NLP modern dengan Hugging Face
4. **Bandingkan 05_xgboost_lightgbm.py** → ML klasik untuk data tabular
5. **Deploy model di 06_model_deployment.py** → Production deployment

## ⚡ Prasyarat

- Python 3.9+
- RAM minimal 8GB (16GB recommended)
- NVIDIA GPU (opsional, untuk training lebih cepat)
- Internet (untuk download model pre-trained)

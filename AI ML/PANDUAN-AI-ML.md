# 🤖 Panduan Python untuk AI & Machine Learning (Bahasa Indonesia)

## Daftar Isi
1. [Ekosistem AI/ML Python](#1-ekosistem-ailm-python)
2. [Deep Learning dengan PyTorch](#2-deep-learning-dengan-pytorch)
3. [TensorFlow & Keras](#3-tensorflow--keras)
4. [Computer Vision](#4-computer-vision)
5. [NLP - Natural Language Processing](#5-nlp--natural-language-processing)
6. [Machine Learning Klasik (XGBoost/LightGBM)](#6-machine-learning-klasik-xgboostlightgbm)
7. [Generative AI & Transfer Learning](#7-generative-ai--transfer-learning)
8. [Deployment Model AI](#8-deployment-model-ai)
9. [Streaming, IoT & Integrasi](#9-streaming-iot--integrasi)
10. [MLOps - Operationalisasi ML](#10-mlops--operasionalisasi-ml)
11. [Library Tambahan yang Penting](#11-library-tambahan-yang-penting)

---

## 1. Ekosistem AI/ML Python

### Peta Ekosistem AI/ML Python

```
┌─────────────────────────────────────────────────────────────────────┐
│                    EKOSISTEM AI/ML PYTHON                             │
├──────────────┬───────────────┬───────────────┬──────────────────────┤
│  DATA       │   TRAINING    │  VISUALISASI  │     DEPLOYMENT      │
├──────────────┼───────────────┼───────────────┼──────────────────────┤
│ NumPy        │ PyTorch       │ Matplotlib    │ ONNX Runtime        │
│ Pandas       │ TensorFlow    │ TensorBoard   │ FastAPI             │
│ Polars       │ JAX           │ Weights&Bias  │ Flask               │
│ Dask         │ scikit-learn  │ MLflow        │ TF Serving          │
├──────────────┼───────────────┼───────────────┼──────────────────────┤
│ COMPUTER     │    NLP        │   GENERATIVE  │      MLOPS         │
│ VISION       │               │               │                    │
├──────────────┼───────────────┼───────────────┼──────────────────────┤
│ OpenCV       │ Transformers  │ Hugging Face  │ Docker              │
│ YOLOv8      │ spaCy         │ Diffusers     │ Kubernetes          │
│ Detectron2  │ NLTK          │ GANs          │ CI/CD               │
└──────────────┴───────────────┴───────────────┴──────────────────────┘
```

### Instalasi Semua Library

```bash
# === CORE: Deep Learning ===
pip install torch torchvision torchaudio    # PyTorch (CPU)
pip install tensorflow keras                # TensorFlow + Keras
pip install jax                           # JAX

# === COMPUTER VISION ===
pip install opencv-python ultralytics       # OpenCV + YOLOv8

# === NLP ===
pip install transformers datasets spaCy nltk  # Hugging Face + NLP tools
python -m spacy download pt_core_news_sm     # Model bahasa Indonesia (small)

# === ML KLASIK & BOOSTING ===
pip install xgboost lightgbm catboost        # Gradient boosting trio

# === DEPLOYMENT ===
pip install onnxruntime fastapi uvicorn      # ONNX + FastAPI

# === MLOPS ===
pip install mlflow wandb                    # Tracking & experiment management

# === GENERATIVE AI ===
pip import diffusers                        # Stable Diffusion
```

### Perbandingan Framework Deep Learning

| Framework | Fokus | Kecepatan | Kemudahan | Produksi | Riset |
|-----------|-------|-----------|-----------|----------|-------|
| **PyTorch** | Fleksibel, dinamis | ⚡ Cepat | Mudah | ✅ Baik | ⭐⭐⭐ Terbaik |
| **TensorFlow** | Production-ready | ⚡⚡ Sangat cepat | Sedang | ⭐⭐⭐ Terbaik | ✅ Baik |
| **JAX** | High-performance, riset | ⚡⚡⚡ Tercepat | Sulit | ✅ OK | ⭐⭐⭐ Terbaik |

### Kapan Pakai Apa?

```
Data Tabular (Excel/CSV)     → XGBoost / LightGBM
Gambar/Foto                  → CNN (PyTorch/TensorFlow) + OpenCV
Teks                         → Transformers (BERT, GPT)
Audio/Suara                  → PyTorch + Librosa
Real-time Detection          → YOLOv8
Prediksi Sederhana           → scikit-learn
Custom Model dari Nol        → PyTorch (fleksibel)
Production Scale             → TensorFlow / ONNX
```

---

## 2. Deep Learning dengan PyTorch

### Apa itu PyTorch?

PyTorch adalah framework deep learning yang dikembangkan oleh Meta (Facebook). Framework paling populer untuk riset AI dan semakin banyak dipakai di production.

**Mengapa PyTorch?**
- **Dynamic Computation Graph** → Mudah debug, fleksibel
- **GPU Acceleration** → Otomatis pakai GPU jika tersedia
- **Ekosistem besar** → TorchVision, TorchText, TorchAudio
- **PyTorch Lightning** → High-level API yang bersih

### Instalasi & Verifikasi

```bash
# CPU only (lebih ringan)
pip install torch torchvision torchaudio

# CUDA/GPU (untuk Windows dengan NVIDIA GPU)
pip install torch --index-url https://download.pytorch.org/whl/cu121
```

```python
import torch
import torchvision
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA tersedia: {torch.cuda.is_available()}")
print(f"GPU device: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'N/A'}")
```

### Tensor (Dasar PyTorch)

Tensor adalah analog dari NumPy array tapi bisa berjalan di GPU.

```python
import torch
import numpy as np

# Membuat tensor
t1 = torch.tensor([1, 2, 3])              # Dari list
t2 = torch.zeros(3, 4)                    # Tensor nol
t3 = torch.ones(2, 2)                     # Tensor satu
t4 = torch.randn(3, 3)                    # Random (distribusi normal)
t5 = torch.arange(0, 10)                  # Seperti np.arange

# Konversi NumPy ↔ PyTorch
arr = np.array([1, 2, 3])
tensor_from_np = torch.from_numpy(arr)    # NumPy → Tensor
np_from_tensor = tensor_from_np.numpy()   # Tensor → NumPy

# Operasi tensor (sama seperti NumPy!)
a = torch.tensor([1.0, 2.0, 3.0])
b = torch.tensor([4.0, 5.0, 6.0])
print(a + b)      # [5., 7., 9.]
print(a * 2)      # [2., 4., 6.]
print(a @ b)     # Dot product: 32.

# Reshaping
x = torch.randn(4, 32, 32)
x_reshaped = x.view(4, -1)               # Flatten ke (4, 1024)
x_view = x.reshape(-1, 32)               # (-1 = otomatis hitung)

# GPU transfer (jika tersedia)
if torch.cuda.is_available():
    device = torch.device('cuda')
    x_gpu = x.to(device)                 # Pindahkan ke GPU
    result = x_gpu * 2                   # Operasi di GPU
```

### Autograd - Automatic Differentiation

Inti dari deep learning: PyTorch otomatis menghitung gradient (turunan).

```python
import torch

# Variable yang perlu gradient-nya dihitung
x = torch.tensor(2.0, requires_grad=True)
w = torch.tensor(3.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)

# Forward pass: y = w * x + b
y = w * x + b  # y = 3*2 + 1 = 7

# Backward pass (hitung gradient)
y.backward()

print(f"y = {y.item()}")
print(f"dy/dw = {w.grad.item()}")   # = 2 (x)
print(f"dy/dx = {x.grad.item()}")   # = 3 (w)
print(f"dy/db = {b.grad.item()}")   # = 1

# Reset gradient
x.grad.zero_()
```

### Neural Network Sederhana

```python
import torch.nn as nn
import torch.optim as optim

# Definisi model
class SimpleNN(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),  # Layer 1
            nn.ReLU(),                            # Aktivasi
            nn.Dropout(0.2),                      # Regularisasi
            nn.Linear(hidden_size, output_size)   # Output layer
        )

    def forward(self, x):
        return self.network(x)

# Inisialisasi model
model = SimpleNN(input_size=10, hidden_size=64, output_size=2)
print(model)  # Lihat arsitektur

# Loss function & optimizer
criterion = nn.CrossEntropyLoss()          # Untuk klasifikasi
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Training loop (sederhana)
for epoch in range(10):
    optimizer.zero_grad()           # Reset gradient
    outputs = model(inputs)         # Forward pass
    loss = criterion(outputs, labels)  # Hitung loss
    loss.backward()                 # Backward pass
    optimizer.step()                # Update weights

    print(f"Epoch {epoch+1}, Loss: {loss.item():.4f}")
```

### CNN (Convolutional Neural Network) untuk Gambar

```python
import torch.nn as nn

class CNN(nn.Module):
    def __init__(self, num_classes=10):
        super().__init__()
        # Block 1: Conv → ReLU → Pool
        self.conv1 = nn.Conv2d(3, 32, kernel_size=3, padding=1)   # 3→32 channels
        self.pool = nn.MaxPool2d(2, 2)

        # Block 2
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)

        # Fully connected
        self.fc = nn.Sequential(
            nn.Linear(64 * 8 * 8, 128),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(128, num_classes)
        )

    def forward(self, x):
        x = self.pool(torch.relu(self.conv1(x)))   # [B,3,H,W] → [B,32,H/2,W/2]
        x = self.pool(torch.relu(self.conv2(x)))   # → [B,64,H/4,W/4]
        x = x.view(x.size(0), -1)                  # Flatten
        x = self.fc(x)
        return x

model_cnn = CNN(num_classes=10)
total_params = sum(p.numel() for p in model_cnn.parameters())
print(f"Total parameters: {total_params:,}")
```

### Transfer Learning dengan TorchVision

Gunakan model yang sudah di-train (pre-trained) untuk tugas baru.

```python
from torchvision.models import resnet18, ResNet18_Weights

# Load model pre-trained ImageNet
weights = ResNet18_Weights.DEFAULT
model = resnet18(weights=weights)

# Freeze layer (tidak di-train ulang)
for param in model.parameters():
    param.requires_grad = False

# Ganti classifier untuk tugas kita (misal: 5 kelas)
model.fc = nn.Linear(model.fc.in_features, 5)

# Training hanya layer baru!
optimizer = optim.Adam(model.fc.parameters(), lr=0.001)
```

### PyTorch Lightning (High-Level API)

Menyederhanakan kode training yang repetitif.

```python
import pytorch_lightning as pl

class LitModel(pl.LightningModule):
    def __init__(self):
        super().__init__()
        self.model = SimpleNN(10, 64, 2)
        self.criterion = nn.CrossEntropyLoss()

    def forward(self, x):
        return self.model(x)

    def training_step(self, batch, batch_idx):
        x, y = batch
        y_hat = self(x)
        loss = self.criterion(y_hat, y)
        self.log('train_loss', loss)
        return loss

    def configure_optimizers(self):
        return optim.Adam(self.parameters(), lr=0.001)

# Training jadi sangat sederhana!
model = LitModel()
trainer = pl.Trainer(max_epochs=10, accelerator='gpu' if torch.cuda.is_available() else 'cpu')
trainer.fit(model, train_loader)
```

---

## 3. TensorFlow & Keras

### Apa itu TensorFlow?

TensorFlow adalah framework deep learning dari Google. Sangat kuat untuk production deployment dan memiliki ekosistem lengkap.

**Keras** adalah API high-level yang membuat TensorFlow lebih mudah digunakan.

### Instalasi

```bash
pip install tensorflow keras
# Atau versi ringan (tanpa GPU)
pip install tensorflow-cpu
```

### Model Sederhana dengan Keras

```python
from tensorflow import keras
from tensorflow.keras import layers

# Sequential API - model layer per layer
model = keras.Sequential([
    layers.Dense(128, activation='relu', input_shape=(10,)),  # Input: 10 fitur
    layers.Dropout(0.3),                                      # Regularisasi
    layers.Dense(64, activation='relu'),                      # Hidden layer
    layers.Dense(10, activation='softmax')                    # Output: 10 kelas
])

# Compile model
model.compile(
    optimizer='adam',              # Optimizer
    loss='sparse_categorical_crossentropy',  # Loss function
    metrics=['accuracy']           # Metrik evaluasi
)

# Lihat arsitektur
model.summary()

# Training
history = model.fit(
    X_train, y_train,
    epochs=50,                    # Jumlah epoch
    batch_size=32,                # Batch size
    validation_split=0.2          # 20% untuk validasi
)

# Evaluasi
test_loss, test_acc = model.evaluate(X_test, y_test)
print(f"Test Accuracy: {test_acc:.4f}")

# Prediksi
predictions = model.predict(X_new)
```

### Functional API (Model Kompleks)

Untuk arsitektur yang lebih fleksibel.

```python
from tensorflow.keras import Input, Model
from tensorflow.keras.layers import Dense, Conv2D, Flatten, BatchNormalization

# Input layer
inputs = Input(shape=(28, 28, 1))  # Gambar MNIST (28x28 grayscale)

# Architecture
x = Conv2D(32, (3, 3), activation='relu')(inputs)
x = BatchNormalization()(x)
x = Conv2D(64, (3, 3), activation='relu')(x)
x = Flatten()(x)
x = Dense(128, activation='relu')(x)
outputs = Dense(10, activation='softmax')(x)

# Model dari inputs dan outputs
model = Model(inputs=inputs, outputs=outputs)
model.summary()
```

### Transfer Learning dengan Keras

```python
from tensorflow.keras.applications import MobileNetV2, VGG16, EfficientNetB0

# Load model pre-trained (tanpa top layer)
base_model = MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,          # Hapus classifier
    weights='imagenet'          # Pakai weight ImageNet
)

# Freeze base model
base_model.trainable = False

# Tambahkan classifier custom
from tensorflow.keras import Sequential, layers
model = Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(128, activation='relu'),
    layers.Dropout(0.5),
    layers.Dense(5, activation='softmax')  # 5 kelas custom
], name='transfer_learning_model')

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
```

### TensorFlow Lite (Mobile/Edge Deployment)

```python
# Convert model ke TFLite
converter = tf.lite.TFLiteConverter.from_keras_model(model)
tflite_model = converter.convert()

# Simpan
with open('model.tflite', 'wb') as f:
    f.write(tflite_model)

# Load dan gunakan di mobile/edge device
interpreter = tf.lite.Interpreter(model_content=tflite_model)
interpreter.allocate_tensors()
```

---

## 4. Computer Vision

### OpenCV - Image & Video Processing

OpenCV (Open Source Computer Vision Library) adalah library paling populer untuk pengolahan gambar dan video.

```bash
pip install opencv-python
```

#### Operasi Dasar OpenCV

```python
import cv2
import numpy as np

# Baca gambar
img = cv2.imread('foto.jpg')              # BGR format (bukan RGB!)
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # Konversi ke RGB

# Info gambar
print(f"Shape: {img.shape}")              # (height, width, channels)
print(f"Size: {img.size} pixels")
print(f"Dtype: {img.dtype}")              # uint8

# Resize & crop
resized = cv2.resize(img, (640, 480))
cropped = img[100:300, 200:500]           # [y1:y2, x1:x2]

# Filter & transformasi
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)     # Grayscale
blurred = cv2.GaussianBlur(gray, (5, 5), 0)      # Blur
edges = cv2.Canny(blurred, 50, 150)              # Edge detection

# Thresholding (binerisasi)
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# Morphological operations
kernel = np.ones((5, 5), np.uint8)
dilated = cv2.dilate(binary, kernel, iterations=2)   # Perbesar area putih
eroded = cv2.erode(dilated, kernel, iterations=1)    # Perkecil kembali

# Simpan hasil
cv2.imwrite('hasil.jpg', img)
```

#### Deteksi Wajah (Haar Cascade)

```python
# Load pre-trained face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Deteksi wajah
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
    print(f"Wajah ditemukan: ({x},{y}) ukuran {w}x{h}")

cv2.imshow('Face Detection', img)
cv2.waitKey(0)
```

#### Video Processing & Webcam

```python
# Buka webcam (index 0) atau file video
cap = cv2.VideoCapture(0)  # 0 = webcam, 'video.mp4' = file

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Proses setiap frame
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Tampilkan
    cv2.imshow('Webcam', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

### YOLOv8 - Real-Time Object Detection

YOLO (You Only Look Once) adalah object detector tercepat dan paling akurat.

```bash
pip install ultralytics
```

```python
from ultralytics import YOLO

# Load model (otomatis download pertama kali)
model = YOLO('yolov8n.pt')        # nano (tercepat, ringan)
# model = YOLO('yolov8s.pt')      # small
# model = YOLO('yolov8m.pt')      # medium
# model = YOLO('yolov8l.pt')      # large
# model = YOLO('yolov8x.pt')      # xlarge (terakurat, lambat)

# Deteksi pada gambar
results = model('foto.jpg')
results[0].show()                  # Tampilkan hasil
results[0].save('deteksi.jpg')     # Simpan

# Info deteksi
for r in results:
    for box in r.boxes:
        cls_id = int(box.cls[0])   # Class ID
        conf = float(box.conf[0])  # Confidence score
        xyxy = box.xyxy[0]         # Bounding box [x1,y1,x2,y2]
        print(f"Kelas: {r.names[cls_id]}, Conf: {conf:.2f}")

# Deteksi real-time dari webcam
import cv2
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    results = model(frame, stream=True)  # stream=True untuk performa
    frame = results[0].plot()            # Gambar bounding box
    cv2.imshow('YOLO', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
```

#### Custom Training YOLOv8

```python
# Format data: YAML config
# train: path/to/train/images
# val: path/to/val/images
# nc: 5  # jumlah kelas
# names: ['kucing', 'anjing', 'burung', 'ikan', 'kelinci']

# Training
results = model.train(
    data='coco8.yaml',       # Dataset config
    epochs=100,              # Jumlah epoch
    imgsz=640,               # Ukuran gambar input
    batch=16                 # Batch size
)

# Evaluasi & prediksi
metrics = model.val()
results = model.predict('test_image.jpg')
```

---

## 5. NLP - Natural Language Processing

### Transformers (Hugging Face)

Library paling populer untuk NLP modern. Berisi ribuan model pre-trained (BERT, GPT, T5, dll).

```bash
pip install transformers datasets
```

#### Text Classification dengan BERT

```python
from transformers import pipeline

# Pipeline siap pakai (otomatis download model)
classifier = pipeline('sentiment-analysis')
result = classifier('Python itu menyenangkan!')
print(result)  # [{'label': 'POSITIVE', 'score': 0.9998}]

# Translation
translator = pipeline('translation_en_to_fr')
result = translator('Hello, how are you?')
print(result)

# Text Generation (GPT-2)
generator = pipeline('text-generation', model='gpt2')
output = generator('Python adalah bahasa pemrograman yang', max_length=50)
print(output[0]['generated_text'])

# Named Entity Recognition (NER)
ner = pipeline('ner', aggregation_strategy='simple')
entities = ner('Jokowi adalah presiden Indonesia yang berumur 60 tahun.')
for entity in entities:
    print(f"{entity['word']}: {entity['entity_group']}")
```

#### Fine-Tuning Model BERT

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

# Load model & tokenizer
model_name = 'bert-base-uncased'
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=3)

# Tokenisasi teks
texts = ["Saya suka Python", "Python itu sulit", "Belajar coding menyenangkan"]
encoded = tokenizer(
    texts,
    padding=True,           # Pad ke panjang sama
    truncation=True,        # Truncate jika terlalu panjang
    max_length=128,         # Max length
    return_tensors='pt'     # Return PyTorch tensor
)

# Forward pass (tanpa gradient untuk inference)
with torch.no_grad():
    outputs = model(**encoded)
    predictions = torch.nn.functional.softmax(outputs.logits, dim=-1)

print(predictions.shape)  # (3, 3) → probabilitas per kelas
```

### spaCy - NLP Praktis

spaCy fokus pada NLP untuk production: cepat dan praktis.

```bash
pip install spacy
python -m spacy download pt_core_news_sm   # Model kecil (English)
# python -m spacy download id_core_news_sm  # Model bahasa Indonesia!
```

```python
import spacy

# Load model
nlp = spacy.load("pt_core_news_sm")

# Proses teks
doc = nlp("Apple is looking to buy a startup in Berlin for $1 billion.")

# Tokenisasi & POS tagging
for token in doc:
    print(f"{token.text:<12} | {token.pos_:<8} | {token.dep_:<10}")
    # Apple        | NOUN     | nsubj
    # is           | AUX      | aux
    # looking      | VERB     | ROOT

# Named Entity Recognition (NER)
for ent in doc.ents:
    print(f"{ent.text}: {ent.label_}")
    # Apple: ORG
    # Berlin: GPE
    # $1 billion: MONEY

# Dependency parsing
print(doc[6].head)  # "buy" → head dari "looking"

# Vector similarity (word embeddings)
doc1 = nlp("Saya suka anjing")
doc2 = nlp("Hewan peliharaan itu lucu")
similarity = doc1.similarity(doc2)
print(f"Similarity: {similarity:.3f}")
```

#### Pipeline Custom spaCy

```python
# Tambahkan component custom ke pipeline
nlp.add_pipe('sentencizer')  # Sentence splitting

# Entity ruler (aturan kustom untuk NER)
ruler = nlp.add_pipe("entity_ruler", before="ner")
patterns = [
    {"label": "PEMROGRAMAN", "pattern": "Python"},
    {"label": "PEMROGRAMAN", "pattern": "JavaScript"},
]
ruler.add_patterns(patterns)

doc = nlp("Saya belajar Python dan JavaScript.")
for ent in doc.ents:
    print(f"{ent.text}: {ent.label_}")
```

### NLTK - Linguistik Komputasional

Toolkit klasik untuk NLP, bagus untuk pembelajaran dan tugas linguistik.

```bash
pip install nltk
```

```python
import nltk
nltk.download('punkt')        # Tokenizer
nltk.download('stopwords')    # Stop words
nltk.download('wordnet')      # WordNet (thesaurus)
nltk.download('averaged_perceptron_tagger')  # POS tagger

from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Tokenisasi
text = "Python is a great programming language. I love it!"
tokens = word_tokenize(text)           # Split ke kata-kata
sentences = sent_tokenize(text)        # Split ke kalimat

# Stop words removal (hapus kata umum: 'is', 'a', 'the')
stop_words = set(stopwords.words('english'))
filtered = [w for w in tokens if w.lower() not in stop_words]

# Stemming (akar kata)
stemmer = PorterStemmer()
print(stemmer.stem('running'))  # run
print(stemmer.stem('happily'))  # happili

# Lemmatization (lebih baik dari stemming)
lemmatizer = WordNetLemmatizer()
print(lemmatizer.lemmatize('running', pos='v'))  # run
print(lemmatizer.lemmatize('better', pos='a'))   # good

# POS Tagging
tagged = nltk.pos_tag(tokens)
print(tagged)
# [('Python', 'NNP'), ('is', 'VBZ'), ...]

# Frequency distribution
from nltk.probability import FreqDist
freq = FreqDist(filtered)
print(freq.most_common(5))  # 5 kata paling sering
```

---

## 6. Machine Learning Klasik (XGBoost/LightGBM)

### XGBoost - Extreme Gradient Boosting

Algoritma paling populer untuk data tabular (CSV/Excel). Sering menang di kompetisi Kaggle.

```bash
pip install xgboost
```

```python
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd

# Data contoh
df = pd.DataFrame({
    'umur': [25, 30, 35, 40, 45, 50],
    'gaji_juta': [5, 7, 9, 12, 8, 15],
    'pengalaman': [2, 5, 8, 12, 6, 15],
    'label': [0, 1, 1, 1, 0, 1]  # Target: resign atau tidak
})

X = df[['umur', 'gaji_juta', 'pengalaman']]
y = df['label']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Training XGBoost
model = xgb.XGBClassifier(
    n_estimators=100,        # Jumlah tree
    max_depth=6,             # Kedalaman maksimal tree
    learning_rate=0.1,       # Learning rate
    use_label_encoder=False  # Untuk versi terbaru
)

model.fit(X_train, y_train)

# Evaluasi
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print(classification_report(y_test, y_pred))

# Feature importance (fitur apa yang paling penting?)
import matplotlib.pyplot as plt
xgb.plot_importance(model, max_num_features=10)
plt.title('Feature Importance - XGBoost')
plt.tight_layout()
plt.savefig('xgboost_importance.png')

# Prediksi probabilitas
probs = model.predict_proba(X_test)[:, 1]
print(f"Probabilities: {probs}")
```

### LightGBM - Lebih Cepat dari XGBoost

Microsoft's gradient boosting. Lebih cepat dan lebih hemat memori.

```bash
pip install lightgbm
```

```python
import lightgbm as lgb

# Training LightGBM
train_data = lgb.Dataset(X_train, label=y_train)
test_data = lgb.Dataset(X_test, label=y_test, reference=train_data)

params = {
    'objective': 'binary',           # Binary classification
    'metric': ['auc', 'binary_logloss'],  # Metrik evaluasi
    'verbose': -1,                   # Silent mode
    'num_leaves': 31,                # Jumlah leaf per tree
    'learning_rate': 0.05            # Learning rate lebih kecil = stabil
}

model_lgb = lgb.train(
    params,
    train_data,
    num_boost_round=100,             # Iterasi
    valid_sets=[test_data],          # Validasi set
    early_stopping_rounds=10         # Stop jika tidak improve 10 round
)

# Prediksi & evaluasi
y_pred_lgb = (model_lgb.predict(X_test) >= 0.5).astype(int)
print(f"LightGBM Accuracy: {accuracy_score(y_test, y_pred_lgb):.4f}")

# Feature importance
lgb.plot_importance(model_lgb, max_num_features=10)
```

### Perbandingan XGBoost vs LightGBM

| Fitur | XGBoost | LightGBM | CatBoost |
|-------|---------|----------|----------|
| **Kecepatan** | Cepat | ⚡⚡ Tercepat | Cepat |
| **Memori** | Sedang | ⚡ Hemat | Sedang |
| **Kategori handling** | Perlu encoding | Otomatis | ⚡ Terbaik |
| **Overfitting** | Perlu tuning | Mudah overfit | ⚡ Tahan overfit |
| **Best for** | General purpose | Big data | Data kategorikal |

---

## 7. Generative AI & Transfer Learning

### Hugging Face Hub

Repository model AI terbesar di dunia (seperti GitHub untuk ML models).

```python
from transformers import AutoModel, AutoTokenizer

# Cari dan load model dari Hugging Face Hub
model = AutoModel.from_pretrained('bert-base-uncased')
tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')

# Model populer di Hugging Face:
# - BERT: text classification, NER, QA
# - GPT-2/3: text generation
# - RoBERTa: versi BERT yang lebih baik
# - T5: text-to-text (translation, summarization)
# - ViT: Vision Transformer (gambar)
```

### Stable Diffusion (Image Generation)

```bash
pip install diffusers accelerate
```

```python
from diffusers import StableDiffusionPipeline
import torch

# Load model
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16  # Hemat VRAM
)
pipe.to("cuda")  # atau "cpu"

# Generate gambar dari teks
image = pipe(
    prompt="A cute cat wearing a space suit, digital art, detailed",
    negative_prompt="blurry, low quality, distorted",
    num_inference_steps=50,       # Lebih banyak = lebih bagus (lambat)
    guidance_scale=7.5            # Seberapa ikuti prompt
).images[0]

image.save('cat_space.png')
```

### GAN (Generative Adversarial Networks)

```python
import torch.nn as nn

# Generator: membuat gambar dari noise
class Generator(nn.Module):
    def __init__(self, latent_dim=100, img_channels=3):
        super().__init__()
        self.model = nn.Sequential(
            nn.Linear(latent_dim, 256),
            nn.ReLU(),
            nn.Linear(256, 512),
            nn.BatchNorm1d(512),
            nn.ReLU(),
            nn.Linear(512, img_channels * 28 * 28),
            nn.Tanh()  # Output: -1 ke 1
        )

    def forward(self, x):
        return self.model(x).view(-1, 3, 28, 28)

# Discriminator: membedakan asli vs palsu
class Discriminator(nn.Module):
    def __init__(self, img_channels=3):
        super().__init__()
        self.model = nn.Sequential(
            nn.Flatten(),
            nn.Linear(img_channels * 28 * 28, 512),
            nn.LeakyReLU(0.2),
            nn.Linear(512, 256),
            nn.LeakyReLU(0.2),
            nn.Linear(256, 1)
        )

    def forward(self, x):
        return self.model(x)
```

---

## 8. Deployment Model AI

### ONNX Runtime - Lintas Framework

ONNX (Open Neural Network Exchange) memungkinkan model dari framework berbeda berjalan di satu runtime.

```bash
pip install onnxruntime onnx
```

```python
import torch
from torchvision.models import resnet18, ResNet18_Weights

# 1. Export PyTorch model ke ONNX
model = resnet18(weights=ResNet18_Weights.DEFAULT)
model.eval()

dummy_input = torch.randn(1, 3, 224, 224)
torch.onnx.export(
    model,
    dummy_input,
    'resnet18.onnx',           # Output file
    input_names=['input'],     # Nama input
    output_names=['output'],   # Nama output
    dynamic_axes={'input': {0: 'batch_size'}}  # Dynamic batch size
)

# 2. Load dan inference dengan ONNX Runtime
import onnxruntime as ort

session = ort.InferenceSession('resnet18.onnx')
input_name = session.get_inputs()[0].name
output_name = session.get_outputs()[0].name

# Inference
import numpy as np
image_np = np.random.randn(1, 3, 224, 224).astype(np.float32)
result = session.run([output_name], {input_name: image_np})[0]
print(f"Output shape: {result.shape}")

# Bandingkan kecepatan
import time
start = time.time()
for _ in range(100):
    session.run([output_name], {input_name: image_np})
print(f"ONNX Runtime: {time.time()-start:.3f}s untuk 100 inference")
```

### FastAPI - Model sebagai REST API

FastAPI adalah framework web modern yang sangat cepat. Ideal untuk deploy model ML.

```bash
pip install fastapi uvicorn pydantic
```

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib  # atau torch, tensorflow

app = FastAPI(title="ML Model API", version="1.0")

# Load model saat startup
model = joblib.load('model.pkl')

class PredictionRequest(BaseModel):
    umur: int
    gaji_juta: float
    pengalaman: int

@app.get("/")
def root():
    return {"message": "ML Model API is running!"}

@app.post("/predict")
def predict(data: PredictionRequest):
    try:
        # Konversi ke format model
        import numpy as np
        input_data = np.array([[data.umur, data.gaji_juta, data.pengalaman]])

        prediction = model.predict(input_data)[0]
        probability = float(model.predict_proba(input_data)[0][1])

        return {
            "prediction": int(prediction),
            "probability": round(probability, 4),
            "class_name": "Resign" if prediction == 1 else "Tidak Resign"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health():
    return {"status": "healthy", "model_loaded": model is not None}

# Jalankan: uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### Test API dengan cURL

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"umur": 30, "gaji_juta": 7.5, "pengalaman": 5}'
```

### TensorFlow Serving

Untuk deployment model di skala production (microservices).

```bash
# Docker (paling mudah)
docker pull tensorflow/serving
docker run -p 8501:8501 \
  -v "$(pwd)/models:/models" \
  tensorflow/serving &

# Test
curl http://localhost:8501/v1/models/my_model
```

---

## 9. Streaming, IoT & Integrasi

### OpenCV + FFmpeg (Video Processing)

```python
import cv2

# Baca video dari file
cap = cv2.VideoCapture('video.mp4')
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

print(f"Video: {width}x{height}, {fps:.0f} FPS")

# Simpan video yang sudah diproses
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output.mp4', fourcc, fps, (width, height))

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Proses frame (contoh: deteksi wajah + filter)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    processed = cv2.applyColorMap(gray, cv2.COLORMAP_JET)

    out.write(processed)
    cv2.imshow('Processing', processed)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()
```

### MQTT untuk IoT (Internet of Things)

```bash
pip install paho-mqtt
```

```python
import paho.mqtt.client as mqtt
import json

# Callback saat pesan diterima
def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    print(f"Sensor {msg.topic}: {data}")
    # Proses data dengan model ML!
    prediction = predict_anomaly(data['value'])
    if prediction:
        client.publish("alerts", json.dumps({"alert": "Anomali terdeteksi!"}))

# Connect ke broker MQTT
client = mqtt.Client()
client.on_message = on_message
client.connect("broker.hivemq.com", 1883, 60)

# Subscribe ke topic sensor
client.subscribe("sensors/temperature")
client.subscribe("sensors/humidity")

# Publish data
client.publish("sensors/output", json.dumps({"status": "OK"}))

client.loop_forever()
```

### WebRTC (Real-time Streaming ke Browser)

```bash
pip install aiortc
```

```python
import cv2
import numpy as np

# Baca dari webcam dan stream via WebRTC
cap = cv2.VideoCapture(0)

async def video_stream():
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        # Proses frame (deteksi objek, filter, dll)
        yield frame.tobytes()
```

---

## 10. MLOps - Operationalisasi ML

### MLflow - Tracking Eksperimen

```bash
pip install mlflow
```

```python
import mlflow
import mlflow.sklearn as msklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load data
X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Tracking dengan MLflow
with mlflow.start_run(run_name="RandomForest_Iris"):
    # Log parameter
    mlflow.log_param("n_estimators", 100)
    mlflow.log_param("max_depth", 5)

    # Training
    model = RandomForestClassifier(n_estimators=100, max_depth=5)
    model.fit(X_train, y_train)

    # Evaluasi & log metrics
    accuracy = accuracy_score(y_test, model.predict(X_test))
    mlflow.log_metric("accuracy", accuracy)

    # Simpan model
    msklearn.log_model(model, "model")

    print(f"Run ID: {mlflow.active_run().info.run_id}")
    print(f"Accuracy: {accuracy:.4f}")

# Load model yang sudah di-save
imported_model = mlflow.sklearn.load_model(f"models:/RandomForest_Iris/{mlflow.active_run().info.run_id}/model")
```

### Weights & Biases (W&B) - Visualisasi Training

```bash
pip install wandb
```

```python
import wandb

# Mulai run
wandb.init(project="my-deep-learning", name="run-001")

# Log hyperparameters
config = wandb.config
config.learning_rate = 0.001
config.batch_size = 32
config.epochs = 50

# Training loop dengan logging
for epoch in range(config.epochs):
    loss = train_one_epoch(model, loader)
    acc = evaluate(model, val_loader)

    # Log metrics setiap epoch
    wandb.log({
        "loss": loss,
        "accuracy": acc,
        "epoch": epoch + 1
    })

# Selesai
wandb.finish()
```

---

## 11. Library Tambahan yang Penting

### 🧠 Reinforcement Learning

```python
import gymnasium as gym

env = gym.make("CartPole-v1")
for episode in range(1000):
    state, _ = env.reset()
    done = False
    while not done:
        action = env.action_space.sample()  # Random action (Q-learning nanti)
        next_state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated

print("Reinforcement Learning demo selesai!")
```

### 📐 Data Augmentation (Albumentations)

```bash
pip install albumentations
```

```python
import albumentations as A

# Transformasi gambar untuk training
transform = A.Compose([
    A.RandomRotate90(p=0.5),           # Rotasi 90 derajat
    A.HorizontalFlip(p=0.5),           # Flip horizontal
    A.RandomBrightnessContrast(p=0.2), # Variasi brightness
    A.GaussianBlur(blur_limit=3, p=0.1), # Blur
])

# Apply ke gambar
import cv2
img = cv2.imread('foto.jpg')
augmented = transform(image=img)['image']
```

### 🔢 JAX - High Performance Computing

```python
import jax
import jax.numpy as jnp

# Fungsi dengan auto-differentiation
def loss(w, b, x, y):
    pred = w * x + b
    return jnp.mean((pred - y) ** 2)

# Gradient otomatis!
grad_fn = jax.grad(loss)
gw, gb = grad_fn(3.0, 1.0, jnp.array([1.0, 2.0]), jnp.array([3.0, 5.0]))
print(f"Gradient w: {gw}, Gradient b: {gb}")

# JIT compilation (lebih cepat!)
@jax.jit
def fast_multiply(a, b):
    return a * b
```

### 📊 Perbandingan Lengkap Semua Library

| Kategori | Library | Best For | Difficulty |
|----------|---------|----------|------------|
| **Deep Learning** | PyTorch | Riset & fleksibilitas | ⭐⭐ Sedang |
| **Deep Learning** | TensorFlow | Production scale | ⭐⭐ Sedang |
| **Deep Learning** | JAX | High-performance riset | ⭐⭐⭐ Sulit |
| **CV** | OpenCV | Image processing dasar | ⭐ Mudah |
| **CV** | YOLOv8 | Object detection real-time | ⭐⭐ Sedang |
| **NLP** | Transformers | BERT, GPT, model modern | ⭐⭐ Sedang |
| **NLP** | spaCy | NLP production | ⭐ Mudah |
| **ML Klasik** | XGBoost | Data tabular | ⭐ Mudah |
| **ML Klasik** | LightGBM | Big data tabular | ⭐ Mudah |
| **Deployment** | FastAPI | REST API model | ⭐ Mudah |
| **Deployment** | ONNX | Lintas framework | ⭐⭐ Sedang |
| **MLOps** | MLflow | Experiment tracking | ⭐ Mudah |
| **MLOps** | W&B | Visualisasi training | ⭐ Mudah |

### 🗺️ Roadmap Belajar AI/ML

```
Level 1: Dasar (Minggu 1-2)
├── NumPy + Pandas (sudah ada di Data Analysis)
├── scikit-learn dasar
└── Visualisasi data

Level 2: Deep Learning (Minggu 3-6)
├── PyTorch fundamentals (tensor, autograd, nn.Module)
├── CNN untuk gambar
├── RNN/LSTM untuk sequence
└── Transfer learning

Level 3: Spesialisasi (Minggu 7-12)
├── Computer Vision (OpenCV + YOLO)
├── NLP (Transformers + spaCy)
├── Generative AI (GAN, Diffusion)
└── Reinforcement Learning

Level 4: Production (Minggu 13+)
├── Model deployment (FastAPI + ONNX)
├── MLOps (MLflow + W&B)
├── Docker & cloud deployment
└── Monitoring & maintenance
```

---

## Sumber Belajar Tambahan

| Topik | Sumber | Link |
|-------|--------|------|
| PyTorch Tutorial | PyTorch Official | https://pytorch.org/tutorials/ |
| TensorFlow Guide | TF Docs | https://www.tensorflow.org/guide |
| Hugging Face Course | HF Course (gratis!) | https://huggingface.co/course |
| fast.ai | Deep Learning course | https://course.fast.ai/ |
| Kaggle Learn | Micro-courses ML/DL | https://www.kaggle.com/learn |
| YOLOv8 Docs | Ultralytics | https://docs.ultralytics.com/ |
| spaCy Tutorial | spaCy Official | https://spacy.io/usage/spacy-101 |

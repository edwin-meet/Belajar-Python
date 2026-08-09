# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
PYTORCH - Deep Learning Fundamentals
============================================
Jalankan: python 01_pytorch_basics.py
Instalasi: pip install torch torchvision
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import numpy as np

print("=" * 55)
print("   🤖 PYTORCH - DEEP LEARNING FUNDAMENTALS")
print("=" * 55)

# ============================================
# 1. VERIFIKASI INSTALASI & DEVICE
# ============================================

print("\n" + "=" * 45)
print("[1] SETUP - Verifikasi PyTorch")
print("=" * 45)

print(f"\n📌 PyTorch Version: {torch.__version__}")
print(f"📌 CUDA tersedia: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"📌 GPU Device: {torch.cuda.get_device_name(0)}")
    print(f"📌 CUDA Version: {torch.version.cuda}")
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"📌 Menggunakan device: {device}")

# ============================================
# 2. TENSOR OPERATIONS (Dasar PyTorch)
# ============================================

print("\n" + "=" * 45)
print("[2] TENSOR - Operasi Dasar")
print("=" * 45)

# Membuat tensor
t1 = torch.tensor([1, 2, 3, 4, 5])
t2 = torch.zeros(3, 3)
t3 = torch.ones(2, 4)
t4 = torch.randn(3, 3)  # Random dari distribusi normal

print(f"\n📌 Tensor dari list: {t1}")
print(f"   dtype: {t1.dtype}, device: {t1.device}")

print(f"\n📌 Zero tensor (3x3):\n{t2}")
print(f"\n📌 Random tensor (3x3):\n{torch.round(t4, decimals=2)}")

# Operasi aritmatika
a = torch.tensor([1.0, 2.0, 3.0])
b = torch.tensor([4.0, 5.0, 6.0])

print(f"\n📌 a + b = {a + b}")
print(f"📌 a * b = {a * b}")          # Element-wise
print(f"📌 a @ b = {a @ b}")         # Dot product
print(f"📌 a ** 2 = {a ** 2}")       # Kuadrat

# Reshaping
x = torch.randn(4, 3, 32, 32)        # Batch of 4 images (3 channels, 32x32)
print(f"\n📌 Original shape: {x.shape}")
x_flat = x.view(4, -1)               # Flatten spatial dimensions
print(f"📌 Flattened shape: {x_flat.shape}")

# Konversi NumPy ↔ PyTorch
np_arr = np.array([[1, 2], [3, 4]])
torch_from_np = torch.from_numpy(np_arr)
np_from_torch = torch_from_np.numpy()

print(f"\n📌 NumPy → Tensor: {torch_from_np}")
print(f"📌 Tensor → NumPy: {np_from_torch}")

# GPU transfer (jika tersedia)
if torch.cuda.is_available():
    x_gpu = x.to(device)
    print(f"\n✅ Data dipindahkan ke GPU")
else:
    print(f"\n💡 Tip: Gunakan GPU untuk training lebih cepat!")

# ============================================
# 3. AUTOGRAD - Automatic Differentiation
# ============================================

print("\n" + "=" * 45)
print("[3] AUTOGRAD - Automatic Differentiation")
print("=" * 45)

# Contoh sederhana: y = w*x + b
x = torch.tensor(2.0, requires_grad=True)
w = torch.tensor(3.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)

y = w * x + b  # y = 7

print(f"\n📌 Fungsi: y = w*x + b")
print(f"   x={x.item()}, w={w.item()}, b={b.item()}")
print(f"   y = {y.item()}")

# Backward pass
y.backward()

print(f"\n📌 Gradient setelah backward:")
print(f"   dy/dw = {w.grad.item()} (seharusnya {x.item()})")
print(f"   dy/dx = {x.grad.item()} (seharusnya {w.item()})")
print(f"   dy/db = {b.grad.item()} (seharusnya 1)")

# Contoh: Loss function sederhana
print(f"\n📌 Contoh Loss Function:")
predictions = torch.tensor([2.5, 3.8, 1.2], requires_grad=True)
targets = torch.tensor([2.0, 4.0, 1.0])

mse_loss = ((predictions - targets) ** 2).mean()
print(f"   Predictions: {predictions.tolist()}")
print(f"   Targets:     {targets.tolist()}")
print(f"   MSE Loss:    {mse_loss.item():.4f}")

# ============================================
# 4. NEURAL NETWORK - Membangun Model
# ============================================

print("\n" + "=" * 45)
print("[4] NEURAL NETWORK - Arsitektur Model")
print("=" * 45)

# Definisi model klasifikasi sederhana
class SimpleClassifier(nn.Module):
    def __init__(self, input_size, hidden_size, num_classes):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),   # Input → Hidden
            nn.BatchNorm1d(hidden_size),           # Normalisasi
            nn.ReLU(),                             # Aktivasi non-linear
            nn.Dropout(0.3),                       # Regularisasi
            nn.Linear(hidden_size, hidden_size // 2),  # Hidden → Output
            nn.ReLU(),
            nn.Linear(hidden_size // 2, num_classes)   # Output layer
        )

    def forward(self, x):
        return self.network(x)

# Inisialisasi model
input_features = 20
hidden_units = 128
num_classes = 5

model = SimpleClassifier(input_features, hidden_units, num_classes)
print(f"\n📌 Arsitektur Model:")
print(model)

# Hitung total parameter
total_params = sum(p.numel() for p in model.parameters())
trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
print(f"\n📌 Total Parameters: {total_params:,}")
print(f"📌 Trainable Parameters: {trainable_params:,}")

# ============================================
# 5. TRAINING LOOP - Latih Model
# ============================================

print("\n" + "=" * 45)
print("[5] TRAINING - Training Loop")
print("=" * 45)

# Buat data sintetis untuk demo
np.random.seed(42)
torch.manual_seed(42)

X_train = torch.randn(1000, input_features)
y_train = torch.randint(0, num_classes, (1000,))
X_test = torch.randn(200, input_features)
y_test = torch.randint(0, num_classes, (200,))

# DataLoader untuk batch processing
train_dataset = TensorDataset(X_train, y_train)
train_loader = DataLoader(train_dataset, batch_size=64, shuffle=True)

# Setup loss dan optimizer
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)
scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=10, gamma=0.1)

# Training loop
model.train()
num_epochs = 15
training_losses = []

print(f"\n📌 Training {num_epochs} epochs...")
print("-" * 45)

for epoch in range(num_epochs):
    epoch_loss = 0.0
    correct = 0
    total = 0

    for batch_X, batch_y in train_loader:
        # Forward pass
        outputs = model(batch_X)
        loss = criterion(outputs, batch_y)

        # Backward pass & optimization
        optimizer.zero_grad()     # Reset gradient
        loss.backward()           # Hitung gradient
        optimizer.step()          # Update weights

        epoch_loss += loss.item()
        _, predicted = outputs.max(1)
        total += batch_y.size(0)
        correct += predicted.eq(batch_y).sum().item()

    avg_loss = epoch_loss / len(train_loader)
    accuracy = 100. * correct / total
    training_losses.append(avg_loss)

    if (epoch + 1) % 3 == 0 or epoch == 0:
        print(f"   Epoch [{epoch+1:2d}/{num_epochs}] "
              f"Loss: {avg_loss:.4f} | Acc: {accuracy:.1f}%")

print("-" * 45)

# ============================================
# 6. EVALUASI MODEL
# ============================================

print("\n" + "=" * 45)
print("[6] EVALUASI - Testing Model")
print("=" * 45)

model.eval()  # Mode evaluasi (disable dropout, batch norm)
with torch.no_grad():  # Tidak perlu hitung gradient
    test_outputs = model(X_test)
    test_loss = criterion(test_outputs, y_test)
    _, predicted = test_outputs.max(1)
    test_accuracy = (predicted == y_test).sum().item() / len(y_test) * 100

print(f"\n📌 Test Loss: {test_loss.item():.4f}")
print(f"📌 Test Accuracy: {test_accuracy:.1f}%")

# Per kelas accuracy
for cls in range(num_classes):
    cls_mask = y_test == cls
    if cls_mask.sum() > 0:
        cls_acc = (predicted[cls_mask] == y_test[cls_mask]).float().mean().item() * 100
        print(f"   Kelas {cls}: {cls_acc:.1f}% accuracy ({cls_mask.sum().item()} samples)")

# ============================================
# 7. PREDIKSI DATA BARU
# ============================================

print("\n" + "=" * 45)
print("[7] PREDIKSI - Inference pada Data Baru")
print("=" * 45)

model.eval()
with torch.no_grad():
    new_data = torch.randn(3, input_features)  # 3 sample baru
    predictions = model(new_data)
    probabilities = torch.softmax(predictions, dim=1)
    predicted_classes = predictions.argmax(dim=1)

print(f"\n📌 Input shape: {new_data.shape}")
for i in range(len(new_data)):
    print(f"\n   Sample {i+1}:")
    print(f"   Predicted class: {predicted_classes[i].item()}")
    print(f"   Confidence:      {probabilities[i][predicted_classes[i]].item():.2%}")
    print(f"   All probabilities: {torch.round(probabilities[i] * 100, decimals=1).tolist()}")

# ============================================
# 8. SIMPAN & MUAT MODEL
# ============================================

print("\n" + "=" * 45)
print("[8] SAVE/LOAD - Model Persistence")
print("=" * 45)

# Simpan model (state dict - recommended way)
torch.save(model.state_dict(), 'simple_classifier.pth')
print(f"\n✅ Model disimpan ke 'simple_classifier.pth'")

# Muat model baru dari file
model_new = SimpleClassifier(input_features, hidden_units, num_classes)
model_new.load_state_dict(torch.load('simple_classifier.pth', weights_only=True))
model_new.eval()
print(f"✅ Model dimuat dari file")

# Verifikasi: prediksi harus sama
with torch.no_grad():
    pred_original = model(new_data)
    pred_loaded = model_new(new_data)

match = torch.allclose(pred_original, pred_loaded, atol=1e-6)
print(f"✅ Prediksi cocok: {match}")

# ============================================
# 9. VISUALISASI TRAINING (Text-based)
# ============================================

print("\n" + "=" * 45)
print("[9] VISUALISASI - Training Progress")
print("=" * 45)

max_loss = max(training_losses)
min_loss = min(training_losses)
bar_width = 30

for i, loss in enumerate(training_losses):
    bar_len = int((loss - min_loss) / (max_loss - min_loss + 1e-8) * bar_width)
    bar = '█' * bar_len + '░' * (bar_width - bar_len)
    marker = " ← akhir" if i == len(training_losses) - 1 else ""
    print(f"   Epoch {i+1:2d} |{bar}| {loss:.4f}{marker}")

# ============================================
# RINGKASAN
# ============================================

print("\n" + "=" * 45)
print("📝 RINGKASAN - Konsep PyTorch")
print("=" * 45)

summary = """
1. TENSOR → Analog NumPy array, bisa di GPU
   • torch.tensor(), torch.randn(), torch.zeros()
   • .to('cuda') untuk GPU acceleration

2. AUTOGRAD → Automatic differentiation
   • requires_grad=True untuk tracking
   • .backward() untuk hitung gradient

3. nn.Module → Building block neural network
   • nn.Linear, nn.Conv2d, nn.LSTM, dll
   • nn.Sequential untuk stack layer

4. TRAINING LOOP → 4 langkah utama:
   a. optimizer.zero_grad()    ← Reset gradient
   b. loss = criterion(out, y) ← Hitung loss
   c. loss.backward()          ← Backpropagation
   d. optimizer.step()         ← Update weights

5. EVALUASI → model.eval() + torch.no_grad()
   • Disable dropout & batch norm updates
   • Tidak perlu hitung gradient

6. SAVE/LOAD → torch.save() / load_state_dict()
   • Simpan state dict (bukan seluruh model)
"""

print(summary)

print("=" * 45)
print("   ✅ PyTorch Basics Demo Selesai!")
print("=" * 45)

# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
CNN & TRANSFER LEARNING - Image Classification
============================================
Jalankan: python 02_cnn_image_classifier.py
Instalasi: pip install torch torchvision matplotlib
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import torchvision.transforms as transforms
import numpy as np

print("=" * 55)
print("   🖼️ CNN & TRANSFER LEARNING - Image Classification")
print("=" * 55)

# ============================================
# 1. MEMBANGUN CNN DARI NOL
# ============================================

print("\n" + "=" * 45)
print("[1] CNN ARCHITECTURE - Convolutional Neural Network")
print("=" * 45)

class SimpleCNN(nn.Module):
    """
    CNN untuk klasifikasi gambar kecil (32x32, RGB)
    
    Arsitektur:
    Input → Conv → ReLU → Pool → Conv → ReLU → Pool → FC → Output
    """
    def __init__(self, num_classes=10):
        super().__init__()

        # Block 1: Convolutional layers
        self.conv_layers = nn.Sequential(
            # Input: (B, 3, 32, 32)
            nn.Conv2d(3, 32, kernel_size=3, padding=1),   # → (B, 32, 32, 32)
            nn.BatchNorm2d(32),                           # Normalisasi
            nn.ReLU(),                                    # Aktivasi
            nn.MaxPool2d(2, 2),                           # → (B, 32, 16, 16)

            # Layer kedua
            nn.Conv2d(32, 64, kernel_size=3, padding=1),  # → (B, 64, 16, 16)
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),                           # → (B, 64, 8, 8)
        )

        # Block 2: Fully connected layers
        self.fc_layers = nn.Sequential(
            nn.Flatten(),                                 # → (B, 64*8*8) = (B, 4096)
            nn.Dropout(0.5),                              # Regularisasi
            nn.Linear(64 * 8 * 8, 128),                   # → (B, 128)
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(128, num_classes)                   # → (B, num_classes)
        )

    def forward(self, x):
        x = self.conv_layers(x)
        x = self.fc_layers(x)
        return x

# Inisialisasi model
cnn_model = SimpleCNN(num_classes=10)
print(f"\n📌 Arsitektur CNN:")
print(cnn_model)

# Hitung parameter
total_params = sum(p.numel() for p in cnn_model.parameters())
conv_params = sum(p.numel() for p in cnn_model.conv_layers.parameters())
fc_params = sum(p.numel() for p in cnn_model.fc_layers.parameters())

print(f"\n📌 Parameter Statistics:")
print(f"   Total:      {total_params:,}")
print(f"   Conv layers: {conv_params:,} ({100*conv_params/total_params:.1f}%)")
print(f"   FC layers:  {fc_params:,} ({100*fc_params/total_params:.1f}%)")

# ============================================
# 2. DATA SYNTHETIC - Simulasi Dataset Gambar
# ============================================

print("\n" + "=" * 45)
print("[2] DATA PREPARATION - Synthetic Image Dataset")
print("=" * 45)

np.random.seed(42)
torch.manual_seed(42)

def create_synthetic_dataset(n_samples, img_size=32, num_classes=10):
    """Buat dataset sintetis untuk demo"""
    # Gambar random (seperti noise)
    images = torch.randn(n_samples, 3, img_size, img_size)
    labels = torch.randint(0, num_classes, (n_samples,))
    return images, labels

# Buat dataset
X_train, y_train = create_synthetic_dataset(2000)
X_val, y_val = create_synthetic_dataset(400)
X_test, y_test = create_synthetic_dataset(500)

print(f"\n📌 Dataset Statistics:")
print(f"   Training:  {len(X_train):,} samples")
print(f"   Validation:{len(X_val):,} samples")
print(f"   Testing:   {len(X_test):,} samples")
print(f"   Image size: ({X_train.shape[1]}, {X_train.shape[2]}, {X_train.shape[3]})")

# Data augmentation (transformasi gambar untuk training)
train_transform = transforms.Compose([
    transforms.RandomHorizontalFlip(p=0.5),     # Flip horizontal
    transforms.RandomRotation(15),              # Rotasi ±15 derajat
    transforms.ColorJitter(brightness=0.2),     # Variasi brightness
])

test_transform = transforms.Compose([
    # Tidak ada augmentasi untuk test/val
])

# DataLoader
train_dataset = TensorDataset(X_train, y_train)
train_loader = DataLoader(train_dataset, batch_size=64, shuffle=True)

val_dataset = TensorDataset(X_val, y_val)
val_loader = DataLoader(val_dataset, batch_size=64, shuffle=False)

test_dataset = TensorDataset(X_test, y_test)
test_loader = DataLoader(test_dataset, batch_size=64, shuffle=False)

print(f"\n📌 Data Augmentation (Training only):")
print("   • Random Horizontal Flip")
print("   • Random Rotation ±15°")
print("   • Color Jitter (brightness)")

# ============================================
# 3. TRAINING CNN
# ============================================

print("\n" + "=" * 45)
print("[3] TRAINING - Melatih CNN")
print("=" * 45)

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
cnn_model = cnn_model.to(device)

criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(cnn_model.parameters(), lr=0.001, weight_decay=1e-4)
scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=20)

# Training metrics tracking
train_losses = []
val_accuracies = []
best_val_acc = 0.0

num_epochs = 15
print(f"\n📌 Device: {device}")
print(f"📌 Epochs: {num_epochs}")
print("-" * 45)

for epoch in range(num_epochs):
    # === Training Phase ===
    cnn_model.train()
    running_loss = 0.0
    correct_train = 0
    total_train = 0

    for batch_X, batch_y in train_loader:
        batch_X, batch_y = batch_X.to(device), batch_y.to(device)

        optimizer.zero_grad()
        outputs = cnn_model(batch_X)
        loss = criterion(outputs, batch_y)
        loss.backward()

        # Gradient clipping (mencegah exploding gradient)
        torch.nn.utils.clip_grad_norm_(cnn_model.parameters(), max_norm=1.0)

        optimizer.step()

        running_loss += loss.item() * batch_X.size(0)
        _, predicted = outputs.max(1)
        total_train += batch_y.size(0)
        correct_train += predicted.eq(batch_y).sum().item()

    train_loss = running_loss / total_train
    train_acc = 100. * correct_train / total_train

    # === Validation Phase ===
    cnn_model.eval()
    correct_val = 0
    total_val = 0

    with torch.no_grad():
        for batch_X, batch_y in val_loader:
            batch_X, batch_y = batch_X.to(device), batch_y.to(device)
            outputs = cnn_model(batch_X)
            _, predicted = outputs.max(1)
            total_val += batch_y.size(0)
            correct_val += predicted.eq(batch_y).sum().item()

    val_acc = 100. * correct_val / total_val
    train_losses.append(train_loss)
    val_accuracies.append(val_acc)

    # Update learning rate
    scheduler.step()

    # Print progress (setiap 3 epoch atau epoch pertama/terakhir)
    if (epoch + 1) % 3 == 0 or epoch == 0 or epoch == num_epochs - 1:
        marker = " ← best" if val_acc > best_val_acc else ""
        if val_acc > best_val_acc:
            best_val_acc = val_acc
            # Simpan model terbaik
            torch.save(cnn_model.state_dict(), 'best_cnn_model.pth')

        print(f"   Epoch [{epoch+1:2d}/{num_epochs}] "
              f"Train Loss: {train_loss:.4f} | Train Acc: {train_acc:.1f}% | "
              f"Val Acc: {val_acc:.1f}%{marker}")

print("-" * 45)
print(f"\n✅ Best Validation Accuracy: {best_val_acc:.1f}%")

# ============================================
# 4. TRANSFER LEARNING dengan TorchVision
# ============================================

print("\n" + "=" * 45)
print("[4] TRANSFER LEARNING - Pre-trained Models")
print("=" * 45)

from torchvision.models import resnet18, ResNet18_Weights, efficientnet_b0, EfficientNet_B0_Weights

# Model-model pre-trained yang tersedia
models_available = {
    'ResNet-18': ('ringan, cepat', resnet18),
    'EfficientNet-B0': ('efisien, akurat', None),  # Akan di-load dinamis
}

print(f"\n📌 Model Pre-trained yang Tersedia:")
for name, (desc, _) in models_available.items():
    print(f"   • {name}: {desc}")

# Load ResNet-18 dengan weight ImageNet
weights = ResNet18_Weights.DEFAULT
resnet = resnet18(weights=weights)

print(f"\n📌 ResNet-18 Architecture (pre-trained ImageNet):")
print(f"   Total parameters: {sum(p.numel() for p in resnet.parameters()):,}")

# Freeze semua layer
for param in resnet.parameters():
    param.requires_grad = False

# Ganti classifier untuk tugas kita (10 kelas)
num_features = resnet.fc.in_features
resnet.fc = nn.Sequential(
    nn.Dropout(0.5),
    nn.Linear(num_features, 256),
    nn.ReLU(),
    nn.Dropout(0.3),
    nn.Linear(256, 10)  # 10 kelas custom
)

print(f"\n📌 Transfer Learning Setup:")
print(f"   Base model: ResNet-18 (ImageNet weights)")
print(f"   Frozen layers: {len([p for p in resnet.parameters() if not p.requires_grad])}")
print(f"   Trainable layers: {len([p for p in resnet.parameters() if p.requires_grad])}")
print(f"   New classifier: Dropout → Linear(512→256) → ReLU → Dropout → Linear(256→10)")

# Training transfer learning (hanya classifier yang di-train)
transfer_optimizer = optim.Adam(resnet.fc.parameters(), lr=0.001)
resnet = resnet.to(device)

print(f"\n📌 Training Transfer Learning (5 epochs)...")
for epoch in range(5):
    resnet.train()
    epoch_loss = 0.0
    correct = 0
    total = 0

    for batch_X, batch_y in train_loader:
        batch_X, batch_y = batch_X.to(device), batch_y.to(device)

        transfer_optimizer.zero_grad()
        outputs = resnet(batch_X)
        loss = criterion(outputs, batch_y)
        loss.backward()
        transfer_optimizer.step()

        epoch_loss += loss.item()
        _, predicted = outputs.max(1)
        total += batch_y.size(0)
        correct += predicted.eq(batch_y).sum().item()

    avg_loss = epoch_loss / len(train_loader)
    acc = 100. * correct / total
    print(f"   Epoch {epoch+1}/5 | Loss: {avg_loss:.4f} | Acc: {acc:.1f}%")

# ============================================
# 5. EVALUASI & PREDIKSI
# ============================================

print("\n" + "=" * 45)
print("[5] EVALUASI - Testing CNN Model")
print("=" * 45)

cnn_model.eval()
total_correct = 0
total_samples = 0
per_class_stats = {i: {'correct': 0, 'total': 0} for i in range(10)}

with torch.no_grad():
    for batch_X, batch_y in test_loader:
        batch_X, batch_y = batch_X.to(device), batch_y.to(device)
        outputs = cnn_model(batch_X)
        _, predicted = outputs.max(1)

        total_samples += batch_y.size(0)
        total_correct += predicted.eq(batch_y).sum().item()

        for cls in range(10):
            mask = batch_y == cls
            per_class_stats[cls]['total'] += mask.sum().item()
            per_class_stats[cls]['correct'] += (predicted[mask] == cls).sum().item()

overall_acc = 100. * total_correct / total_samples
print(f"\n📌 Overall Test Accuracy: {overall_acc:.1f}%")
print(f"   Total samples: {total_samples}")
print(f"   Correct predictions: {total_correct}")

print(f"\n📌 Per-Class Accuracy:")
for cls in range(10):
    stats = per_class_stats[cls]
    if stats['total'] > 0:
        acc = 100. * stats['correct'] / stats['total']
        bar_len = int(acc / 100 * 20)
        bar = '█' * bar_len + '░' * (20 - bar_len)
        print(f"   Class {cls}: |{bar}| {acc:5.1f}% ({stats['correct']}/{stats['total']})")

# ============================================
# 6. PREDIKSI GAMBAR BARU
# ============================================

print("\n" + "=" * 45)
print("[6] INFERENCE - Prediksi Gambar Baru")
print("=" * 45)

cnn_model.eval()
with torch.no_grad():
    # Simulasi gambar baru (random noise untuk demo)
    new_images = torch.randn(3, 3, 32, 32).to(device)
    outputs = cnn_model(new_images)
    probabilities = torch.softmax(outputs, dim=1)
    predictions = outputs.argmax(dim=1)

print(f"\n📌 Prediksi pada 3 gambar baru:")
for i in range(3):
    pred_class = predictions[i].item()
    confidence = probabilities[i][pred_class].item()
    top_3_probs, top_3_indices = probabilities[i].topk(3)

    print(f"\n   Gambar {i+1}:")
    print(f"   Predicted: Class {pred_class} (confidence: {confidence:.2%})")
    print(f"   Top 3 predictions:")
    for j in range(3):
        cls_idx = top_3_indices[j].item()
        prob = top_3_probs[j].item()
        marker = " ← predicted" if cls_idx == pred_class else ""
        print(f"     Class {cls_idx}: {prob:.2%}{marker}")

# ============================================
# 7. TRAINING PROGRESS VISUALIZATION
# ============================================

print("\n" + "=" * 45)
print("[7] VISUALISASI - Training Progress")
print("=" * 45)

bar_width = 30
max_acc = max(val_accuracies) if val_accuracies else 100

for i, acc in enumerate(val_accuracies):
    bar_len = int(acc / 100 * bar_width)
    bar = '█' * bar_len + '░' * (bar_width - bar_len)
    marker = ""
    if acc == max_acc:
        marker = " ← best"
    elif i == len(val_accuracies) - 1:
        marker = " ← final"

    print(f"   Epoch {i+1:2d} |{bar}| Val Acc: {acc:.1f}%{marker}")

# ============================================
# RINGKASAN
# ============================================

print("\n" + "=" * 45)
print("📝 RINGKASAN - CNN & Transfer Learning")
print("=" * 45)

summary = """
CNN (Convolutional Neural Network):
• Conv2d: Ekstrak fitur dari gambar (edges, textures, shapes)
• MaxPool2d: Downsample (kurangi resolusi, tahan translasi)
• BatchNorm: Stabilkan training, percepat konvergensi
• Dropout: Cegah overfitting

Transfer Learning:
1. Load model pre-trained (ImageNet = 1000 kelas)
2. Freeze layer convolutional (feature extractor)
3. Ganti classifier untuk tugas kita
4. Train hanya classifier (hemat waktu & data!)

Tips untuk Production:
• Data augmentation → lebih banyak variasi training data
• Learning rate scheduling → cosine annealing, reduce on plateau
• Early stopping → stop jika validation loss tidak improve
• Model ensemble → gabungkan beberapa model untuk akurasi lebih tinggi

Model Pre-trained Populer (TorchVision):
• ResNet-18/50: Akurat & stabil
• EfficientNet-B0/B7: Efisien compute
• MobileNetV2/V3: Ringan untuk mobile
• ViT (Vision Transformer): State-of-the-art accuracy
"""

print(summary)

print("=" * 45)
print("   ✅ CNN & Transfer Learning Demo Selesai!")
print("=" * 45)

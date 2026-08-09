# -*- coding: utf-8 -*-
"""
📡 Real-Time Monitoring — Demo 01: YOLOv8 Object Detection

Deteksi objek pada gambar dan webcam menggunakan YOLOv8 + PyTorch.
Cocok untuk: CCTV analysis, people counting, vehicle detection.

Requirements: pip install ultralytics opencv-python torch torchvision
"""

import sys
sys.stdout.reconfigure(encoding="utf-8")  # Fix emoji di Windows Git Bash

import cv2
import numpy as np
from pathlib import Path
from ultralytics import YOLO

# ============================================================
# KONFIGURASI
# ============================================================

MODEL_NAME = "yolov8n.pt"       # nano, small, medium, large, xlarge
CONFIDENCE_THRESHOLD = 0.4      # Minimum confidence (0-1)
IOU_THRESHOLD = 0.45            # IoU untuk NMS (Non-Maximum Suppression)
IMAGE_SIZE = 640                # Input resolution
DEVICE = "cpu"                  # "cpu", "cuda", atau "auto"

# Warna untuk setiap class (COCO dataset - 80 classes)
COLORS = np.random.randint(0, 255, size=(80, 3), dtype=np.uint8)

# ============================================================
# FUNGSI BANTUAN
# ============================================================

def draw_detections(frame, results, show_conf=True):
    """Gambar bounding box dan label pada frame."""
    for result in results:
        boxes = result.boxes
        names = result.names
        
        for i, box in enumerate(boxes):
            # Koordinat bounding box [x1, y1, x2, y2]
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            
            # Class dan confidence
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            class_name = names[cls_id]
            
            # Warna berdasarkan class
            color = tuple(int(c) for c in COLORS[cls_id % len(COLORS)])
            
            # Gambar bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            
            # Label text
            label = f"{class_name}" if not show_conf else f"{class_name} {conf:.2f}"
            label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)[0]
            label_rect = (x1, y1 - label_size[1] - 5, label_size[0], label_size[1] + 5)
            
            # Background untuk label
            cv2.rectangle(frame, (label_rect[0], label_rect[1]), 
                         (label_rect[0] + label_rect[2], label_rect[1] + label_rect[3]), 
                         color, -1)
            cv2.putText(frame, label, (x1, y1 - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    return frame


def count_objects_by_class(results):
    """Hitung jumlah objek per class."""
    counts = {}
    for result in results:
        names = result.names
        for box in result.boxes:
            cls_id = int(box.cls[0])
            class_name = names[cls_id]
            counts[class_name] = counts.get(class_name, 0) + 1
    return counts


def print_detection_summary(results):
    """Cetak ringkasan deteksi ke console."""
    total_objects = sum(len(r.boxes) for r in results)
    
    if total_objects == 0:
        print("   🔍 Tidak ada objek terdeteksi")
        return
    
    counts = count_objects_by_class(results)
    print(f"   📊 Total objek: {total_objects}")
    
    for class_name, count in sorted(counts.items(), key=lambda x: -x[1]):
        emoji_map = {
            "person": "👤", "car": "🚗", "truck": "🚛",
            "dog": "🐕", "cat": "🐈", "bicycle": "🚲",
            "motorcycle": "🏍️", "bus": "🚌"
        }
        emoji = emoji_map.get(class_name, "⬜")
        print(f"   {emoji} {class_name}: {count}")


# ============================================================
# MODE 1: Deteksi pada Gambar Statis
# ============================================================

def demo_image_detection():
    """Deteksi objek pada gambar."""
    print("\n" + "="*60)
    print("📸 MODE 1: Deteksi pada Gambar")
    print("="*60)
    
    # Buat test image jika tidak ada (gradient dengan shapes)
    test_image = create_test_image()
    
    print(f"\n⚙️  Loading model {MODEL_NAME}...")
    model = YOLO(MODEL_NAME)
    
    print(f"🔍 Menganalisis gambar ({test_image.shape[1]}x{test_image.shape[0]})...")
    results = model(test_image, conf=CONFIDENCE_THRESHOLD, iou=IOU_THRESHOLD, verbose=False)
    
    # Gambar deteksi pada image asli
    output_image = draw_detections(test_image.copy(), results)
    
    # Cetak ringkasan
    print_detection_summary(results)
    
    # Simpan hasil (opsional - uncomment jika ingin save)
    # output_image.save("detection_result.jpg")
    print(f"\n✅ Deteksi selesai!")


def create_test_image():
    """Buat gambar test sederhana dengan shapes berwarna."""
    img = np.zeros((480, 640, 3), dtype=np.uint8)
    
    # Background gradient
    for i in range(480):
        img[i, :] = [int(i * 0.5), int(i * 0.3), 100]
    
    # Gambar beberapa shapes (simulasi objek)
    cv2.circle(img, (200, 200), 60, (255, 0, 0), -1)      # Merah
    cv2.rectangle(img, (350, 100), (450, 250), (0, 255, 0), -1)  # Hijau
    cv2.circle(img, (500, 350), 40, (0, 0, 255), -1)      # Biru
    
    cv2.putText(img, "Test Image", (20, 30), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    return img


# ============================================================
# MODE 2: Deteksi pada Webcam Real-Time
# ============================================================

def demo_webcam_detection():
    """Deteksi objek real-time dari webcam."""
    print("\n" + "="*60)
    print("📹 MODE 2: Deteksi Webcam Real-Time")
    print("="*60)
    
    model = YOLO(MODEL_NAME)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("\n⚠️  Webcam tidak tersedia. Coba gunakan Mode 1 (gambar).")
        return
    
    # Set resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    import time
    fps_counter = 0
    start_time = time.time()
    frame_skip = 1  # Proses setiap N frame (untuk performa)
    frame_count = 0
    
    print("\n📷 Webcam aktif! Tekan 'q' untuk keluar.")
    print("💡 Tips: Gerakkan tangan atau bawa objek ke depan kamera\n")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame_count += 1
        results = []
        
        # Deteksi (skip beberapa frame untuk performa)
        if frame_count % (frame_skip + 1) == 0:
            results = model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
            detected_objects = count_objects_by_class(results)
        
        # Gambar bounding box
        if results:
            frame = draw_detections(frame, results)
            
            # Info panel di pojok kiri atas
            info_y = 25
            for obj, count in detected_objects.items():
                cv2.putText(frame, f"{obj}: {count}", (10, info_y), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                info_y += 20
        
        # Hitung FPS
        fps_counter += 1
        elapsed = time.time() - start_time
        if elapsed >= 1.0:
            fps = fps_counter / elapsed
            cv2.putText(frame, f"FPS: {fps:.1f}", (10, 465), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            fps_counter = 0
            start_time = time.time()
        
        # Tampilkan frame
        cv2.imshow("YOLOv8 Real-Time Detection", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print("\n✅ Webcam detection selesai!")


# ============================================================
# MODE 3: Batch Processing (Multiple Images)
# ============================================================

def demo_batch_processing():
    """Proses banyak gambar sekaligus."""
    print("\n" + "="*60)
    print("📁 MODE 3: Batch Processing")
    print("="*60)
    
    model = YOLO(MODEL_NAME)
    
    # Buat beberapa test images
    test_images = []
    for i in range(5):
        img = create_test_image()
        cv2.putText(img, f"Image {i+1}", (20, 460), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)
        test_images.append(img)
    
    import time
    print(f"\n⚙️  Processing {len(test_images)} images...")
    start = time.time()
    
    # Batch inference (lebih cepat daripada satu per satu)
    results = model(test_images, conf=CONFIDENCE_THRESHOLD, verbose=False)
    
    elapsed = time.time() - start
    print(f"⏱️  Total waktu: {elapsed:.2f} detik")
    print(f"⚡ Rata-rata: {elapsed/len(test_images)*1000:.1f} ms per image")
    
    for i, result in enumerate(results):
        total = len(result.boxes)
        counts = count_objects_by_class([result])
        print(f"\n   📷 Image {i+1}: {total} objects detected")
        for obj, cnt in counts.items():
            print(f"      - {obj}: {cnt}")


# ============================================================
# MODE 4: Benchmark & Performance Test
# ============================================================

def demo_benchmark():
    """Uji performa model."""
    print("\n" + "="*60)
    print("⚡ MODE 4: Benchmark Performance")
    print("="*60)
    
    import time
    
    # Buat test image
    test_img = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
    
    model_sizes = ["yolov8n.pt", "yolov8s.pt"]  # nano dan small saja untuk demo
    
    for size in model_sizes:
        print(f"\n🔬 Testing {size}...")
        model = YOLO(size)
        
        # Warmup
        for _ in range(5):
            model(test_img, verbose=False)
        
        # Benchmark (10 iterations)
        times = []
        for i in range(10):
            start = time.perf_counter()
            model(test_img, conf=CONFIDENCE_THRESHOLD, verbose=False)
            elapsed_ms = (time.perf_counter() - start) * 1000
            times.append(elapsed_ms)
        
        print(f"   ⏱️  Average:  {np.mean(times):.2f} ms")
        print(f"   📊 Median:   {np.median(times):.2f} ms")
        print(f"   🔥 Best:     {min(times):.2f} ms ({1/min(times):.1f} FPS)")
        print(f"   ❄️  Worst:    {max(times):.2f} ms")


# ============================================================
# MENU UTAMA
# ============================================================

def main():
    """Menu utama untuk memilih mode demo."""
    print("\n" + "🔍"*30)
    print("   YOLOv8 OBJECT DETECTION — Real-Time Monitoring Demo")
    print("🔍"*30)
    
    print("\n📋 Pilih Mode:")
    print("   1️⃣  Deteksi pada Gambar (statis)")
    print("   2️⃣  Deteksi Webcam Real-Time")
    print("   3️⃣  Batch Processing (multiple images)")
    print("   4️⃣  Benchmark Performance Test")
    
    try:
        choice = input("\n👉 Pilih mode (1-4): ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\n👋 Sampai jumpa!")
        return
    
    modes = {
        "1": demo_image_detection,
        "2": demo_webcam_detection,
        "3": demo_batch_processing,
        "4": demo_benchmark
    }
    
    if choice in modes:
        try:
            modes[choice]()
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("\n⚠️  Pilihan tidak valid. Menjalankan Mode 1 (gambar) sebagai default.")
        demo_image_detection()


if __name__ == "__main__":
    main()

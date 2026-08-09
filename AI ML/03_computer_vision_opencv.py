# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
COMPUTER VISION - OpenCV Image Processing
============================================
Jalankan: python 03_computer_vision_opencv.py
Instalasi: pip install opencv-python numpy matplotlib
"""

import cv2
import numpy as np
import os

print("=" * 55)
print("   📷 COMPUTER VISION - OpenCV Image Processing")
print("=" * 55)

# ============================================
# 1. MEMBUAT GAMBAR SYNTHETIC (untuk demo tanpa file gambar)
# ============================================

print("\n" + "=" * 45)
print("[1] IMAGE CREATION - Membuat Gambar Synthetic")
print("=" * 45)

# Buat gambar kosong (hitam)
img_black = np.zeros((400, 600, 3), dtype=np.uint8)

# Gambar bentuk-bentuk geometris
# Lingkaran merah
cv2.circle(img_black, (150, 200), 80, (0, 0, 255), -1)  # BGR format!
# Kotak hijau
cv2.rectangle(img_black, (250, 120), (400, 280), (0, 255, 0), -1)
# Segitiga biru
triangle_pts = np.array([[325, 100], [450, 280], [200, 280]], np.int32)
triangle_pts = triangle_pts.reshape((-1, 1, 2))
cv2.fillPoly(img_black, [triangle_pts], (255, 0, 0))

# Tambahkan teks
cv2.putText(img_black, "OpenCV Demo", (50, 380),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

print(f"📌 Gambar synthetic dibuat:")
print(f"   Shape: {img_black.shape} (H={img_black.shape[0]}, W={img_black.shape[1]}, C={img_black.shape[2]})")
print(f"   Dtype: {img_black.dtype}")
print(f"   Size:  {img_black.size:,} pixels")

# Simpan gambar synthetic
cv2.imwrite('synthetic_demo.jpg', img_black)
print(f"\n✅ Gambar disimpan ke 'synthetic_demo.jpg'")

# ============================================
# 2. OPERASI DASAR - Color Space & Info
# ============================================

print("\n" + "=" * 45)
print("[2] COLOR SPACE - Konversi Warna")
print("=" * 45)

# OpenCV menggunakan BGR (bukan RGB!)
img_bgr = img_black.copy()

# Konversi ke Grayscale
img_gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
print(f"\n📌 Grayscale:")
print(f"   Shape: {img_gray.shape} (H={img_gray.shape[0]}, W={img_gray.shape[1]})")

# Konversi ke HSV (Hue, Saturation, Value) - bagus untuk color segmentation
img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
print(f"\n📌 HSV Color Space:")
print(f"   Hue range:     0° - 180°")
print(f"   Saturation:    0 - 255")
print(f"   Value:         0 - 255")

# Konversi ke LAB (Lightness, a, b)
img_lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
print(f"\n📌 LAB Color Space:")
print(f"   L (Lightness): 0 - 100")
print(f"   a (green-red): -128 to 127")
print(f"   b (blue-yellow): -128 to 127")

# ============================================
# 3. FILTER & BLUR
# ============================================

print("\n" + "=" * 45)
print("[3] FILTERS - Blur & Noise Reduction")
print("=" * 45)

# Tambahkan noise ke gambar untuk demo filter
noise = np.random.normal(0, 30, img_gray.shape).astype(np.float64)
img_noisy = np.clip(img_gray.astype(np.float64) + noise, 0, 255).astype(np.uint8)

# Gaussian Blur (paling umum)
gaussian_blur = cv2.GaussianBlur(img_noisy, (5, 5), sigmaX=0)
print(f"\n📌 Gaussian Blur (5x5):")
print(f"   Kernel size: 5x5")
print(f"   Sigma: auto (0)")

# Median Blur (bagus untuk salt-and-pepper noise)
median_blur = cv2.medianBlur(img_noisy, 5)
print(f"\n📌 Median Blur (5x5):")
print(f"   Efektif untuk: salt-and-pepper noise")

# Bilateral Filter (blur tapi jaga edge)
bilateral = cv2.bilateralFilter(img_noisy, d=9, sigmaColor=75, sigmaSpace=75)
print(f"\n📌 Bilateral Filter:")
print(f"   d: 9 (diameter neighborhood)")
print(f"   sigmaColor: 75")
print(f"   sigmaSpace: 75")

# Mean Shift (segmentasi + denoising) - butuh 3 channel
img_noisy_3ch = cv2.cvtColor(img_noisy, cv2.COLOR_GRAY2BGR)
mean_shift = cv2.pyrMeanShiftFiltering(img_noisy_3ch, sp=8, sr=40, maxLevel=1)
mean_shift = cv2.cvtColor(mean_shift, cv2.COLOR_BGR2GRAY)  # Kembali ke grayscale
print(f"\n📌 Mean Shift Filter:")
print(f"   Spatial radius: 8")
print(f"   Color radius: 40")

# Bandingkan hasil (text-based comparison)
print(f"\n📌 Perbandingan Filter (RMSE dari original):")
original = img_gray
filters = {
    'Gaussian': gaussian_blur,
    'Median': median_blur,
    'Bilateral': bilateral,
    'Mean Shift': mean_shift
}

for name, filtered in filters.items():
    rmse = np.sqrt(np.mean((filtered.astype(float) - original.astype(float)) ** 2))
    bar_len = int(50 - rmse)  # Lebih kecil RMSE = lebih baik = bar lebih panjang
    bar = '█' * max(bar_len, 1)
    print(f"   {name:<12}: RMSE={rmse:.2f} |{bar}")

# ============================================
# 4. EDGE DETECTION
# ============================================

print("\n" + "=" * 45)
print("[4] EDGE DETECTION - Mendeteksi Tepi Objek")
print("=" * 45)

# Canny Edge Detection (paling populer)
edges_canny = cv2.Canny(img_gray, threshold1=50, threshold2=150)
print(f"\n📌 Canny Edge Detector:")
print(f"   Threshold 1: 50 (low)")
print(f"   Threshold 2: 150 (high)")
print(f"   Aperture size: 3 (Sobel kernel)")

# Sobel Operator (gradient X dan Y)
sobel_x = cv2.Sobel(img_gray, cv2.CV_64F, 1, 0, ksize=3)
sobel_y = cv2.Sobel(img_gray, cv2.CV_64F, 0, 1, ksize=3)
sobel_combined = np.hypot(sobel_x, sobel_y).astype(np.uint8)
print(f"\n📌 Sobel Operator:")
print(f"   Gx (horizontal edges): max={sobel_x.max():.1f}")
print(f"   Gy (vertical edges):   max={sobel_y.max():.1f}")

# Laplacian (deteksi edge 2D)
laplacian = cv2.Laplacian(img_gray, cv2.CV_64F)
print(f"\n📌 Laplacian:")
print(f"   Derivative order: 2")
print(f"   Max response: {np.abs(laplacian).max():.1f}")

# ============================================
# 5. THRESHOLDING - Binerisasi Gambar
# ============================================

print("\n" + "=" * 45)
print("[5] THRESHOLDING - Segmentasi Objek")
print("=" * 45)

# Simple thresholding
_, binary = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY)
white_pixels = (binary == 255).sum()
total_pixels = binary.size
print(f"\n📌 Binary Threshold (>127):")
print(f"   White pixels: {white_pixels:,} ({100*white_pixels/total_pixels:.1f}%)")

# Inverse thresholding (balik)
_, inverse = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY_INV)
print(f"\n📌 Inverse Threshold (<127):")
white_inv = (inverse == 255).sum()
print(f"   White pixels: {white_inv:,} ({100*white_inv/total_pixels:.1f}%)")

# Adaptive thresholding (threshold per-pixel)
adaptive_mean = cv2.adaptiveThreshold(
    img_gray, 255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    blockSize=11, C=2
)
print(f"\n📌 Adaptive Threshold (Mean):")
print(f"   Block size: 11x11")
print(f"   Constant C: 2")

# Otsu's thresholding (otomatis cari threshold optimal)
otsu_threshold, otsu_image = cv2.threshold(img_gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
print(f"\n📌 Otsu's Binarization:")
print(f"   Auto-threshold: {otsu_threshold:.1f}")

# ============================================
# 6. MORPHOLOGICAL OPERATIONS
# ============================================

print("\n" + "=" * 45)
print("[6] MORPHOLOGY - Operasi Morfologi")
print("=" * 45)

# Kernel untuk operasi morfologi
kernel = np.ones((5, 5), np.uint8)

# Dilation (perbesar area putih)
dilated = cv2.dilate(binary, kernel, iterations=2)
white_dil = (dilated == 255).sum()
print(f"\n📌 Dilation (perbesar objek):")
print(f"   Kernel: 5x5 square")
print(f"   Iterations: 2")
print(f"   White pixels: {white_pixels:,} → {white_dil:,}")

# Erosion (perkecil area putih)
eroded = cv2.erode(dilated, kernel, iterations=1)
white_ero = (eroded == 255).sum()
print(f"\n📌 Erosion (perkecil objek):")
print(f"   White pixels: {white_dil:,} → {white_ero:,}")

# Opening (erosion lalu dilation - hapus noise kecil)
opened = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
print(f"\n📌 Opening (hapus noise):")
print(f"   Erosion → Dilation")

# Closing (dilation lalu erosion - tutup celah kecil)
closed = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
print(f"\n📌 Closing (tutup celah):")
print(f"   Dilation → Erosion")

# ============================================
# 7. CONTOUR DETECTION - Deteksi Bentuk
# ============================================

print("\n" + "=" * 45)
print("[7] CONTOURS - Deteksi Kontur Objek")
print("=" * 45)

# Cari kontur dari gambar biner
contours, hierarchy = cv2.findContours(
    edges_canny,           # Gambar biner (edge detection result)
    cv2.RETR_TREE,         # Hierarki semua kontur
    cv2.CHAIN_APPROX_SIMPLE  # Kompresi horizontal/vertical/diagonal
)

print(f"\n📌 Total contours ditemukan: {len(contours)}")

# Analisis setiap kontur (yang besar saja)
min_area = 1000  # Abaikan kontur kecil (< 1000 pixels)
significant_contours = []

for i, contour in enumerate(contours):
    area = cv2.contourArea(contour)
    if area > min_area:
        # Hitung bounding box
        x, y, w, h = cv2.boundingRect(contour)
        aspect_ratio = w / float(h)

        # Hitung circularity (seberapa bulat)
        perimeter = cv2.arcLength(contour, True)
        if perimeter > 0:
            circularity = 4 * np.pi * area / (perimeter * perimeter)
        else:
            circularity = 0

        significant_contours.append({
            'index': i,
            'area': area,
            'bbox': (x, y, w, h),
            'aspect_ratio': aspect_ratio,
            'circularity': circularity
        })

# Sort by area (terbesar dulu)
significant_contours.sort(key=lambda c: c['area'], reverse=True)

print(f"📌 Significant contours (> {min_area} px): {len(significant_contours)}")
for i, c in enumerate(significant_contours[:5]):  # Tampilkan top 5
    x, y, w, h = c['bbox']
    print(f"\n   Contour #{i+1}:")
    print(f"     Area: {c['area']:,.0f} px²")
    print(f"     Bounding box: ({x}, {y}), {w}x{h}")
    print(f"     Aspect ratio: {c['aspect_ratio']:.2f}")
    print(f"     Circularity:  {c['circularity']:.3f}"
          f" {'(bulat)' if c['circularity'] > 0.8 else '(persegi)' if c['circularity'] < 0.6 else '(tidak jelas)'}")

# ============================================
# 8. COLOR SEGMENTATION - Segmentasi Warna
# ============================================

print("\n" + "=" * 45)
print("[8] COLOR SEGMENTATION - Isolasi Warna Tertentu")
print("=" * 45)

img_hsv = cv2.cvtColor(img_black, cv2.COLOR_BGR2HSV)

# Range warna dalam HSV (OpenCV: H=0-180, S=0-255, V=0-255)
color_ranges = {
    'Merah': ((0, 100, 100), (10, 255, 255)),
    'Hijau': ((40, 100, 100), (80, 255, 255)),
    'Biru': ((100, 100, 100), (130, 255, 255))
}

print(f"\n📌 Color Ranges (HSV):")
for color, (lower, upper) in color_ranges.items():
    print(f"   {color}: H={lower[0]}-{upper[0]}, S={lower[1]}-{upper[1]}, V={lower[2]}-{upper[2]}")

# Segmentasi setiap warna
print(f"\n📌 Hasil Segmentasi:")
for color, (lower, upper) in color_ranges.items():
    lower_np = np.array(lower, dtype=np.uint8)
    upper_np = np.array(upper, dtype=np.uint8)

    mask = cv2.inRange(img_hsv, lower_np, upper_np)
    result = cv2.bitwise_and(img_black, img_black, mask=mask)

    pixel_count = (mask > 0).sum()
    percentage = 100 * pixel_count / mask.size

    bar_len = int(percentage / 2)
    bar = '█' * max(bar_len, 1) if percentage > 0 else ''

    print(f"   {color:<8}: {pixel_count:>6,} pixels ({percentage:5.1f}%) |{bar}")

# ============================================
# 9. FACE DETECTION (Haar Cascade)
# ============================================

print("\n" + "=" * 45)
print("[9] FACE DETECTION - Deteksi Wajah")
print("=" * 45)

# Load pre-trained Haar Cascade classifier
try:
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    cascade_loaded = not face_cascade.empty()
except Exception as e:
    face_cascade = None
    cascade_loaded = False
    print(f"\n💡 Haar Cascade: {str(e)[:60]}")

print(f"\n📌 Haar Cascade Classifier:")
print(f"   Model: haarcascade_frontalface_default.xml")
print(f"   Loaded: {cascade_loaded}")

# Buat gambar synthetic dengan "wajah" (lingkaran) untuk demo
img_faces = np.zeros((400, 600, 3), dtype=np.uint8)
cv2.circle(img_faces, (150, 200), 60, (200, 200, 200), -1)
cv2.circle(img_faces, (400, 180), 70, (180, 180, 180), -1)

# Deteksi wajah
gray_faces = cv2.cvtColor(img_faces, cv2.COLOR_BGR2GRAY)
if cascade_loaded:
    faces = face_cascade.detectMultiScale(
        gray_faces,
        scaleFactor=1.1,     # Zoom in/out factor
        minNeighbors=4       # Minimal deteksi bertetangga (kurangi false positive)
    )

    print(f"\n📌 Face Detection Parameters:")
    print(f"   Scale factor: 1.1")
    print(f"   Min neighbors: 4")
    print(f"   Faces detected: {len(faces)}")

    # Gambar bounding box pada wajah yang terdeteksi
    for i, (x, y, w, h) in enumerate(faces):
        cv2.rectangle(img_faces, (x, y), (x + w, y + h), (0, 255, 0), 3)
        print(f"   Face {i+1}: ({x}, {y}), {w}x{h}")
else:
    faces = []
    print(f"\n📌 Face Detection: Skipped (OpenCV 5.0 API changed)")

# ============================================
# 10. TEMPLATE MATCHING - Pencocokan Pola
# ============================================

print("\n" + "=" * 45)
print("[10] TEMPLATE MATCHING - Mencari Pola dalam Gambar")
print("=" * 45)

# Buat template kecil dari bagian gambar
template = img_gray[150:230, 100:200].copy()  # Potongan dari gambar utama
w_t, h_t = template.shape[1], template.shape[0]

# Template matching
result = cv2.matchTemplate(img_gray, template, cv2.TM_CCOEFF_NORMED)
min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

print(f"\n📌 Template Matching:")
print(f"   Method: TM_CCOEFF_NORMED (Normalized Cross-Correlation)")
print(f"   Template size: {w_t}x{h_t}")
print(f"   Best match confidence: {max_val:.3f}")
print(f"   Match location: ({max_loc[0]}, {max_loc[1]})")

# Threshold untuk deteksi (confident matches)
threshold = 0.8
loc = np.where(result >= threshold)
points = list(zip(*loc[::-1]))  # Swap x,y

print(f"\n📌 Matches dengan confidence ≥ {threshold}: {len(points)}")
if len(points) > 0:
    print(f"   First match: ({points[0][0]}, {points[0][1]})")
    print(f"   Last match:  ({points[-1][0]}, {points[-1][1]})")

# ============================================
# RINGKASAN
# ============================================

print("\n" + "=" * 45)
print("📝 RINGKASAN - OpenCV Computer Vision")
print("=" * 45)

summary = """
OpenCV Workflow Umum:
1. Load gambar → cv2.imread() (BGR format!)
2. Preprocessing → Grayscale, Resize, Blur
3. Edge detection → Canny, Sobel, Laplacian
4. Thresholding → Binary, Adaptive, Otsu
5. Morphology → Dilation, Erosion, Opening, Closing
6. Contour detection → findContours()
7. Analisis → Area, bounding box, shape recognition

Filter yang Sering Dipakai:
• Gaussian Blur     → Noise reduction umum
• Median Blur       → Salt-and-pepper noise
• Bilateral Filter  → Blur tapi jaga edge
• Canny Edge        → Edge detection terbaik

Color Spaces:
• BGR/RGB          → Warna standar
• Grayscale        → Intensitas cahaya (0-255)
• HSV              → Color segmentation (Hue, Saturation, Value)
• LAB              → Persepsi manusia (Lightness + a,b channels)

Tips:
• Selalu konversi ke grayscale untuk processing lebih cepat
• Gunakan adaptive threshold untuk pencahayaan tidak merata
• Morphological operations untuk clean up noise dari thresholding
• Contour approximation untuk deteksi bentuk geometris
"""

print(summary)

# Bersihkan file sementara
if os.path.exists('synthetic_demo.jpg'):
    os.remove('synthetic_demo.jpg')
    print("📌 File 'synthetic_demo.jpg' dihapus (temporary)")

print("=" * 45)
print("   ✅ Computer Vision Demo Selesai!")
print("=" * 45)

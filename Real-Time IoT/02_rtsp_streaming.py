# -*- coding: utf-8 -*-
"""
📡 Real-Time Monitoring — Demo 02: RTSP Streaming & Video Processing

Streaming video dari kamera IP (RTSP) atau webcam, dengan OpenCV processing.
Fitur: frame capture, motion detection, region of interest (ROI), FPS monitoring.

Requirements: pip install opencv-python numpy
"""

import sys
sys.stdout.reconfigure(encoding="utf-8")  # Fix emoji di Windows Git Bash

import cv2
import numpy as np
import time
from collections import deque

# ============================================================
# KONFIGURASI
# ============================================================

# URL RTSP untuk berbagai brand kamera
RTSP_URLS = {
    "hikvision": "rtsp://admin:password@192.168.1.100/Streaming/channels/101",
    "dahua":     "rtsp://admin:password@192.168.1.100/cam/realmonitor?channel=1&subtype=0",
    "axis":      "rtsp://root:pass@192.168.1.100/axis-media/media.amp",
    "onvif":     "rtsp://admin:password@192.168.1.100/onvif1",
}

# Region of Interest (ROI) untuk motion detection
# Format: (x_start, y_start, x_end, y_end) dalam persentase (0-1)
ROI_REGION = None  # None = seluruh frame, atau (0.2, 0.3, 0.8, 0.7)

# Thresholds
MOTION_THRESHOLD = 30          # Minimum pixel difference untuk motion
MIN_MOTION_AREA = 500          # Minimum area contour (filter noise)
FRAME_WIDTH = 640              # Output resolution width
FRAME_HEIGHT = 480             # Output resolution height


# ============================================================
# MOTION DETECTION CLASS
# ============================================================

class MotionDetector:
    """Deteksi gerakan menggunakan background subtraction."""
    
    def __init__(self, history=50, threshold=30):
        """
        Args:
            history: Jumlah frame untuk background model
            threshold: Minimum difference untuk dianggap motion
        """
        self.history = history
        self.threshold = threshold
        self.prev_gray = None
        self.frame_count = 0
    
    def detect(self, frame, roi=None):
        """
        Deteksi motion pada frame.
        
        Args:
            frame: BGR image dari OpenCV
            roi: Tuple (x1, y1, x2, y2) untuk region of interest
        
        Returns:
            mask: Binary mask dari area yang bergerak
            contours: List contour objects
            has_motion: Boolean, True jika ada motion signifikan
        """
        # Convert ke grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Apply Gaussian blur untuk reduce noise
        gray = cv2.GaussianBlur(gray, (21, 21), 0)
        
        # ROI cropping jika specified
        if roi is not None:
            h, w = gray.shape
            x1, y1, x2, y2 = int(w*roi[0]), int(h*roi[1]), int(w*roi[2]), int(h*roi[3])
            gray_roi = gray[y1:y2, x1:x2]
        else:
            gray_roi = gray
        
        # Background subtraction
        if self.prev_gray is None:
            self.prev_gray = gray_roi.copy()
            return None, [], False
        
        diff = cv2.absdiff(gray_roi, self.prev_gray)
        mask = cv2.threshold(diff, self.threshold, 255, cv2.THRESH_BINARY)[1]
        
        # Morphological operations untuk clean up noise
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Filter berdasarkan area
        valid_contours = [c for c in contours if cv2.contourArea(c) > MIN_MOTION_AREA]
        
        has_motion = len(valid_contours) > 0
        
        # Update previous frame (adaptive background)
        self.frame_count += 1
        if self.frame_count % 30 == 0:  # Update setiap 30 frames
            self.prev_gray = gray_roi.copy()
        
        return mask, valid_contours, has_motion


# ============================================================
# FPS COUNTER CLASS
# ============================================================

class FPSCounter:
    """Hitung dan track FPS (Frames Per Second)."""
    
    def __init__(self, buffer_size=100):
        self.timestamps = deque(maxlen=buffer_size)
        self.start_time = None
    
    def update(self):
        """Update timestamp. Call setiap frame."""
        if self.start_time is None:
            self.start_time = time.time()
        self.timestamps.append(time.time())
    
    @property
    def current_fps(self):
        """FPS saat ini berdasarkan buffer."""
        if len(self.timestamps) < 2:
            return 0.0
        elapsed = self.timestamps[-1] - self.timestamps[0]
        return len(self.timestamps) / elapsed if elapsed > 0 else 0.0
    
    @property
    def uptime(self):
        """Total runtime dalam detik."""
        return time.time() - self.start_time if self.start_time else 0


# ============================================================
# STREAMING MODES
# ============================================================

def demo_webcam_stream():
    """Stream dari webcam USB dengan motion detection."""
    print("\n" + "="*60)
    print("📹 MODE 1: Webcam Streaming + Motion Detection")
    print("="*60)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("\n❌ Webcam tidak tersedia!")
        return
    
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
    
    detector = MotionDetector(threshold=MOTION_THRESHOLD)
    fps_counter = FPSCounter()
    
    motion_log = []  # Log timestamps ketika motion terdeteksi
    
    print("\n📷 Webcam aktif! Tekan:")
    print("   'q' — Quit")
    print("   's' — Save snapshot")
    print("   'm' — Toggle motion detection overlay\n")
    
    show_motion = True
    snapshot_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        fps_counter.update()
        
        # Motion detection
        mask, contours, has_motion = detector.detect(frame, ROI_REGION)
        
        if show_motion and contours:
            # Draw motion contours
            for contour in contours:
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            # Motion indicator
            if has_motion:
                motion_log.append(time.time())
                cv2.putText(frame, "🏃 MOTION!", (10, FRAME_HEIGHT - 20),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # FPS overlay
        fps = fps_counter.current_fps
        status_color = (0, 255, 0) if fps > 20 else (255, 165, 0) if fps > 10 else (255, 0, 0)
        cv2.putText(frame, f"FPS: {fps:.1f}", (FRAME_WIDTH - 100, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)
        
        # Timestamp overlay
        timestamp = time.strftime("%H:%M:%S")
        cv2.putText(frame, timestamp, (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Show frame
        cv2.imshow("Webcam Stream — Motion Detection", frame)
        
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            break
        elif key == ord('s'):
            snapshot_count += 1
            filename = f"snapshot_{snapshot_count}.jpg"
            cv2.imwrite(filename, frame)
            print(f"   📸 Snapshot saved: {filename}")
    
    cap.release()
    cv2.destroyAllWindows()
    
    # Summary
    total_motion_events = len(motion_log)
    print(f"\n✅ Stream selesai!")
    print(f"   ⏱️  Duration: {fps_counter.uptime:.1f} seconds")
    print(f"   📊 Motion events: {total_motion_events}")


def demo_rtsp_stream():
    """Stream dari RTSP camera (IP Camera)."""
    print("\n" + "="*60)
    print("📡 MODE 2: RTSP Streaming (IP Camera)")
    print("="*60)
    
    print("\n🌐 Pilih kamera:")
    for key, url in RTSP_URLS.items():
        print(f"   {key}: {url[:50]}...")
    print("   custom: URL sendiri")
    
    try:
        camera_type = input("\n👉 Pilih kamera: ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        print("\n\n⚠️  Dibatalkan.")
        return
    
    if camera_type in RTSP_URLS:
        rtsp_url = RTSP_URLS[camera_type]
    elif camera_type == "custom":
        try:
            rtsp_url = input("🔗 Masukkan URL RTSP: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n⚠️  Dibatalkan.")
            return
    else:
        # Default: coba webcam sebagai fallback
        print(f"\n⚠️  Kamera '{camera_type}' tidak dikenal. Menggunakan webcam.")
        demo_webcam_stream()
        return
    
    cap = cv2.VideoCapture(rtsp_url)
    
    # Timeout untuk koneksi RTSP
    start_time = time.time()
    while not cap.isOpened():
        if time.time() - start_time > 5:
            print("\n❌ Gagal terhubung ke kamera RTSP!")
            print("💡 Tips:")
            print("   - Periksa URL RTSP")
            print("   - Pastikan kamera online")
            print("   - Cek firewall (port 554)")
            return
        time.sleep(0.5)
    
    print(f"\n✅ Terhubung ke {camera_type}!")
    print("📡 Streaming dimulai... Tekan 'q' untuk keluar.\n")
    
    detector = MotionDetector()
    fps_counter = FPSCounter()
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("\n⚠️  Stream terputus! Mencoba reconnect...")
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
        
        fps_counter.update()
        
        # Resize jika perlu
        frame = cv2.resize(frame, (FRAME_WIDTH, FRAME_HEIGHT))
        
        # Motion detection
        _, contours, has_motion = detector.detect(frame)
        if contours:
            for contour in contours:
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # Overlay info
        fps = fps_counter.current_fps
        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        cv2.imshow(f"RTSP Stream — {camera_type}", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()


def demo_video_analysis():
    """Analisis video: color detection, edge detection, histogram."""
    print("\n" + "="*60)
    print("🔬 MODE 3: Video Analysis Tools")
    print("="*60)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("\n❌ Webcam tidak tersedia!")
        return
    
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
    
    analysis_mode = "original"  # original, edges, gray, hsv_red, histogram
    
    print("\n🔧 Tekan tombol untuk switch mode:")
    print("   '1' — Original")
    print("   '2' — Edge Detection (Canny)")
    print("   '3' — Grayscale + Blur")
    print("   '4' — Color Segmentation (Merah)")
    print("   '5' — Histogram Equalization")
    print("   'q' — Quit\n")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        processed = frame.copy()
        
        if analysis_mode == "edges":
            # Canny edge detection
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray, 50, 150)
            processed = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        
        elif analysis_mode == "gray":
            # Grayscale + Gaussian blur
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            blurred = cv2.GaussianBlur(gray, (15, 15), 0)
            processed = cv2.cvtColor(blurred, cv2.COLOR_GRAY2BGR)
        
        elif analysis_mode == "hsv_red":
            # Color segmentation — deteksi warna merah
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            lower_red = np.array([0, 100, 100])
            upper_red = np.array([15, 255, 255])
            mask = cv2.inRange(hsv, lower_red, upper_red)
            
            # Morphological cleanup
            kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
            mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
            
            # Apply mask dan draw contours
            processed = cv2.bitwise_and(frame, frame, mask=mask)
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for contour in contours:
                if cv2.contourArea(contour) > 500:
                    x, y, w, h = cv2.boundingRect(contour)
                    cv2.rectangle(processed, (x, y), (x + w, y + h), (255, 255, 0), 2)
        
        elif analysis_mode == "histogram":
            # Histogram equalization
            lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
            lab[:, :, 0] = cv2.equalizeHist(lab[:, :, 0])
            processed = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        
        # Mode label
        mode_labels = {
            "original": "📷 Original",
            "edges": "🔍 Edge Detection",
            "gray": "⚫ Grayscale + Blur",
            "hsv_red": "🔴 Color Segmentation (Red)",
            "histogram": "📊 Histogram Equalization"
        }
        cv2.putText(processed, mode_labels.get(analysis_mode, analysis_mode), 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imshow("Video Analysis Tools", processed)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == '1':
            analysis_mode = "original"
        elif key == '2':
            analysis_mode = "edges"
        elif key == '3':
            analysis_mode = "gray"
        elif key == '4':
            analysis_mode = "hsv_red"
        elif key == '5':
            analysis_mode = "histogram"
    
    cap.release()
    cv2.destroyAllWindows()


# ============================================================
# MENU UTAMA
# ============================================================

def main():
    """Menu utama."""
    print("\n" + "📡"*30)
    print("   RTSP STREAMING & VIDEO PROCESSING — Real-Time Monitoring")
    print("📡"*30)
    
    print("\n📋 Pilih Mode:")
    print("   1️⃣  Webcam Streaming + Motion Detection")
    print("   2️⃣  RTSP Streaming (IP Camera)")
    print("   3️⃣  Video Analysis Tools")
    
    try:
        choice = input("\n👉 Pilih mode (1-3): ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\n👋 Sampai jumpa!")
        return
    
    modes = {
        "1": demo_webcam_stream,
        "2": demo_rtsp_stream,
        "3": demo_video_analysis
    }
    
    if choice in modes:
        try:
            modes[choice]()
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("\n⚠️  Pilihan tidak valid. Menjalankan Mode 1 (webcam) sebagai default.")
        demo_webcam_stream()


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
📡 Real-Time Monitoring — Demo 04: Full Pipeline

Pipeline lengkap end-to-end:
Kamera → YOLOv8 Detection → MQTT Publish → Logging → Dashboard Data

Requirements: pip install ultralytics opencv-python paho-mqtt numpy
MQTT Broker: Mosquitto (localhost:1883) atau broker online
"""

import sys
sys.stdout.reconfigure(encoding="utf-8")  # Fix emoji di Windows Git Bash

import cv2
import json
import time
import random
import threading
from datetime import datetime
from collections import deque
from ultralytics import YOLO
import paho.mqtt.client as mqtt

# ============================================================
# KONFIGURASI PIPELINE
# ============================================================

class PipelineConfig:
    """Konfigurasi untuk full pipeline."""
    
    # Camera
    CAMERA_SOURCE = 0           # 0 = webcam, atau string RTSP URL
    FRAME_WIDTH = 640
    FRAME_HEIGHT = 480
    
    # Detection
    MODEL_NAME = "yolov8n.pt"   # YOLOv8 nano (paling cepat)
    CONFIDENCE_THRESHOLD = 0.4
    DETECTION_INTERVAL = 2      # Deteksi setiap N frames (untuk performa)
    
    # MQTT
    MQTT_BROKER = "localhost"
    MQTT_PORT = 1883
    
    # Topics
    TOPIC_DETECTION = "pipeline/camera/detection"
    TOPIC_STATUS = "pipeline/system/status"
    TOPIC_ALERTS = "pipeline/alerts"
    TOPIC_METRICS = "pipeline/metrics/fps"
    
    # Alert thresholds
    ALERT_ON_PERSON = True      # Kirim alert jika ada orang terdeteksi
    MAX_OBJECTS_ALERT = 10      # Alert jika terlalu banyak objek


# ============================================================
# PIPELINE CLASS — Orkestrasi End-to-End
# ============================================================

class RealTimePipeline:
    """
    Pipeline utama yang mengintegrasikan:
    - Video capture (OpenCV)
    - Object detection (YOLOv8)
    - MQTT publishing (paho-mqtt)
    - Performance monitoring
    - Alerting system
    """
    
    def __init__(self, config=PipelineConfig()):
        self.config = config
        self.running = False
        
        # State tracking
        self.frame_count = 0
        self.total_detections = 0
        self.detection_history = deque(maxlen=100)  # Last 100 detections
        self.start_time = None
        
        # Components (initialized in start())
        self.camera = None
        self.model = None
        self.mqtt_client = None
    
    def initialize_camera(self):
        """Setup video capture."""
        source = self.config.CAMERA_SOURCE
        
        if isinstance(source, str) and source.startswith("rtsp"):
            print(f"   📡 Opening RTSP stream: {source[:40]}...")
        else:
            print(f"   📷 Opening camera (index {source})...")
        
        self.camera = cv2.VideoCapture(source)
        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, self.config.FRAME_WIDTH)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, self.config.FRAME_HEIGHT)
        
        if not self.camera.isOpened():
            raise RuntimeError("Gagal membuka kamera! Periksa source dan permissions.")
        
        print(f"   ✅ Camera opened successfully")
    
    def initialize_model(self):
        """Load YOLO model."""
        print(f"   🤖 Loading YOLO model: {self.config.MODEL_NAME}...")
        self.model = YOLO(self.config.MODEL_NAME)
        print("   ✅ Model loaded")
    
    def initialize_mqtt(self):
        """Setup MQTT client."""
        print(f"   🔌 Connecting to MQTT broker: {self.config.MQTT_BROKER}:{self.config.MQTT_PORT}...")
        
        self.mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.AUTO)
        
        try:
            self.mqtt_client.connect(
                self.config.MQTT_BROKER, 
                self.config.MQTT_PORT, 
                60
            )
            self.mqtt_client.loop_start()
            print("   ✅ MQTT connected")
            
            # Publish initial status
            self._publish_status("starting", "Pipeline initializing...")
        except Exception as e:
            print(f"   ⚠️  MQTT connection failed: {e}")
            print("      Pipeline akan berjalan tanpa MQTT (local mode)")
            self.mqtt_client = None
    
    def _publish_status(self, status, message=""):
        """Publish system status ke MQTT."""
        if not self.mqtt_client:
            return
        
        data = {
            "timestamp": datetime.now().isoformat(),
            "status": status,
            "message": message,
            "uptime_seconds": time.time() - self.start_time if self.start_time else 0
        }
        self.mqtt_client.publish(self.config.TOPIC_STATUS, json.dumps(data), qos=1)
    
    def _publish_detection(self, frame_data):
        """Publish detection results ke MQTT."""
        if not self.mqtt_client:
            return
        
        self.mqtt_client.publish(
            self.config.TOPIC_DETECTION, 
            json.dumps(frame_data), 
            qos=1
        )
    
    def _publish_alert(self, alert_type, details):
        """Publish alert ke MQTT."""
        if not self.mqtt_client:
            return
        
        alert = {
            "timestamp": datetime.now().isoformat(),
            "type": alert_type,
            "details": details,
            "frame_number": self.frame_count
        }
        
        self.mqtt_client.publish(self.config.TOPIC_ALERTS, json.dumps(alert), qos=2)
        print(f"   🚨 ALERT: {alert_type} — {details}")
    
    def _publish_metrics(self, fps, detection_time_ms):
        """Publish performance metrics ke MQTT."""
        if not self.mqtt_client:
            return
        
        metrics = {
            "timestamp": datetime.now().isoformat(),
            "fps": round(fps, 1),
            "detection_time_ms": round(detection_time_ms, 2),
            "frame_count": self.frame_count,
            "total_detections": self.total_detections
        }
        self.mqtt_client.publish(self.config.TOPIC_METRICS, json.dumps(metrics), qos=0)
    
    def process_frame(self, frame):
        """
        Proses satu frame: detect → analyze → publish.
        
        Returns:
            processed_frame: Frame dengan bounding boxes
            detection_data: Data deteksi (dict)
        """
        self.frame_count += 1
        
        # Deteksi hanya setiap N frames (untuk performa)
        should_detect = (self.frame_count % self.config.DETECTION_INTERVAL == 0)
        
        detected_objects = []
        detection_time_ms = 0
        
        if should_detect:
            start_det = time.perf_counter()
            
            # YOLO inference
            results = self.model(
                frame, 
                conf=self.config.CONFIDENCE_THRESHOLD, 
                verbose=False
            )
            
            detection_time_ms = (time.perf_counter() - start_det) * 1000
            
            # Parse results
            for result in results:
                names = result.names
                for box in result.boxes:
                    cls_id = int(box.cls[0])
                    conf = float(box.conf[0])
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    
                    obj_data = {
                        "class": names[cls_id],
                        "confidence": round(conf, 3),
                        "bbox": [x1, y1, x2, y2]
                    }
                    detected_objects.append(obj_data)
            
            self.total_detections += len(detected_objects)
            self.detection_history.append({
                "frame": self.frame_count,
                "count": len(detected_objects),
                "time_ms": detection_time_ms
            })
        
        # Draw bounding boxes pada frame
        processed_frame = frame.copy() if not should_detect else frame
        
        for i, obj in enumerate(detected_objects):
            x1, y1, x2, y2 = obj["bbox"]
            
            # Warna berdasarkan class (consistent coloring)
            color_hash = hash(obj["class"]) % 3
            colors = [(0, 255, 0), (0, 165, 255), (255, 0, 255)]
            color = colors[color_hash]
            
            # Bounding box
            cv2.rectangle(processed_frame, (x1, y1), (x2, y2), color, 2)
            
            # Label
            label = f"{obj['class']} {obj['confidence']:.2f}"
            cv2.putText(processed_frame, label, (x1, y1 - 5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, color, 1)
        
        return processed_frame, detected_objects, detection_time_ms
    
    def check_alerts(self, objects):
        """Check conditions untuk mengirim alert."""
        # Alert: orang terdeteksi
        if self.config.ALERT_ON_PERSON:
            people = [o for o in objects if o["class"] == "person"]
            if len(people) > 0 and self.frame_count % 30 == 0:  # Throttle alerts
                self._publish_alert("person_detected", f"{len(people)} person(s)")
        
        # Alert: terlalu banyak objek
        if len(objects) >= self.config.MAX_OBJECTS_ALERT:
            self._publish_alert("crowd_detected", f"{len(objects)} objects")
    
    def draw_overlay(self, frame, fps, detection_time_ms):
        """Gambar overlay info pada frame."""
        h, w = frame.shape[:2]
        
        # Info panel background
        panel_height = 80
        cv2.rectangle(frame, (0, h - panel_height), w, h, (0, 0, 0), -1)
        cv2.rectangle(frame, (0, h - panel_height - 2), w, h, (0, 255, 0), 1)
        
        # FPS indicator
        fps_color = (0, 255, 0) if fps > 20 else (255, 165, 0) if fps > 10 else (255, 0, 0)
        cv2.putText(frame, f"⚡ FPS: {fps:.1f}", (15, h - panel_height + 25),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, fps_color, 2)
        
        # Detection time
        cv2.putText(frame, f"🔍 Inference: {detection_time_ms:.0f}ms", 
                   (15, h - panel_height + 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        
        # Frame count & total detections
        cv2.putText(frame, f"📷 Frames: {self.frame_count} | Detections: {self.total_detections}", 
                   (w // 2, h - panel_height + 25),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        
        # Timestamp
        timestamp = datetime.now().strftime("%H:%M:%S")
        cv2.putText(frame, f"🕐 {timestamp}", 
                   (w - 180, h - panel_height + 25),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        
        # MQTT status
        mqtt_status = "🔌 Connected" if self.mqtt_client else "📡 Local Mode"
        cv2.putText(frame, mqtt_status, 
                   (w - 180, h - panel_height + 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 200, 255), 1)
    
    def run(self):
        """Jalankan pipeline utama."""
        self.start_time = time.time()
        self.running = True
        
        print("\n" + "🚀"*30)
        print("   PIPELINE STARTED — Real-Time Monitoring Active")
        print("🚀"*30)
        print(f"\n   📷 Camera: {'RTSP' if isinstance(self.config.CAMERA_SOURCE, str) else 'Webcam'}")
        print(f"   🤖 Model: {self.config.MODEL_NAME}")
        print(f"   🔌 MQTT: {self.config.MQTT_BROKER}:{self.config.MQTT_PORT}")
        print(f"\n   ⌨️  Controls:")
        print("      'q' — Quit pipeline")
        print("      's' — Save snapshot")
        print("      'p' — Print stats\n")
        
        self._publish_status("running", "Pipeline started successfully")
        
        fps_history = deque(maxlen=30)
        snapshot_count = 0
        
        try:
            while self.running:
                # Capture frame
                ret, frame = self.camera.read()
                if not ret:
                    print("\n   ⚠️  Frame lost! Reconnecting...")
                    self.camera.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    time.sleep(0.5)
                    continue
                
                # Process frame (detect + analyze)
                processed_frame, objects, det_time = self.process_frame(frame)
                
                # Check alerts
                self.check_alerts(objects)
                
                # Calculate FPS
                fps_history.append(1 / max((time.perf_counter() - 
                                           (self.detection_history[-1].get('timestamp', time.perf_counter()) if self.detection_history else time.perf_counter())), 0.001))
                
                # Simple FPS calculation
                current_fps = len(fps_history) / max(time.time() - self.start_time, 0.001) * 30
                
                # Draw overlay
                self.draw_overlay(processed_frame, current_fps, det_time)
                
                # Publish detection data (throttled)
                if self.frame_count % 5 == 0:
                    frame_data = {
                        "frame": self.frame_count,
                        "timestamp": datetime.now().isoformat(),
                        "objects_count": len(objects),
                        "objects": objects[:10],  # Limit untuk payload size
                        "fps": round(current_fps, 1)
                    }
                    self._publish_detection(frame_data)
                
                # Publish metrics (throttled)
                if self.frame_count % 30 == 0:
                    self._publish_metrics(current_fps, det_time)
                
                # Show frame
                cv2.imshow("📡 Real-Time Monitoring Pipeline", processed_frame)
                
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    snapshot_count += 1
                    filename = f"pipeline_snapshot_{snapshot_count}.jpg"
                    cv2.imwrite(filename, processed_frame)
                    print(f"\n   📸 Snapshot saved: {filename}")
                elif key == ord('p'):
                    self._print_stats()
        
        except KeyboardInterrupt:
            print("\n\n   ⚠️  Pipeline stopped by user")
        finally:
            self.cleanup()
    
    def _print_stats(self):
        """Cetak statistik pipeline."""
        uptime = time.time() - self.start_time
        
        print(f"\n   📊 PIPELINE STATS (at frame {self.frame_count})")
        print(f"   ──" * 20)
        print(f"   ⏱️  Uptime:      {uptime:.1f} seconds")
        print(f"   📷 Total frames: {self.frame_count}")
        print(f"   🔍 Detections:   {self.total_detections}")
        
        if self.detection_history:
            avg_time = sum(d.get('time_ms', 0) for d in self.detection_history) / len(self.detection_history)
            max_objects = max(d.get('count', 0) for d in self.detection_history)
            print(f"   ⚡ Avg inference: {avg_time:.1f} ms")
            print(f"   📈 Max objects/frame: {max_objects}")
        print()
    
    def cleanup(self):
        """Cleanup resources."""
        print("\n🧹 Cleaning up...")
        
        self.running = False
        self._publish_status("stopped", "Pipeline shutdown")
        
        if self.camera:
            self.camera.release()
        
        if self.mqtt_client:
            time.sleep(0.5)  # Wait for pending messages
            self.mqtt_client.loop_stop()
            self.mqtt_client.disconnect()
        
        cv2.destroyAllWindows()
        
        uptime = time.time() - self.start_time
        print(f"\n✅ Pipeline selesai!")
        print(f"   ⏱️  Total runtime: {uptime:.1f} seconds")
        print(f"   📷 Frames processed: {self.frame_count}")
        print(f"   🔍 Total detections: {self.total_detections}")


# ============================================================
# MODE SIMULASI — Tanpa Kamera (untuk testing)
# ============================================================

def demo_simulated_pipeline():
    """Pipeline dengan data simulasi (tanpa kamera)."""
    print("\n" + "="*60)
    print("🔄 MODE 1: Simulated Pipeline (No Camera Needed)")
    print("="*60)
    
    config = PipelineConfig()
    pipeline = RealTimePipeline(config)
    
    # Buat simulated frames
    print("\n⚙️  Initializing components...")
    pipeline.initialize_model()
    pipeline.initialize_mqtt()
    
    OBJECT_CLASSES = ["person", "car", "dog", "bicycle", "cat"]
    
    print("\n🔄 Running simulated pipeline for 30 seconds...\n")
    start_time = time.time()
    
    try:
        while time.time() - start_time < 30:
            # Simulate frame processing
            pipeline.frame_count += 1
            
            num_objects = random.randint(0, 5)
            objects = []
            
            for _ in range(num_objects):
                obj_class = random.choice(OBJECT_CLASSES)
                conf = round(random.uniform(0.5, 0.99), 3)
                
                objects.append({
                    "class": obj_class,
                    "confidence": conf,
                    "bbox": [random.randint(0, 400), random.randint(0, 300),
                            random.randint(200, 640), random.randint(100, 480)]
                })
            
            pipeline.total_detections += num_objects
            
            # Publish detection data
            frame_data = {
                "frame": pipeline.frame_count,
                "timestamp": datetime.now().isoformat(),
                "objects_count": num_objects,
                "objects": objects,
                "fps": 30.0
            }
            pipeline._publish_detection(frame_data)
            
            # Check alerts
            pipeline.check_alerts(objects)
            
            # Print progress setiap 10 frames
            if pipeline.frame_count % 10 == 0:
                emojis = {"person": "👤", "car": "🚗", "dog": "🐕", 
                         "cat": "🐈", "bicycle": "🚲"}
                obj_str = ", ".join([f"{emojis.get(o['class'], '?')} {o['class']}" for o in objects])
                print(f"   Frame {pipeline.frame_count}: [{obj_str or 'empty'}]")
            
            time.sleep(0.033)  # ~30 FPS simulation
    
    except KeyboardInterrupt:
        pass
    finally:
        pipeline.cleanup()


# ============================================================
# MODE BENCHMARK — Test Performance
# ============================================================

def demo_benchmark():
    """Benchmark performance pipeline."""
    print("\n" + "="*60)
    print("⚡ MODE 2: Pipeline Benchmark")
    print("="*60)
    
    config = PipelineConfig()
    pipeline = RealTimePipeline(config)
    
    print("\n⚙️  Loading model...")
    pipeline.initialize_model()
    
    # Buat test frames
    test_frames = [
        np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8) 
        for _ in range(10)
    ]
    
    import numpy as np
    
    print("\n🔬 Running benchmark (10 frames)...")
    times = []
    
    for i, frame in enumerate(test_frames):
        start = time.perf_counter()
        processed, objects, det_time = pipeline.process_frame(frame)
        elapsed_ms = (time.perf_counter() - start) * 1000
        
        times.append(elapsed_ms)
        
        obj_summary = ", ".join([o["class"] for o in objects]) or "none"
        print(f"   Frame {i+1:2d}: {elapsed_ms:6.1f} ms | Objects: [{obj_summary}]")
    
    # Summary
    print(f"\n📊 BENCHMARK RESULTS:")
    print(f"   ──" * 20)
    print(f"   ⚡ Average:     {np.mean(times):.2f} ms/frame")
    print(f"   📊 Median:      {np.median(times):.2f} ms/frame")
    print(f"   🔥 Best:        {min(times):.2f} ms ({1/min(times)*1000:.1f} FPS potential)")
    print(f"   ❄️  Worst:       {max(times):.2f} ms")
    print(f"   📈 P95:         {np.percentile(times, 95):.2f} ms")


# ============================================================
# MENU UTAMA
# ============================================================

def main():
    """Menu utama."""
    import numpy as np  # Untuk benchmark mode
    
    print("\n" + "📡"*30)
    print("   FULL PIPELINE — Real-Time Monitoring End-to-End")
    print("📡"*30)
    
    print("\n📋 Pilih Mode:")
    print("   1️⃣  Live Pipeline (Webcam + YOLOv8 + MQTT)")
    print("   2️⃣  Simulated Pipeline (No Camera, Testing Only)")
    print("   3️⃣  Performance Benchmark")
    
    try:
        choice = input("\n👉 Pilih mode (1-3): ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\n👋 Sampai jumpa!")
        return
    
    modes = {
        "1": lambda: _run_live_pipeline(),
        "2": demo_simulated_pipeline,
        "3": demo_benchmark
    }
    
    if choice in modes:
        try:
            modes[choice]()
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("\n⚠️  Pilihan tidak valid. Menjalankan Mode 2 (simulated) sebagai default.")
        demo_simulated_pipeline()


def _run_live_pipeline():
    """Helper untuk live pipeline."""
    config = PipelineConfig()
    
    # Tanya user untuk RTSP URL
    print("\n📷 Camera Source:")
    print("   1. Webcam (default)")
    print("   2. RTSP Stream (IP Camera)")
    
    try:
        cam_choice = input("👉 Pilih (1/2): ").strip()
    except (EOFError, KeyboardInterrupt):
        cam_choice = "1"
    
    if cam_choice == "2":
        try:
            rtsp_url = input("🔗 RTSP URL: ").strip()
            if rtsp_url:
                config.CAMERA_SOURCE = rtsp_url
        except (EOFError, KeyboardInterrupt):
            print("\n⚠️  Menggunakan webcam sebagai default.")
    
    # Initialize dan jalankan pipeline
    pipeline = RealTimePipeline(config)
    pipeline.initialize_camera()
    pipeline.initialize_model()
    pipeline.initialize_mqtt()
    pipeline.run()


if __name__ == "__main__":
    main()

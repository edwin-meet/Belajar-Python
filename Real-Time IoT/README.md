# 📡 Real-Time Monitoring & Automation

## Track 5 — IoT, Deteksi Objek, dan Dashboard Real-Time

Track ini menggabungkan framework inti Python untuk membangun pipeline monitoring real-time: kamera → deteksi objek → dashboard.

---

## 📂 Struktur File

```
Real-Time IoT/
├── README.md                        ← Anda di sini
├── PANDUAN-REAL-TIME-IOT.md         ← Panduan lengkap (13 bab)
│
├── 01_yolov8_detection.py           ← YOLOv8 object detection demo
├── 02_rtsp_streaming.py             ← RTSP streaming + motion detection
├── 03_mqtt_nodered.py               ← MQTT publish/subscribe + Node-RED
└── 04_full_pipeline.py              ← Pipeline lengkap: Camera → AI → Dashboard
```

---

## 🗺️ Topik yang Dicakup

| # | File | Topik | Level |
|---|------|-------|-------|
| 1 | `01_yolov8_detection.py` | YOLOv8 object detection, batch processing, benchmarking | ⭐⭐⭐ Lanjutan |
| 2 | `02_rtsp_streaming.py` | RTSP streaming, motion detection, video analysis tools | ⭐⭐⭐ Lanjutan |
| 3 | `03_mqtt_nodered.py` | MQTT broker, publish/subscribe, Node-RED integration | ⭐⭐ Menengah |
| 4 | `04_full_pipeline.py` | End-to-end pipeline: camera → AI → MQTT → dashboard | ⭐⭐⭐⭐ Expert |

---

## 🚀 Cara Memulai

### 1. Install Dependencies

```bash
pip install ultralytics opencv-python paho-mqtt numpy Pillow
```

### 2. Setup MQTT Broker (Opsional)

Untuk fitur MQTT, Anda perlu broker:

**Windows (Chocolatey):**
```bash
choco install mosquitto
```

**Atau gunakan broker online gratis:**
- `test.mosquitto.org` — tanpa auth, untuk testing
- `broker.hivemq.com` — public broker

### 3. Jalankan Demo

Mulai dari yang paling sederhana:

```bash
# Deteksi objek pada gambar (tidak perlu kamera)
python 01_yolov8_detection.py

# Motion detection dengan webcam
python 02_rtsp_streaming.py

# Test MQTT integration
python 03_mqtt_nodered.py

# Full pipeline (camera + AI + dashboard)
python 04_full_pipeline.py
```

---

## 📖 Panduan Lengkap

Baca [PANDUAN-REAL-TIME-IOT.md](PANDUAN-REAL-TIME-IOT.md) untuk penjelasan detail tentang:

1. **Arsitektur Pipeline** — Bagaimana semua komponen terhubung
2. **PyTorch + YOLOv8** — Object detection dari dasar hingga custom training
3. **OpenCV Streaming** — RTSP, webcam, frame processing
4. **aiortc WebRTC** — Stream video ke browser dengan latensi rendah
5. **MQTT & Node-RED** — IoT messaging dan dashboard visual
6. **Grafana + InfluxDB** — Time-series monitoring
7. **WebSocket** — Real-time web push notifications
8. **ONNX Runtime & TensorRT** — Optimasi untuk edge deployment
9. **Edge Deployment** — Deploy ke Jetson/Raspberry Pi

---

## 🔗 Stack Teknologi

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  INPUT      │ ---> │  PROCESSING  │ ---> │   OUTPUT    │
│             │     │              │     │             │
│ • RTSP Cam  │     │ • YOLOv8     │     │ • MQTT     │
│ • USB Cam   │     │ • OpenCV     │     │ • Node-RED │
│ • Sensor IoT│     │ • PyTorch    │     │ • Grafana  │
└─────────────┘     └──────────────┘     └─────────────┘
```

| Komponen | Library | Fungsi |
|----------|---------|--------|
| Object Detection | YOLOv8 + PyTorch | Deteksi objek real-time |
| Video Capture | OpenCV | RTSP, webcam, frame processing |
| MQTT Messaging | paho-mqtt | Kirim data ke dashboard |
| Dashboard | Node-RED | Visualisasi real-time |
| Monitoring | Grafana + InfluxDB | Time-series analytics |
| Web Streaming | aiortc (WebRTC) | Stream ke browser |
| Optimization | ONNX Runtime, TensorRT | Edge deployment |

---

## 💡 Tips

- **Mulai dari Mode 1** di setiap file — tidak memerlukan hardware khusus
- **Gunakan webcam** dulu sebelum RTSP camera untuk testing
- **MQTT broker** bisa di-skip jika tidak tersedia (pipeline akan berjalan dalam local mode)
- **GPU acceleration** otomatis jika CUDA terdeteksi

---

> 📚 **Prasyarat:** Selesaikan track [Basic Python](../Basic%20Python/README.md), [Data Analysis](../Data%20Analysis/README.md), dan [AI ML](../AI%20ML/README.md) terlebih dahulu.

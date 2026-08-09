# 📡 Real-Time Monitoring & Automation — Panduan Lengkap

## Ekosistem Python untuk IoT, Deteksi Objek, dan Dashboard Real-Time

---

# 🗺️ Daftar Isi

1. [Pengenalan](#1-pengenalan)
2. [Arsitektur Pipeline](#2-arsitektur-pipeline)
3. [PyTorch + YOLOv8 — Deteksi Objek](#3-pytorch--yolov8--deteksi-objek)
4. [OpenCV — Computer Vision & Video Streaming](#4-opencv--computer-vision--video-streaming)
5. [aiortc — WebRTC Streaming ke Browser](#5-aiortc--webrtc-streaming-ke-browser)
6. [paho-mqtt — Integrasi IoT & Node-RED](#6-paho-mqtt--integrasi-iot--node-red)
7. [Node-RED Dashboard](#7-node-red-dashboard)
8. [Grafana + InfluxDB — Monitoring](#8-grafana--influxdb--monitoring)
9. [WebSocket — Real-Time Web Push](#9-websocket--real-time-web-push)
10. [ONNX Runtime & TensorRT — Edge Optimization](#10-onnx-runtime--tensorrt--edge-optimization)
11. [Edge Deployment (Jetson/Raspberry Pi)](#11-edge-deployment-jetsonraspberry-pi)
12. [Pipeline Lengkap: Kamera → Deteksi → Dashboard](#12-pipeline-lengkap-kamera--deteksi--dashboard)
13. [Tools Tambahan yang Relevan](#13-tools-tambahan-yang-relevan)

---

## 1. Pengenalan

### Apa itu Real-Time Monitoring & Automation?

Real-time monitoring adalah sistem yang **mengambil data secara terus-menerus** dari sensor/kamera, **memprosesnya secara instan**, dan **menampilkan hasil atau mengambil tindakan otomatis**.

Contoh nyata:
- 📹 Kamera CCTV → Deteksi orang → Kirim alert ke HP via MQTT
- 🏭 Sensor suhu pabrik → Prediksi kerusakan mesin → Otomatis matikan motor
- 🚗 Dashcam mobil → Deteksi pejalan kaki → Rem otomatis (autonomous driving)
- 🌡️ Smart home → Suhu naik → AC nyala otomatis via Node-RED

### Stack Teknologi yang Akan Dipelajari

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  INPUT      │────▶│  PROCESSING  │────▶│   OUTPUT    │
│             │     │              │     │             │
│ • RTSP Cam  │     │ • YOLOv8     │     │ • MQTT     │
│ • USB Cam   │     │ • OpenCV     │     │ • Node-RED │
│ • Sensor IoT│     │ • PyTorch    │     │ • Grafana  │
│ • WebSocket │     │ • ONNX RT    │     │ • WebRTC   │
└─────────────┘     └──────────────┘     └─────────────┘
```

### Instalasi Dependencies

```bash
# Core packages
pip install torch torchvision ultralytics opencv-python paho-mqtt

# Streaming & communication
pip install aiortc websockets

# Dashboard & monitoring (opsional)
pip influxdb3 python[  # InfluxDB client for Grafana]

# ONNX optimization
pip install onnxruntime onnx

# Utility
pip install Pillow numpy pandas
```

---

## 2. Arsitektur Pipeline

### Pipeline End-to-End

```
┌──────────────┐    RTSP/USB     ┌───────────────┐    Frame      ┌───────────────┐
│   KAMERA     │ ──────────────▶ │   CAPTURE &   │ ────────────▶ │   DETEKSI     │
│  Hikvision/  │                 │   PREPROCESS  │               │   YOLOv8      │
│  IP Camera   │                 │   OpenCV      │               │   PyTorch/GPU │
└──────────────┘                 └───────────────┘               └───────┬───────┘
                                                                        │
                    ┌───────────────────────────────────────────────────┤
                    │                                                   │
                    ▼                                                   ▼
            ┌───────────────┐                                 ┌───────────────┐
            │   MQTT PUBLISH│                                 │  WEBRTC       │
            │   (paho-mqtt) │                                 │  Streaming    │
            │               │                                 │  (aiortc)     │
            └───────┬───────┘                                 └───────────────┘
                    │                                                   │
                    ▼                                                   ▼
            ┌───────────────┐                                 ┌───────────────┐
            │   NODE-RED    │                                 │   BROWSER     │
            │  Dashboard    │                                 │  Live View    │
            └───────┬───────┘                                 └───────────────┘
                    │
                    ▼
            ┌───────────────┐
            │  GRAFANA/     │
            │  INFLUXDB     │
            │  Time-Series  │
            └───────────────┘
```

### Komponen Utama

| Komponen | Library | Fungsi | Port Default |
|----------|---------|--------|-------------|
| RTSP Capture | OpenCV | Ambil frame dari kamera IP | 554 (RTSP) |
| Object Detection | YOLOv8 + PyTorch | Deteksi objek di setiap frame | — |
| MQTT Broker | Mosquitto/paho-mqtt | Kirim data ke dashboard | 1883 |
| Node-RED Dashboard | Node-RED | Visualisasi real-time | 1880 |
| WebRTC Streaming | aiortc | Stream video ke browser | 4000+ (UDP) |
| Grafana Monitoring | Grafana + InfluxDB | Grafik & alerting | 3000 / 8086 |

---

## 3. PyTorch + YOLOv8 — Deteksi Objek

### Apa itu YOLO?

**YOLO (You Only Look Once)** adalah algoritma object detection tercepat dan paling populer untuk real-time applications.

#### Versi YOLO yang Tersedia

| Versi | Tahun | Kecepatan | Akurasi mAP | Notes |
|-------|-------|-----------|-------------|-------|
| YOLOv5 | 2020 | ⚡⚡⚡ | 50.0 | Stabil, banyak tutorial |
| YOLOv8 | 2023 | ⚡⚡⚡⚡ | 53.6 | Default saat ini |
| YOLOv10 | 2024 | ⚡⚡⚡⚡⚡ | 54.0 | Terbaru, parameter-free NMS |
| YOLO11 | 2024 | ⚡⚡⚡⚡⚡ | 54.3 | Paling baru dari Ultralytics |

### Instalasi YOLOv8

```bash
pip install ultralytics
# Model akan di-download otomatis saat pertama kali digunakan
```

### Cara Kerja YOLOv8

```
Input Image (640x640) 
    │
    ▼
┌─────────────┐
│  Backbone   │ ← Ekstraksi fitur (CSPDarknet)
│  (Feature   │
│  Extractor) │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Neck      │ ← PAN-FPN (feature pyramid)
│  (FPN + PAN)│
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Head       │ ← Prediksi: bounding box + class
│  (Detect)   │
└──────┬──────┘
       │
       ▼
Output: [x, y, w, h, confidence, class_id]
```

### Model Sizes & Performance

| Model | Parameters | FLOPs | mAP COCO | Speed CPU | Speed GPU |
|-------|-----------|-------|----------|-----------|-----------|
| YOLOv8n | 3.2M | 8.7G | 37.3 | 1.9 ms | 0.6 ms |
| YOLOv8s | 11.2M | 28.6G | 44.9 | 4.5 ms | 1.1 ms |
| YOLOv8m | 25.9M | 78.9G | 50.2 | 8.2 ms | 2.2 ms |
| YOLOv8l | 43.7M | 165.2G | 52.9 | 14.5 ms | 3.8 ms |
| YOLOv8x | 68.3M | 257.8G | 53.9 | 21.0 ms | 5.5 ms |

> 💡 **Rekomendasi:** Gunakan `yolov8n` untuk real-time, `yolov8s` untuk balance speed/accuracy.

### Contoh Kode: Deteksi pada Gambar

```python
from ultralytics import YOLO

# Load model (otomatis download jika belum ada)
model = YOLO("yolov8n.pt")  # nano, small, medium, large, xlarge

# Prediksi pada gambar
results = model.predict("gambar.jpg", conf=0.5, iou=0.45)

# Tampilkan hasil dengan bounding box
results[0].show()

# Atau simpan hasil
results[0].save("output.jpg")

# Akses detail deteksi
for r in results:
    for box in r.boxes:
        cls_id = int(box.cls[0])       # Class ID
        conf   = float(box.conf[0])    # Confidence score
        xyxy   = box.xyxy[0].tolist()  # Bounding box [x1,y1,x2,y2]
        print(f"Class: {r.names[cls_id]}, Conf: {conf:.2f}, Box: {xyxy}")
```

### Contoh Kode: Deteksi pada Webcam

```python
import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)  # Webcam

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    results = model.predict(frame, conf=0.5, verbose=False)
    
    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls_id = int(box.cls[0])
            label = f"{r.names[cls_id]} {box.conf[0]:.2f}"
            
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, label, (x1, y1-5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    
    cv2.imshow("YOLOv8 Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

### Parameter Penting YOLOv8

| Parameter | Default | Keterangan |
|-----------|---------|------------|
| `conf` | 0.25 | Threshold confidence (0-1) |
| `iou` | 0.70 | IoU threshold untuk NMS |
| `imgsz` | 640 | Ukuran input image |
| `device` | auto | CPU/GPU device |
| `half` | False | FP16 precision (GPU only) |
| `verbose` | True | Print detail results |

### Custom Training YOLOv8

```python
# Latih model dengan data sendiri
model = YOLO("yolov8n.pt")  # Start dari pretrained weights

results = model.train(
    data="coco128.yaml",     # Dataset config file
    epochs=100,              # Jumlah epoch
    imgsz=640,               # Image size
    batch=16,                # Batch size (sesuaikan VRAM)
    device=0,                # GPU device 0
    patience=50,             # Early stopping
    project="my_training",   # Output folder
    name="exp1"              # Experiment name
)

# Validasi model
metrics = model.val(data="coco128.yaml")

# Export ke ONNX (untuk deployment)
model.export(format="onnx", dynamic=True, imgsz=640)
```

---

## 4. OpenCV — Computer Vision & Video Streaming

### OpenCV untuk Real-Time Monitoring

OpenCV adalah library computer vision paling populer di dunia. Untuk real-time monitoring, kita fokus pada:

1. **Video Capture** (USB camera, RTSP stream, file)
2. **Frame Processing** (filter, resize, color conversion)
3. **Object Tracking** (KCF, CSRT, MOSSE trackers)
4. **Image Enhancement** (brightness, contrast, denoise)

### Video Capture dari Berbagai Sumber

```python
import cv2

# 1. USB Webcam
cap = cv2.VideoCapture(0)

# 2. RTSP Stream (IP Camera / Hikvision)
rtsp_url = "rtsp://admin:password@192.168.1.100/Streaming/channels/101"
cap = cv2.VideoCapture(rtsp_url)

# 3. Video File
cap = cv2.VideoCapture("recording.mp4")

# 4. HTTP MJPEG Stream
http_url = "http://192.168.1.100/video"
cap = cv2.VideoCapture(http_url)

# Set properties (opsional, tergantung kamera)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
cap.set(cv2.CAP_PROP_FPS, 30)
```

### RTSP Protocol — Detail

**RTSP (Real Time Streaming Protocol)** adalah protokol untuk streaming video/audio dari IP camera.

#### Format URL RTSP Umum

| Brand | Format URL | Port Default |
|-------|-----------|-------------|
| Hikvision | `rtsp://user:pass@IP/Streaming/channels/X01` | 554 |
| Dahua | `rtsp://user:pass@IP/cam/realmonitor?channel=X&subtype=Y` | 554 |
| Axis | `rtsp://user:pass@IP/axis-media/media.amp` | 554 |
| ONVIF Generic | `rtsp://user:pass@IP/onvif1` | 554 |

- **X01** = channel utama (high quality)
- **X02** = sub-channel (low quality, untuk preview)

### Frame Processing Pipeline

```python
import cv2
import numpy as np

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # 1. Resize untuk performa
    frame = cv2.resize(frame, (640, 480))
    
    # 2. Convert ke HSV untuk color detection
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # 3. Thresholding (deteksi warna merah misalnya)
    lower_red = np.array([0, 100, 100])
    upper_red = np.array([15, 255, 255])
    mask = cv2.inRange(hsv, lower_red, upper_red)
    
    # 4. Morphological operations (remove noise)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    
    # 5. Find contours
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # 6. Draw results
    for contour in contours:
        if cv2.contourArea(contour) > 1000:  # Filter kecil
            x, y, w, h = cv2.boundingRect(contour)
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    
    cv2.imshow("Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
```

### Object Tracking (Multi-Object Tracker)

```python
# OpenCV 5.0+ menggunakan MultiTrackerZOO
tracker = cv2.MultiTrackerZOO.create("csrtd")  # atau "kcf", "mosse"

# Initialize dengan bounding box dari YOLO detection
success, boxes = tracker.update(frame)
for box in boxes:
    x, y, w, h = map(int, (box[0], box[1], box[2], box[3]))
    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
```

### Performance Tips untuk Real-Time

| Teknik | Dampak FPS | Keterangan |
|--------|-----------|------------|
| Resize frame ke 640x480 | +30-50% | Lebih kecil = lebih cepat |
| Skip frames (proses setiap 2/3 frame) | +50-100% | Trade-off: miss detection |
| Gunakan GPU inference | +200-500% | PyTorch CUDA / TensorRT |
| ONNX Runtime | +30-60% | Lebih ringan dari PyTorch |
| Half precision (FP16) | +20-40% | GPU only, sedikit loss accuracy |

---

## 5. aiortc — WebRTC Streaming ke Browser

### Apa itu WebRTC?

**WebRTC (Web Real-Time Communication)** memungkinkan streaming video langsung ke browser tanpa plugin, dengan latensi sangat rendah (<100ms).

### Perbandingan Metode Streaming

| Metode | Latency | Bandwidth | Kompleksitas | Browser Support |
|--------|---------|-----------|-------------|-----------------|
| MJPEG HTTP | 200-500ms | Tinggi | Mudah | Semua |
| WebSocket + JPEG | 100-300ms | Sedang | Menengah | Modern |
| WebRTC (aiortc) | <100ms | Rendah | Sulit | Modern |
| RTSP → Web | 500-1000ms | Rendah | Mudah* | Semua* |

*\*perlu browser extension atau transcoder*

### Instalasi aiortc

```bash
pip install aiortc
```

### Cara Kerja aiortc

```
┌─────────────┐    Python      ┌──────────────┐    WebRTC     ┌─────────────┐
│  OpenCV     │ ─── frame ───▶ │  aiortc      │ ───────────▶ │   Browser   │
│  Capture    │                │  Transform   │              │   (HTML5)   │
└─────────────┘                └──────────────┘               └─────────────┘
```

### Contoh: Stream Webcam ke Browser

```python
import asyncio
import cv2
from aiortc import RTCPeerConnection, RTCSessionDescription, VideoStreamTrack
from av import VideoFrame
from PIL import Image
import numpy as np

pcs = set()  # Set of PeerConnections

class CameraVideoTrack(VideoStreamTrack):
    def __init__(self, camera_index=0):
        super().__init__()
        self.camera = cv2.VideoCapture(camera_index)
    
    async def recv(self):
        pts, time_base = await self.next_timestamp()
        ret, frame = self.camera.read()
        if not ret:
            raise EOFError()
        
        # Convert BGR → RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Create VideoFrame from numpy array
        pil_image = Image.fromarray(frame_rgb)
        av_frame = VideoFrame.from_image(pil_image)
        av_frame.pts = pts
        av_frame.time_base = time_base
        return av_frame

async def main():
    peer_connection = RTCPeerConnection()
    pcs.add(peer_connection)
    
    video_track = CameraVideoTrack(0)  # Webcam index 0
    peer_connection.addTrack(video_track)
    
    # Create offer
    offer = await peer_connection.createOffer()
    await peer_connection.setLocalDescription(offer)
    
    print(f"SDP Offer: {peer_connection.localDescription.sdp}")

if __name__ == "__main__":
    asyncio.run(main())
```

### RTSP → WebRTC Transcoding

Untuk kamera IP (Hikvision, dll), kita bisa transcode RTSP ke WebRTC:

```python
# Buka RTSP stream dengan OpenCV
cap = cv2.VideoCapture("rtsp://admin:pass@192.168.1.100/Streaming/channels/101")

# Buat VideoTrack dari RTSP
class RtspVideoTrack(VideoStreamTrack):
    def __init__(self, rtsp_url):
        super().__init__()
        self.cap = cv2.VideoCapture(rtsp_url)
    
    async def recv(self):
        pts, time_base = await self.next_timestamp()
        ret, frame = self.cap.read()
        if not ret:
            # Reconnect jika stream putus
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ret, frame = self.cap.read()
        
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        av_frame = VideoFrame.from_image(Image.fromarray(frame_rgb))
        av_frame.pts = pts
        av_frame.time_base = time_base
        return av_frame
```

---

## 6. paho-mqtt — Integrasi IoT & Node-RED

### Apa itu MQTT?

**MQTT (Message Queuing Telemetry Transport)** adalah protokol messaging ringan untuk IoT, menggunakan pola **publish-subscribe**.

#### Arsitektur MQTT

```
┌──────────┐     Publish      ┌─────────────┐     Subscribe    ┌──────────┐
│  PUBLISHER│ ──────────────▶ │   BROKER    │ ──────────────▶ │ SUBSCRIBER│
│           │                 │             │                 │           │
│ Python    │    "deteksi/orang"│ Mosquitto │    "deteksi/#"  │ Node-RED  │
│ Script    │                 │ (localhost) │                 │ Dashboard │
└──────────┘                  └─────────────┘                 └──────────┘
```

### Instalasi MQTT Broker & Client

```bash
# Install Mosquitto broker (Windows via Chocolatey atau WSL)
choco install mosquitto
# Atau gunakan broker online: test.mosquitto.org, hivemq.com

# Install Python client
pip install paho-mqtt
```

### Topic Structure (Best Practice)

```
home/
├── floor1/
│   ├── camera1/
│   │   ├── detection      → {"class": "person", "count": 3}
│   │   └── status         → "online" / "offline"
│   └── sensor/
│       ├── temperature    → 25.5
│       └── humidity       → 60.2
├── floor2/
│   └── ...
```

### Contoh: Publish Data Deteksi ke MQTT

```python
import paho.mqtt.client as mqtt
import json

# Setup client
client = mqtt.Client(mqtt.CallbackAPIVersion.AUTO)
client.connect("localhost", 1883, 60)

# Data deteksi dari YOLO
detection_data = {
    "timestamp": "2024-01-15T10:30:00",
    "camera": "cam_lobby",
    "objects": [
        {"class": "person", "confidence": 0.95, "bbox": [100, 50, 200, 300]},
        {"class": "car", "confidence": 0.87, "bbox": [300, 150, 500, 400]}
    ],
    "total_count": 2
}

# Publish ke topic
client.publish(
    "home/floor1/camera1/detection",
    payload=json.dumps(detection_data),
    qos=1  # QoS 1: at-least-once delivery
)

print("Data published!")
client.disconnect()
```

### Contoh: Subscribe & Proses Data

```python
import json

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    print(f"Topic: {msg.topic}")
    print(f"Objects detected: {data['total_count']}")
    
    for obj in data["objects"]:
        if obj["class"] == "person" and obj["confidence"] > 0.8:
            print(f"  👤 Person detected! Confidence: {obj['confidence']:.2f}")

client = mqtt.Client(mqtt.CallbackAPIVersion.AUTO)
client.on_message = on_message
client.connect("localhost", 1883, 60)
client.subscribe("home/floor1/camera1/detection")
client.loop_forever()
```

### QoS Levels (Quality of Service)

| Level | Guarantee | Use Case |
|-------|-----------|----------|
| 0 | At most once | Sensor data, bisa miss |
| 1 | At least once | Alert, detection events |
| 2 | Exactly once | Critical commands, billing |

---

## 7. Node-RED Dashboard

### Apa itu Node-RED?

**Node-RED** adalah tool visual programming dari IBM untuk wiring IoT devices, APIs, dan online services.

### Instalasi

```bash
# Via npm (install Node.js dulu)
npm install -g node-red
node-red
# Buka http://localhost:1880
```

### Flow Contoh: MQTT Detection → Dashboard

```json
[
  {
    "id": "mqtt-in",
    "type": "mqtt in",
    "z": "flow",
    "name": "Camera Detection",
    "topic": "home/floor1/camera1/detection",
    "qos": "1",
    "broker": "localhost"
  },
  {
    "id": "function-process",
    "type": "function",
    "z": "flow",
    "name": "Process Detection",
    "func": "\nconst data = msg.payload;\nmsg.payload = {\n  topic: \"payload\",\n  payload: {\n    count: data.total_count,\n    objects: data.objects.map(o => o.class).join(', '),\n    timestamp: new Date().toLocaleTimeString()\n  }\n};\nreturn msg;"
  },
  {
    "id": "dashboard-gauge",
    "type": "ui_gauge",
    "z": "flow",
    "name": "Object Count",
    "group": "dashboard-group",
    "format": "{{payload.count}}",
    "min": 0,
    "max": 10
  },
  {
    "id": "dashboard-text",
    "type": "ui_text",
    "z": "flow",
    "name": "Detection Info",
    "group": "dashboard-group",
    "format": "{{payload.objects}}\n{{payload.timestamp}}"
  }
]
```

### Dashboard Widgets yang Sering Digunakan

| Widget | Fungsi | Contoh Penggunaan |
|--------|--------|-------------------|
| `ui_gauge` | Gauge meter | Jumlah objek terdeteksi |
| `ui_chart` | Line/bar chart | Tren deteksi per jam |
| `ui_text` | Teks dinamis | Status kamera, timestamp |
| `ui_switch` | Toggle switch | Nyala/mati lampu |
| `ui_table` | Tabel data | Log deteksi historis |
| `ui_image` | Gambar | Frame terakhir dari kamera |

### Alerting di Node-RED

```javascript
// Function node untuk alert
const data = msg.payload;
if (data.total_count > 5) {
    return [{
        payload: "⚠️ Terlalu banyak orang! Count: " + data.total_count,
        topic: "home/alerts"
    }];
}
return msg;
```

---

## 8. Grafana + InfluxDB — Monitoring

### Arsitektur Monitoring Stack

```
Python Script ──MQTT──▶ Node-RED ──HTTP──▶ InfluxDB (Time-Series DB)
                                                      │
                                               Grafana ◀────────┘
                                              (Visualization)
```

### Instalasi via Docker

```bash
# InfluxDB 3.0
docker run -p 8086:8086 \
  -v influxdb-data:/var/lib/influxdb3 \
  influxdb/influxdb3-core:latest serve --memory

# Grafana
docker run -p 3000:3000 \
  -v grafana-data:/var/lib/grafana \
  grafana/grafana-oss
```

### Python → InfluxDB (Write Data)

```python
import json
import urllib.request

# Write detection data ke InfluxDB
data = {
    "measurement": "detections",
    "tags": {"camera": "cam_lobby", "floor": "1"},
    "fields": {
        "person_count": 3,
        "car_count": 2,
        "total_fps": 28.5
    }
}

# POST ke InfluxDB API
url = "http://localhost:8086/api/v2/write?bucket=monitoring"
req = urllib.request.Request(url, data=json.dumps(data).encode())
urllib.request.urlopen(req)
```

### Grafana Dashboard Panels

| Panel Type | Use Case | Example Metric |
|------------|----------|----------------|
| Time Series | Tren deteksi per waktu | `person_count` over 24h |
| Gauge | Status real-time | Current FPS, object count |
| Stat | Angka besar | Total detections today |
| Heatmap | Pola aktivitas | Jam sibuk vs sepi |
| Table | Detail log | Semua event terakhir |

---

## 9. WebSocket — Real-Time Web Push

### WebSocket vs HTTP Polling

| Aspek | HTTP Polling | WebSocket |
|-------|-------------|-----------|
| Latency | 100-500ms (tergantung interval) | <20ms |
| Bandwidth | Tinggi (request header berulang) | Rendah (connection tetap) |
| Kompleksitas | Mudah | Menengah |
| Browser Support | Semua | Modern browsers |

### Contoh: WebSocket Server dengan FastAPI

```python
from fastapi import FastAPI, WebSocket
import asyncio

app = FastAPI()

active_connections = []

@app.websocket("/ws/detection")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_connections.append(websocket)
    
    try:
        while True:
            # Kirim data deteksi ke semua connected clients
            detection_data = {
                "type": "detection",
                "objects": ["person", "car"],
                "count": 2,
                "fps": 30
            }
            await websocket.send_json(detection_data)
            await asyncio.sleep(1/30)  # 30 FPS
    except Exception:
        active_connections.remove(websocket)

# Jalankan: uvicorn main:app --host 0.0.0.0 --port 8000
```

### Client HTML (WebSocket Consumer)

```html
<!DOCTYPE html>
<html>
<body>
    <h1>Detection Dashboard</h1>
    <div id="count">0 objects</div>
    <div id="objects"></div>
    
    <script>
        const ws = new WebSocket("ws://localhost:8000/ws/detection");
        ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            document.getElementById('count').textContent = 
                `${data.count} objects detected`;
            document.getElementById('objects').textContent = 
                `Objects: ${data.objects.join(', ')}`;
        };
    </script>
</body>
</html>
```

---

## 10. ONNX Runtime & TensorRT — Edge Optimization

### Mengapa Optimasi?

| Format | Speed (ms/frame) | Memory | Portability |
|--------|-----------------|--------|-------------|
| PyTorch (.pt) | ~5 ms | Tinggi | Python only |
| ONNX (.onnx) | ~3 ms | Sedang | Cross-platform |
| TensorRT (.engine) | ~1.5 ms | Rendah | NVIDIA GPU only |

### Export YOLOv8 ke ONNX

```python
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

# Export ke berbagai format
model.export(format="onnx", dynamic=True, imgsz=640)       # → yolov8n.onnx
model.export(format="engine", half=True, imgsz=640)        # → yolov8n.engine (TensorRT)
model.export(format="openvino")                             # → untuk Intel CPU
model.export(format="coreml")                              # → untuk Apple Silicon
```

### Inference dengan ONNX Runtime

```python
import onnxruntime as ort
import numpy as np
import cv2

# Load model ONNX
session = ort.InferenceSession("yolov8n.onnx")
input_name = session.get_inputs()[0].name
output_name = session.get_outputs()[0].name

# Preprocess image
img = cv2.imread("test.jpg")
img_resized = cv2.resize(img, (640, 640))
img_normalized = img_resized.astype(np.float32) / 255.0
input_tensor = np.expand_dims(img_normalized.transpose(2, 0, 1), axis=0)

# Inference
results = session.run([output_name], {input_name: input_tensor})[0]

print(f"Detected {len(results)} objects")
```

### Benchmarking Performance

```python
import time
import torch

model = YOLO("yolov8n.pt")
img = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)

# Warmup
for _ in range(10):
    model(img, verbose=False)

# Benchmark
times = []
for _ in range(100):
    start = time.perf_counter()
    model(img, verbose=False)
    times.append(time.perf_counter() - start)

print(f"Average: {np.mean(times)*1000:.2f} ms")
print(f"Median:  {np.median(times)*1000:.2f} ms")
print(f"P95:     {np.percentile(times, 95)*1000:.2f} ms")
```

---

## 11. Edge Deployment (Jetson/Raspberry Pi)

### Deployment Target Comparison

| Device | GPU/CPU | RAM | Power | Use Case |
|--------|---------|-----|-------|----------|
| Jetson Orin Nano | 30 TOPS AI | 8GB | 6-15W | Edge AI, YOLO real-time |
| Jetson Orin NX | 40 TOPS AI | 16GB | 12-25W | Multi-camera detection |
| Raspberry Pi 5 | Cortex-A76 x4 | 4-8GB | 3-6W | Sensor aggregation, MQTT relay |
| NVIDIA RTX 5090 (Anda!) | 143 TOPS AI | 16GB GDDR7 | 160W | Training + multi-stream inference |

### Optimasi untuk Edge

```python
# 1. Gunakan model kecil
model = YOLO("yolov8n.pt")  # Nano: 3.2M params, sangat cepat

# 2. FP16 precision (hemat memory & lebih cepat)
model = YOLO("yolov8n.pt").to("cuda").half()

# 3. TensorRT untuk NVIDIA GPU/Jetson
model.export(format="engine", half=True, workspace=4)

# 4. Batch processing (proses beberapa frame sekaligus)
results = model([frame1, frame2, frame3], batch=16)

# 5. Skip frames (deteksi setiap N frame)
if frame_count % 2 == 0:
    results = model(frame)
```

### Cross-Compile untuk Jetson

```bash
# Di PC desktop Anda (RTX 5090)
model = YOLO("yolov8n.pt")
model.export(format="engine", half=True, imgsz=640, workspace=8)

# Copy .engine file ke Jetson
# scp yolov8n.engine jetson@192.168.1.50:/home/jetson/

# Di Jetson, gunakan ONNX Runtime dengan TensorRT backend
import onnxruntime as ort
providers = [("TensorrtExecutionProvider", {"trt_engine_file": ""}), 
             "CUDAExecutionProvider", "CPUExecutionProvider"]
session = ort.InferenceSession("yolov8n.onnx", providers=providers)
```

---

## 12. Pipeline Lengkap: Kamera → Deteksi → Dashboard

### Arsitektur End-to-End

```python
"""
Pipeline Real-Time Monitoring:
Kamera RTSP → YOLOv8 Detection → MQTT Publish → Node-RED/Grafana Dashboard
"""
import cv2
import json
import time
from ultralytics import YOLO
import paho.mqtt.client as mqtt

# === KONFIGURASI ===
RTSP_URL = "rtsp://admin:password@192.168.1.100/Streaming/channels/101"
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
DETECTION_TOPIC = "home/floor1/camera1/detection"
ALERT_TOPIC = "home/alerts"

# === INISIALISASI ===
model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(RTSP_URL)
mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.AUTO)
mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)

fps_counter = 0
start_time = time.time()

# === MAIN LOOP ===
while True:
    ret, frame = cap.read()
    if not ret:
        print("⚠️ Stream terputus, reconnecting...")
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue
    
    # Deteksi objek
    results = model(frame, conf=0.5, verbose=False)
    
    # Proses hasil deteksi
    detected_objects = []
    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            obj_info = {
                "class": r.names[cls_id],
                "confidence": round(float(box.conf[0]), 2),
                "bbox": [round(x, 1) for x in box.xyxy[0].tolist()]
            }
            detected_objects.append(obj_info)
    
    # Hitung FPS
    fps_counter += 1
    elapsed = time.time() - start_time
    if elapsed >= 1.0:
        fps = fps_counter / elapsed
        print(f"📊 FPS: {fps:.1f} | Objects: {len(detected_objects)}")
        fps_counter = 0
        start_time = time.time()
    
    # Publish ke MQTT
    mqtt_payload = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "camera": "cam_lobby",
        "fps": round(fps, 1),
        "objects": detected_objects,
        "total_count": len(detected_objects)
    }
    
    mqtt_client.publish(DETECTION_TOPIC, json.dumps(mqtt_payload), qos=1)
    
    # Alert jika ada orang terdeteksi
    people = [o for o in detected_objects if o["class"] == "person"]
    if len(people) > 0:
        alert = {
            "type": "person_detected",
            "count": len(people),
            "timestamp": time.strftime("%H:%M:%S")
        }
        mqtt_client.publish(ALERT_TOPIC, json.dumps(alert), qos=1)
    
    # Draw bounding boxes (untuk preview lokal)
    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            label = f"{r.names[int(box.cls[0])]} {box.conf[0]:.2f}"
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, label, (x1, y1-5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    
    # Tampilkan frame
    cv2.imshow("Real-Time Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
mqtt_client.disconnect()
```

### Flow Node-RED yang Sesuai

```json
[
  {
    "id": "flow-detection",
    "type": "flow",
    "nodes": [
      {"name": "MQTT In - Detection", "topic": "home/floor1/camera1/detection"},
      {"name": "Parse JSON", "func": "msg.payload = JSON.parse(msg.payload); return msg;"},
      {"name": "Gauge - Object Count", "type": "ui_gauge", "min": 0, "max": 20},
      {"name": "Chart - FPS Trend", "type": "ui_chart"},
      {"name": "Table - Detection Log", "type": "ui_table"}
    ]
  },
  {
    "id": "flow-alerts",
    "nodes": [
      {"name": "MQTT In - Alerts", "topic": "home/alerts"},
      {"name": "Check Person", "func": "if (msg.payload.type === 'person_detected') return msg;"} ,
      {"name": "Notification", "type": "ui_notification"},
      {"name": "Send WhatsApp/Telegram", "type": "whatsapp/telegram webhook"}
    ]
  }
]
```

---

## 13. Tools Tambahan yang Relevan

### 🔄 Message Queue & Streaming

| Tool | Kegunaan | Alternatif |
|------|----------|------------|
| **Apache Kafka** | High-throughput event streaming | NATS, RabbitMQ |
| **NATS** | Lightweight messaging (lebih cepat dari MQTT) | MQTT, Redis Pub/Sub |
| **Redis Streams** | Cache + message queue hybrid | InfluxDB, TimescaleDB |

### 📸 Computer Vision Modern

| Library | Kegunaan | Notes |
|---------|----------|-------|
| **SAM 2 (Segment Anything)** | Segmentation objek apapun | Meta AI, state-of-the-art |
| **Grounding DINO** | Open-vocabulary detection | Deteksi tanpa training ulang |
| **Roboflow** | Annotate & export dataset | Gratis untuk project kecil |
| **Label Studio** | Data annotation tool | Open-source, web-based |

### 🤖 AI/ML Framework 2024-2025

| Framework | Fokus | Status |
|-----------|-------|--------|
| **YOLO11** | Object detection terbaru dari Ultralytics | ✅ Release 2024 |
| **Transformers.js** | Jalankan model AI di browser (JavaScript) | Untuk frontend inference |
| **MLX** | Framework ML untuk Apple Silicon | Cepat di Mac M-series |
| **vLLM** | High-throughput LLM serving | PPO, continuous batching |

### 🌐 Edge AI & TinyML

| Platform | Target Device | Framework |
|----------|--------------|-----------|
| **TensorFlow Lite** | Mobile, embedded | TFLite model |
| **Edge Impulse** | Sensor ML, audio classification | Drag-and-drop training |
| **OpenVINO** | Intel CPU/iGPU | Model optimization toolkit |
| **TVM** | Compile & optimize models | Apache TVM compiler |

### 📊 Observability & Monitoring

| Tool | Fungsi | Integrasi |
|------|--------|-----------|
| **Prometheus + Grafana** | Metrics collection & visualization | Python client: `prometheus_client` |
| **Loki + Grafana** | Log aggregation | Ganti ELK stack yang berat |
| **Jaeger/Tempo** | Distributed tracing | Track request di microservices |
| **Uptime Kuma** | Simple uptime monitoring | Self-hosted, mudah setup |

### 🏗️ Infrastructure as Code & Deployment

| Tool | Kegunaan | Notes |
|------|----------|-------|
| **Docker Compose** | Multi-container orchestration | Standard untuk development |
| **Kubernetes (k8s)** | Production container orchestration | Overkill untuk small projects |
| **Tailscale/ZeroTier** | VPN untuk akses remote camera | Gratis, mudah setup |
| **Portainer** | Docker management UI | Web-based, user-friendly |

---

## 📚 Ringkasan Stack Lengkap

```
┌─────────────────────────────────────────────────────────────┐
│              REAL-TIME MONITORING STACK                      │
├──────────────────┬──────────────────────────────────────────┤
│  LAYER           │  TECHNOLOGIES                            │
├──────────────────┼──────────────────────────────────────────┤
│  Input/Capture   │ OpenCV, RTSP, USB Camera, MJPEG          │
│  Detection/AI    │ YOLOv8/YOLO11, PyTorch, ONNX Runtime     │
│  Optimization    │ TensorRT, FP16, Batch Processing         │
│  Communication   │ MQTT (paho-mqtt), WebSocket, Kafka       │
│  Dashboard       │ Node-RED, Grafana + InfluxDB             │
│  Streaming       │ WebRTC (aiortc), MJPEG                   │
│  Edge Deploy     │ Jetson, Raspberry Pi, OpenVINO           │
│  Monitoring      │ Prometheus, Loki, Uptime Kuma            │
│  Infrastructure  │ Docker, Tailscale, Portainer             │
└──────────────────┴──────────────────────────────────────────┘
```

---

## 🎯 Checklist Setup untuk Mulai

- [ ] Install Python packages: `ultralytics`, `opencv-python`, `paho-mqtt`, `aiortc`
- [ ] Setup MQTT broker (Mosquitto) di localhost
- [ ] Install Node-RED dan buat dashboard flow
- [ ] Test kamera RTSP atau USB webcam
- [ ] Jalankan demo script: `01_yolov8_detection.py`
- [ ] Jalankan pipeline lengkap: `04_full_pipeline.py`
- [ ] (Opsional) Setup Grafana + InfluxDB untuk monitoring

---

> 💡 **Tips:** Mulai dari yang sederhana — webcam detection dulu, baru upgrade ke RTSP camera + MQTT dashboard. Jangan langsung full stack!

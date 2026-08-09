# -*- coding: utf-8 -*-
"""
📡 Real-Time Monitoring — Demo 03: MQTT & Node-RED Integration

Publish dan subscribe data sensor/deteksi via MQTT broker.
Integrasi dengan Node-RED untuk dashboard visualisasi real-time.

Requirements: pip install paho-mqtt
MQTT Broker: Mosquitto (localhost:1883) atau broker online gratis

📌 Setup MQTT Broker (Windows):
   1. Install Mosquitto: choco install mosquitto
   2. Atau gunakan broker online: test.mosquitto.org (tanpa auth)
"""

import sys
sys.stdout.reconfigure(encoding="utf-8")  # Fix emoji di Windows Git Bash

import json
import time
import random
import threading
from datetime import datetime
import paho.mqtt.client as mqtt

# ============================================================
# KONFIGURASI MQTT
# ============================================================

MQTT_CONFIG = {
    "broker": "localhost",       # Ganti dengan IP broker Anda
    "port": 1883,               # Default MQTT port
    "keepalive": 60,            # Keep-alive interval (detik)
    "username": "",             # Kosongkan jika tidak perlu auth
    "password": "",             # Password (jika ada)
}

# Topic structure (hierarchical)
TOPICS = {
    "detection":   "monitoring/camera/detection",
    "temperature": "monitoring/sensor/temperature",
    "humidity":    "monitoring/sensor/humidity",
    "motion":      "monitoring/motion/event",
    "status":      "monitoring/system/status",
    "alert":       "monitoring/alerts/critical",
}

# ============================================================
# MQTT CLIENT CLASS
# ============================================================

class MQTTClient:
    """Wrapper untuk paho-mqtt dengan logging dan error handling."""
    
    def __init__(self, config=MQTT_CONFIG):
        self.config = config
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.AUTO)
        self.connected = False
        
        # Setup callbacks
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        
        # Message handlers (custom)
        self.message_handlers = {}
        
        # Setup auth jika ada
        if config["username"]:
            self.client.username_pw_set(config["username"], config["password"])
    
    def _on_connect(self, client, userdata, flags, rc, properties=None):
        if rc == 0:
            print(f"   ✅ Connected to MQTT broker: {self.config['broker']}:{self.config['port']}")
            self.connected = True
        else:
            print(f"   ❌ Connection failed with code: {rc}")
    
    def _on_disconnect(self, client, userdata, rc, properties=None):
        if rc != 0:
            print("   ⚠️  Disconnected unexpectedly!")
        self.connected = False
    
    def _on_message(self, client, userdata, msg):
        # Call custom handler jika ada
        topic = msg.topic
        for pattern, handler in self.message_handlers.items():
            if topic.endswith(pattern) or pattern == "#":
                try:
                    payload = json.loads(msg.payload.decode())
                except (json.JSONDecodeError, UnicodeDecodeError):
                    payload = msg.payload.decode()
                handler(topic, payload)
    
    def connect(self):
        """Connect ke MQTT broker."""
        print(f"   🔌 Connecting to {self.config['broker']}:{self.config['port']}...")
        self.client.connect(
            self.config["broker"], 
            self.config["port"], 
            self.config["keepalive"]
        )
        self.client.loop_start()  # Start background loop
    
    def disconnect(self):
        """Disconnect dari broker."""
        self.client.loop_stop()
        self.client.disconnect()
        print("   🔌 Disconnected from MQTT broker")
    
    def subscribe(self, topic, handler=None, qos=1):
        """Subscribe ke topic dengan optional message handler."""
        if handler:
            self.message_handlers[topic] = handler
        result = self.client.subscribe(topic, qos=qos)
        print(f"   📥 Subscribed to: {topic} (QoS={qos})")
        return result
    
    def publish(self, topic, payload, qos=1, retain=False):
        """Publish message ke topic."""
        if isinstance(payload, (dict, list)):
            payload = json.dumps(payload)
        
        self.client.publish(topic, payload, qos=qos, retain=retain)
        return True


# ============================================================
# SENSOR SIMULATOR — Publish Data Palsu
# ============================================================

class SensorSimulator:
    """Simulasi sensor IoT untuk testing."""
    
    def __init__(self, mqtt_client):
        self.mqtt = mqtt_client
        self.running = False
        self.sensor_data = {
            "temperature": 25.0,   # °C
            "humidity": 60.0,      # %
            "light": 500,         # lux
            "motion_count": 0,     # events
        }
    
    def simulate_sensors(self, interval=2):
        """Publish sensor data secara berkala."""
        self.running = True
        print("\n🔄 Sensor simulation started (Ctrl+C to stop)")
        
        while self.running:
            # Simulasi perubahan nilai sensor (random walk)
            self.sensor_data["temperature"] += random.uniform(-0.5, 0.5)
            self.sensor_data["humidity"] += random.uniform(-2, 2)
            
            # Clamp values ke range realistis
            self.sensor_data["temperature"] = max(18, min(35, self.sensor_data["temperature"]))
            self.sensor_data["humidity"] = max(30, min(90, self.sensor_data["humidity"]))
            
            data = {
                "timestamp": datetime.now().isoformat(),
                "sensor_id": "room_101",
                "values": {
                    "temperature_celsius": round(self.sensor_data["temperature"], 1),
                    "humidity_percent": round(self.sensor_data["humidity"], 1),
                    "light_lux": self.sensor_data["light"] + random.randint(-50, 50),
                }
            }
            
            # Publish ke topic sensor
            self.mqtt.publish(TOPICS["temperature"], data)
            
            # Alert jika suhu terlalu tinggi
            if self.sensor_data["temperature"] > 32:
                alert = {
                    "type": "high_temperature",
                    "value": round(self.sensor_data["temperature"], 1),
                    "threshold": 32,
                    "timestamp": datetime.now().isoformat()
                }
                self.mqtt.publish(TOPICS["alert"], alert)
                print(f"   🌡️  ALERT: Suhu tinggi! {alert['value']}°C")
            
            time.sleep(interval)
    
    def stop(self):
        """Stop simulation."""
        self.running = False


# ============================================================
# DETECTION SIMULATOR — Simulasi YOLO Detection Results
# ============================================================

class DetectionSimulator:
    """Simulasi hasil deteksi objek (seperti dari YOLOv8)."""
    
    OBJECT_CLASSES = [
        "person", "car", "truck", "bicycle", "dog", 
        "cat", "motorcycle", "bus", "chair"
    ]
    
    def __init__(self, mqtt_client):
        self.mqtt = mqtt_client
        self.running = False
    
    def simulate_detections(self, interval=3):
        """Simulasi deteksi objek secara berkala."""
        self.running = True
        print("\n🔄 Detection simulation started (Ctrl+C to stop)")
        
        while self.running:
            # Random number of objects (0-5)
            num_objects = random.randint(0, 5)
            
            detected_objects = []
            for _ in range(num_objects):
                obj_class = random.choice(self.OBJECT_CLASSES)
                confidence = round(random.uniform(0.5, 0.99), 2)
                
                # Random bounding box (normalized coordinates 0-1)
                x1 = round(random.uniform(0.1, 0.5), 2)
                y1 = round(random.uniform(0.1, 0.5), 2)
                w = round(random.uniform(0.1, 0.3), 2)
                h = round(random.uniform(0.1, 0.4), 2)
                
                detected_objects.append({
                    "class": obj_class,
                    "confidence": confidence,
                    "bbox": [x1, y1, x1 + w, y1 + h]
                })
            
            detection_data = {
                "timestamp": datetime.now().isoformat(),
                "camera_id": "cam_lobby",
                "frame_number": random.randint(1000, 9999),
                "objects_detected": num_objects,
                "objects": detected_objects,
                "fps": round(random.uniform(25, 30), 1)
            }
            
            self.mqtt.publish(TOPICS["detection"], detection_data)
            
            # Print summary
            emojis = {"person": "👤", "car": "🚗", "dog": "🐕", 
                     "cat": "🐈", "bicycle": "🚲"}
            obj_summary = ", ".join([f"{emojis.get(o['class'], '⬜')} {o['class']}" 
                                    for o in detected_objects])
            print(f"   📷 Frame: {num_objects} objects — [{obj_summary}]")
            
            time.sleep(interval)
    
    def stop(self):
        self.running = False


# ============================================================
# MQTT SUBSCRIBER — Terima dan Tampilkan Data
# ============================================================

class MQTTSubscriber:
    """Subscribe dan tampilkan data dari berbagai topic."""
    
    def __init__(self, mqtt_client):
        self.mqtt = mqtt_client
        self.message_count = 0
        self.detection_log = []
    
    def on_detection(self, topic, payload):
        """Handler untuk detection messages."""
        self.message_count += 1
        
        obj_count = payload.get("objects_detected", 0)
        camera = payload.get("camera_id", "unknown")
        
        emoji = "🟢" if obj_count == 0 else "🟡" if obj_count < 3 else "🔴"
        print(f"\n   {emoji} [DETECTION] Camera: {camera}")
        print(f"      Objects: {obj_count}")
        
        for obj in payload.get("objects", []):
            conf = obj["confidence"]
            bar = "█" * int(conf * 20)
            print(f"      → {obj['class']}: {conf:.2f} {bar}")
    
    def on_sensor(self, topic, payload):
        """Handler untuk sensor messages."""
        self.message_count += 1
        values = payload.get("values", {})
        
        temp = values.get("temperature_celsius", "N/A")
        humidity = values.get("humidity_percent", "N/A")
        
        print(f"   🌡️  [SENSOR] Temp: {temp}°C | Humidity: {humidity}%")
    
    def on_alert(self, topic, payload):
        """Handler untuk alert messages."""
        self.message_count += 1
        
        alert_type = payload.get("type", "unknown")
        value = payload.get("value", "N/A")
        
        print(f"   🚨 [ALERT] {alert_type}: {value}")
    
    def subscribe_all(self):
        """Subscribe ke semua topic."""
        self.mqtt.subscribe(TOPICS["detection"], self.on_detection)
        self.mqtt.subscribe(TOPICS["temperature"], self.on_sensor)
        self.mqtt.subscribe(TOPICS["alert"], self.on_alert)


# ============================================================
# DEMO MODES
# ============================================================

def demo_publisher():
    """Demo: Publish sensor dan detection data."""
    print("\n" + "="*60)
    print("📤 MODE 1: MQTT Publisher (Sensor & Detection Simulator)")
    print("="*60)
    
    client = MQTTClient()
    client.connect()
    
    time.sleep(1)  # Wait for connection
    
    sensor_sim = SensorSimulator(client)
    detection_sim = DetectionSimulator(client)
    
    try:
        # Run both simulators in parallel threads
        sensor_thread = threading.Thread(target=sensor_sim.simulate_sensors, args=(2,), daemon=True)
        detection_thread = threading.Thread(target=detection_sim.simulate_detections, args=(3,), daemon=True)
        
        sensor_thread.start()
        detection_thread.start()
        
        print("\n⏳ Running for 30 seconds (publishing data)...")
        time.sleep(30)
        
    except KeyboardInterrupt:
        print("\n\n   ⚠️  Interrupted by user")
    finally:
        sensor_sim.stop()
        detection_sim.stop()
        client.disconnect()


def demo_subscriber():
    """Demo: Subscribe dan tampilkan data."""
    print("\n" + "="*60)
    print("📥 MODE 2: MQTT Subscriber (Receive & Display)")
    print("="*60)
    
    client = MQTTClient()
    subscriber = MQTTSubscriber(client)
    subscriber.subscribe_all()
    client.connect()
    
    print("\n👂 Listening for messages... (Ctrl+C to stop)")
    print("💡 Tips: Jalankan MODE 1 di terminal lain untuk mengirim data\n")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n\n✅ Total messages received: {subscriber.message_count}")
    finally:
        client.disconnect()


def demo_topic_explorer():
    """Explore topic structure dan QoS levels."""
    print("\n" + "="*60)
    print("🔍 MODE 3: Topic Explorer & QoS Test")
    print("="*60)
    
    client = MQTTClient()
    client.connect()
    
    # Show topic hierarchy
    print("\n📂 Topic Hierarchy:")
    print("   monitoring/")
    print("   ├── camera/")
    print("   │   └── detection     → YOLO results (JSON)")
    print("   ├── sensor/")
    print("   │   ├── temperature   → Sensor readings")
    print("   │   └── humidity      → Humidity data")
    print("   ├── motion/")
    print("   │   └── event         → Motion alerts")
    print("   ├── system/")
    print("   │   └── status        → System health")
    print("   └── alerts/")
    print("       └── critical      → Critical alerts")
    
    # Test QoS levels
    print("\n📊 Testing QoS Levels:")
    for qos in [0, 1, 2]:
        test_msg = {"qos_test": True, "level": qos, "timestamp": time.time()}
        result = client.publish("monitoring/test/qos", test_msg, qos=qos)
        
        qos_names = {0: "At most once", 1: "At least once", 2: "Exactly once"}
        print(f"   QoS {qos} ({qos_names[qos]}): {'✅ Sent' if result else '❌ Failed'}")
    
    # Test wildcard subscription
    print("\n🎯 Wildcard Subscription Demo:")
    client.subscribe("monitoring/#", lambda t, p: print(f"   📨 {t}: {p}"))
    
    time.sleep(2)
    client.disconnect()


def demo_nodered_integration():
    """Demo: Kirim data yang siap untuk Node-RED dashboard."""
    print("\n" + "="*60)
    print("🎨 MODE 4: Node-RED Dashboard Integration")
    print("="*60)
    
    client = MQTTClient()
    client.connect()
    
    print("\n📊 Publishing data untuk Node-RED dashboard...")
    print("💡 Setup di Node-RED:")
    print("   1. Buka http://localhost:1880")
    print("   2. Tambah MQTT in node → topic: monitoring/#")
    print("   3. Tambah Dashboard widgets (gauge, chart, text)")
    print("   4. Wire nodes dan deploy\n")
    
    # Simulasi data untuk berbagai widget Node-RED
    for i in range(20):
        # Gauge data (object count)
        gauge_data = {
            "topic": "payload",
            "payload": random.randint(0, 10),
            "label": f"Objects: {random.randint(0, 10)}"
        }
        client.publish("nodered/gauge/objects", gauge_data)
        
        # Chart data (temperature trend)
        chart_data = {
            "topic": "payload",
            "payload": round(random.uniform(20, 35), 1),
            "unit": "°C"
        }
        client.publish("nodered/chart/temperature", chart_data)
        
        # Status text
        status = random.choice(["🟢 Online", "🟡 Busy", "🔴 Offline"])
        client.publish("nodered/text/status", {"payload": status})
        
        print(f"   📤 Batch {i+1}/20 published")
        time.sleep(1)
    
    print("\n✅ Node-RED demo selesai!")
    client.disconnect()


# ============================================================
# MENU UTAMA
# ============================================================

def main():
    """Menu utama."""
    print("\n" + "📡"*30)
    print("   MQTT & NODE-RED INTEGRATION — Real-Time Monitoring")
    print("📡"*30)
    
    print("\n📋 Pilih Mode:")
    print("   1️⃣  Publisher (Sensor & Detection Simulator)")
    print("   2️⃣  Subscriber (Receive & Display)")
    print("   3️⃣  Topic Explorer & QoS Test")
    print("   4️⃣  Node-RED Dashboard Integration")
    
    try:
        choice = input("\n👉 Pilih mode (1-4): ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\n👋 Sampai jumpa!")
        return
    
    modes = {
        "1": demo_publisher,
        "2": demo_subscriber,
        "3": demo_topic_explorer,
        "4": demo_nodered_integration
    }
    
    if choice in modes:
        try:
            modes[choice]()
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("\n⚠️  Pilihan tidak valid. Menjalankan Mode 3 (topic explorer) sebagai default.")
        demo_topic_explorer()


if __name__ == "__main__":
    main()

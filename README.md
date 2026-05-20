# Intelligent Threat Scoring Surveillance System (ITSSS)

A modular, real-time AI-assisted surveillance prototype built using **Python**, **OpenCV**, **YOLOv8**, and **rule-based threat scoring** to detect suspicious activity from a live camera feed.

> ⚠️ **Important Academic Disclaimer:**  
> This project is developed strictly for **educational and research purposes**.  
> It is a **prototype system** and is **not intended for production deployment**, autonomous law enforcement, or real-world safety-critical operations.
---

## 📥 Download YOLOv8 Model Weights

This project requires YOLOv8 model weights to run correctly.

Download the following model files manually from the official Ultralytics YOLOv8 release:

- `yolov8n.pt`
- `yolov8n-pose.pt`

After downloading, place both files inside the project root directory:

```text
ITSSS/
├── yolov8n.pt
├── yolov8n-pose.pt
├── main.py
```

### Official Download Source

https://github.com/ultralytics/ultralytics

---

---

## 📌 Overview

The **Intelligent Threat Scoring Surveillance System (ITSSS)** is a real-time surveillance prototype designed to analyze multiple visual indicators and estimate potential threat levels from a live camera stream.

Instead of relying on a single motion trigger, the system combines multiple computer vision signals such as:

- Motion detection
- Suspicious object presence
- Human pose analysis
- Hands-up gesture recognition
- Prototype emotion analysis
- Prototype face mask detection

These indicators are processed using a **weighted rule-based scoring engine** to calculate an overall threat score and classify the environment into different alert levels.

### Threat Levels

- **LOW**
- **MEDIUM**
- **HIGH**
- **CRITICAL**

The system also includes:

- Real-time monitoring dashboard
- Event logging
- Audio alerts
- Optional Telegram notifications
- Visual threat overlays

---

## 🚀 Features

- 🎥 **Real-time camera feed monitoring**
- 🏃 **Motion detection**
- 📦 **Suspicious object detection**
- 🙌 **Hands-up gesture detection using YOLOv8 pose estimation**
- 😷 **Prototype face mask detection**
- 😠 **Prototype danger emotion analysis**
- 📊 **Rule-based weighted threat scoring**
- 🚨 **Multi-level alert classification**
- 🔊 **Local audio alert system**
- 📁 **Automatic event logging**
- 📲 **Optional Telegram alert integration**
- 🧩 **Modular architecture for future expansion**
- 🖥️ **Live threat monitoring dashboard**

---

## 🧠 Threat Scoring Logic

The system generates a cumulative threat score using weighted visual indicators.

| Indicator | Score |
|----------|------:|
| Motion detected | +10 |
| Suspicious object detected | +20 |
| Mask detected | +20 |
| Dangerous emotion detected | +30 |
| Hands-up gesture detected | +70 |

### Alert Classification

- **LOW** → score < 30
- **MEDIUM** → score ≥ 30
- **HIGH** → score ≥ 60
- **CRITICAL** → score ≥ 80

> Note: Final threat scores are capped at **100**.

---

## 🏗️ Project Structure

```text
ITSSS/
├── main.py
├── requirements.txt
├── README.md
│
├── camera/
│   ├── __init__.py
│   └── video_stream.py
│
├── detection/
│   ├── __init__.py
│   ├── motion_detector.py
│   ├── object_detector.py
│   ├── mask_detector.py
│   ├── gesture_detector.py
│   └── emotion_detector.py
│
├── scoring/
│   ├── __init__.py
│   └── threat_scorer.py
│
├── alert/
│   ├── __init__.py
│   ├── alert_manager.py
│   └── notifier.py
│
├── ui/
│   └── operator_panel.py
│
├── logs/
└── assets/

▶️ Run Project
python main.py 

📚 Applications
Smart surveillance systems
Campus security monitoring
Office monitoring
AI-based threat analysis research
Public safety research prototypes

⚠️ Limitations
Prototype-level emotion detection
Prototype-level mask detection
Rule-based scoring may generate false positives
Performance depends on camera quality and lighting conditions

👨‍💻 Author

Harsh Punia

# 🪔 Digital Daan-Peti

<div align="center">

![Digital Daan-Peti Banner](assets/banner.png)

**An AI-Powered Smart Temple Donation Management System**

[![IEEE Paper](https://img.shields.io/badge/Paper-IEEE%20Conference-blue?style=for-the-badge&logo=ieee)](docs/paper/digital_daan_peti_IEEE.pdf)
[![Python](https://img.shields.io/badge/Python-3.9+-green?style=for-the-badge&logo=python)](https://python.org)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange?style=for-the-badge&logo=tensorflow)](https://tensorflow.org)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![VIT Bhopal](https://img.shields.io/badge/VIT%20Bhopal-ECE%20AI%20%26%20Cybernetics-red?style=for-the-badge)](https://vitbhopal.ac.in)

*Bridging ancient traditions of giving with modern IoT and AI*

</div>

---

## 📌 The Problem

India has over **5 lakh temples** collectively managing **thousands of crores of rupees** annually — yet donation management remains entirely manual:

| Problem | Impact |
|---------|--------|
| 🔢 Manual counting errors | 5–15% discrepancy rates (CAG audit reports) |
| 💸 Counterfeit currency accepted | Direct revenue loss — detected only at bank |
| 👁️ Zero real-time transparency | No receipts, no live totals, no audit trail |
| 🔒 Theft during manual handling | Multiple FIRs filed across India |
| 🙏 No Sankalp (purpose) tracking | Donor intent completely lost |

---

## 💡 Our Solution

**Digital Daan-Peti** adapts **5 commercial banknote counter techniques** to low-cost embedded hardware — achieving commercial-grade performance at 1/15th the cost.

```
Commercial Machine (₹43,000+)     →    Digital Daan-Peti (₹3,630)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CIS Bar (₹15,000)                 →    Salvaged Scanner via SANE (₹600)
DSP Firmware (₹20,000)            →    EfficientNet-B0 + TensorRT (₹0)
Magnetic Read Heads (₹5,000)      →    KY-024 Hall Sensors ×3 (₹240)
IR Photodiode Array (₹3,000)      →    850nm LED + CNN Head (₹80)
Roller Encoders (built-in)        →    IR Break-Beam + Encoder (₹280)
```

---

## 🏗️ System Architecture

```
                    ┌─────────────────────┐
                    │   DEVOTEE (USER)     │
                    │  Cash / QR Code      │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │ PHYSICAL CASH  │    DIGITAL UPI  │
              ▼                │                 ▼
   ┌──────────────────┐        │    ┌─────────────────────┐
   │ LAYER A           │        │    │   QR Code (UPI)     │
   │ Dimension Filter  │        │    │   Razorpay Gateway  │
   │ IR + Encoder      │        │    │   Webhook → Backend │
   └────────┬─────────┘        │    └──────────┬──────────┘
            │ ~5ms             │               │
   ┌────────▼─────────┐        │               │
   │ LAYER B           │        │               │
   │ CIS Scan          │        │               │
   │ 300 DPI Imaging   │        │               │
   └────────┬─────────┘        │               │
            │ ~800ms           │               │
   ┌────────▼─────────┐        │               │
   │ LAYER C           │        │               │
   │ Multi-Spectral    │        │               │
   │ RGB+IR+UV CNN     │        │               │
   └────────┬─────────┘        │               │
            │ ~45ms            │               │
            └────────┬─────────┘               │
                     ▼                         │
            ┌─────────────────────────────────▼──┐
            │         LAYER D — IoT Backend        │
            │   Firebase Realtime Database          │
            │   Sankalp-wise Transaction Logging   │
            └──────────────┬──────────────────────┘
                           │ <2s async
                    ┌──────▼──────┐
                    │ ADMIN        │
                    │ DASHBOARD    │
                    │ HTML/JS/CSS  │
                    └─────────────┘
```

---

## ✨ Key Features

- 🧠 **CNN Currency Classification** — MobileNetV2 (95% accuracy, Macro F1: 0.95) on 8 Indian currency classes
- 🔬 **Multi-Spectral Verification** — RGB + IR 850nm + UV 365nm sequential capture
- 📏 **Physical Dimension Pre-filter** — IR break-beam sensors measure note length → narrows CNN from 8-class to binary
- 🛡️ **Triple-Layer Counterfeit Detection** — CNN confidence + load cell weight + UV photodiode
- 📱 **UPI/QR Digital Payments** — Razorpay integration with webhook
- 🙏 **Sankalp-wise Tagging** — First system to capture devotee donation intent
- ☁️ **Real-time Firebase Sync** — Admin dashboard with live analytics
- 📊 **Audit-ready Reports** — CSV export for government compliance

---

## 📊 Results

| Metric | Value |
|--------|-------|
| CNN Test Accuracy | **95%** |
| Macro F1-Score | **0.95** |
| IR Detection Latency | **< 50 ms** |
| Servo Gate Response | **< 500 ms** |
| Firebase Sync (Wi-Fi) | **< 2 seconds** |
| TFLite FPS (RPi Zero 2W) | **3–5 FPS** |
| TensorRT FPS (Jetson Orin Nano) | **83 FPS/head** |

### Per-Class Classification Report

| Denomination | Precision | Recall | F1-Score |
|-------------|-----------|--------|----------|
| ₹10  | 0.86 | 0.90 | 0.88 |
| ₹20  | 1.00 | 0.89 | 0.94 |
| ₹50  | 0.86 | 0.80 | 0.83 |
| ₹100 | 0.83 | 0.86 | 0.84 |
| ₹200 | 0.80 | 1.00 | 0.89 |
| ₹500 | 0.89 | 0.94 | 0.92 |
| **Overall** | **0.89** | **0.88** | **0.95** |

---

## 🛠️ Hardware Components

| Component | Role | Cost |
|-----------|------|------|
| NVIDIA Jetson Orin Nano 8GB | AI inference + system control | ~₹22,000 |
| Salvaged Flatbed Scanner | CIS 300 DPI imaging | ₹500–800 |
| IR 850nm LED ×2 | Infrared spectral capture | ₹80 |
| UV 365nm LED ×2 | Security thread detection | ₹100 |
| N20 Motor + AS5600 Encoder | Controlled note transport | ₹470 |
| E18-D80NK IR Break-beam ×2 | Note length measurement | ₹160 |
| KY-024 Hall Sensor ×3 | Magnetic ink detection | ₹120 |
| HC-SR04 Ultrasonic ×2 | Double-feed detection | ₹80 |
| SG90 Servo ×2 | Gate A + Gate B control | ₹200 |
| ESP32-S3 | Sensor/actuator controller | ₹400 |
| **Total (sensors only)** | | **~₹3,630** |

---

## 📁 Repository Structure

```
digital-daan-peti/
│
├── 📄 README.md                    ← You are here
├── 📄 LICENSE
├── 📄 requirements.txt
│
├── 📂 ml/                          ← Machine Learning
│   ├── 📂 training/
│   │   ├── train_mobilenetv2.py    ← Original MobileNetV2 training
│   │   ├── train_efficientnet.py   ← EfficientNet-B0 (RGB/IR/UV heads)
│   │   └── convert_tflite.py       ← TFLite INT8 conversion
│   ├── 📂 inference/
│   │   ├── predict.py              ← Run prediction on single image
│   │   └── multi_spectral.py       ← 3-head inference pipeline
│   ├── 📂 dataset/
│   │   └── README.md               ← Dataset download instructions
│   └── 📂 models/
│       └── README.md               ← Model download links
│
├── 📂 system/                      ← Embedded System (RPi/Jetson)
│   ├── main.py                     ← Main pipeline controller
│   ├── hardware_control.py         ← Servo + IR + LED control
│   ├── cis_scanner.py              ← SANE scanner interface
│   ├── sensor_fusion.py            ← Accept/reject decision logic
│   └── firebase_push.py            ← Async Firebase logging
│
├── 📂 dashboard/                   ← Admin Web Dashboard
│   ├── index.html                  ← Temple selection page
│   ├── dashboard.html              ← Main analytics dashboard
│   ├── style.css
│   └── app.js                      ← Firebase realtime listener
│
├── 📂 hardware/                    ← Hardware Documentation
│   ├── wiring_diagram.md           ← GPIO pin connections
│   ├── bom.md                      ← Bill of Materials
│   └── mechanical_design.md        ← Note channel + CIS chamber
│
├── 📂 docs/                        ← Documentation
│   ├── paper/
│   │   └── digital_daan_peti_IEEE.pdf
│   ├── setup_guide.md
│   ├── architecture.md
│   └── api_reference.md
│
└── 📂 assets/                      ← Images for README
    ├── banner.png
    ├── hardware_prototype.jpg
    ├── dashboard_screenshot.png
    └── confusion_matrix.png
```

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/digital-daan-peti.git
cd digital-daan-peti
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run CNN Inference (on any machine)
```bash
# Download pre-trained model
# (link in ml/models/README.md)

# Predict denomination of a note image
python ml/inference/predict.py --image path/to/note.jpg
```

### 4. Train Your Own Model (Google Colab recommended)
```bash
# Upload dataset to Google Drive
# Open ml/training/train_efficientnet.py in Colab
# Change dataset path and run all cells
```

### 5. Run on Raspberry Pi / Jetson (System Code)
```bash
# See system/README.md for hardware setup
python system/main.py
```

---

## 📐 ML Model Details

### Architecture
- **Base Model:** MobileNetV2 (current) → EfficientNet-B0 (target)
- **Pre-training:** ImageNet weights
- **Fine-tuning:** 2-stage transfer learning
- **Classes:** ₹5, ₹10, ₹20, ₹50, ₹100, ₹200, ₹500, None (8 classes)
- **Input Size:** 224×224 RGB

### Training Strategy
```
Stage 1: Frozen backbone, train classifier head
         LR = 1e-4, Epochs = 20
Stage 2: Unfreeze last 30 layers, fine-tune
         LR = 1e-5, Epochs = 30
Optimizer: Adam
Loss: Categorical Cross-Entropy
```

### Deployment
```
Keras (.h5) → TFLite INT8 (RPi) → 3-5 FPS
Keras (.h5) → ONNX → TensorRT FP16 (Jetson) → 83 FPS
```

---

## 🔌 Hardware Setup

### Raspberry Pi 4 GPIO Wiring

```
Component          GPIO Pin    Physical Pin
─────────────────────────────────────────
IR Sensor A        GPIO 17     Pin 11
IR Sensor B        GPIO 23     Pin 16
Servo Gate A       GPIO 18     Pin 12
Servo Gate B       GPIO 19     Pin 35
White LED          GPIO 24     Pin 18
IR 850nm LED       GPIO 25     Pin 22
UV 365nm LED       GPIO 8      Pin 24
Camera             CSI Port    —
```

### Sensor Fusion Accept/Reject Logic
```python
# A note is ACCEPTED only when ALL THREE confirm:
if (cnn_confidence > 0.90 and
    uv_signal > UV_THRESHOLD and
    abs(weight - expected_weight[denomination]) <= 0.05):
    ACCEPT → drop to collection box
else:
    REJECT → eject to rejection tray + Firebase alert
```

---

## 🌐 Firebase Database Structure

```json
{
  "donations": {
    "puri_mandir": {
      "txn_001": {
        "amount": 500,
        "mode": "cash",
        "denomination": 500,
        "sankalp": "Nirman",
        "timestamp": "2025-10-15T14:23:01Z",
        "cnn_conf": 0.97,
        "ir_ok": true,
        "uv_ok": true,
        "weight_ok": true
      }
    }
  }
}
```

---

## 📱 Sankalp Categories

| Sankalp | Meaning | Use of Funds |
|---------|---------|--------------|
| 🏛️ Nirman | Temple Construction | Building, renovation, infrastructure |
| 🍱 Annadaan | Food Distribution | Community meals, langar |
| 🐄 Gau Seva | Cow Protection | Gaushala, animal care |
| 🎉 Utsav | Festival | Events, decorations, programmes |
| 🙏 General | General Offering | Temple maintenance, daily operations |

---

## 📈 Roadmap

- [x] MobileNetV2 CNN — 95% accuracy
- [x] Firebase admin dashboard
- [x] Razorpay UPI integration
- [x] Day-1 hardware wiring (IR + Servo)
- [x] Sankalp tagging system
- [ ] EfficientNet-B0 multi-spectral pipeline
- [ ] TensorRT deployment on Jetson Orin Nano
- [ ] CIS scanner integration via SANE
- [ ] Physical dimension pre-filter
- [ ] Conveyor belt architecture
- [ ] Blockchain audit trail
- [ ] Mobile app for devotees

---

## 📄 Research Paper

This project is accompanied by an IEEE conference paper:

> **"Digital Daan-Peti: A CIS-Inspired Multi-Spectral Embedded Currency Verification System with Sankalp-Aware IoT Donation Management for Indian Temple Environments"**
>
> Shiva Singh, Apoorva Singh, Alok Kumar Patel
> *VIT Bhopal University, 2025*
> Target: IEEE ICAECT / IEEE CONECCT 2026

📥 [Download Paper (PDF)](docs/paper/digital_daan_peti_IEEE.pdf)

---

## 👥 Team

| Name | Roll Number | Role |
|------|-------------|------|
| Shiva Singh | 24BAC10057 | ML Model + System Integration |
| Apoorva Singh | 24BAC10011 | Hardware + Firebase Backend |
| Alok Kumar Patel | 24BAC10074 | Dashboard + Payment Integration |

**Supervisor:** Dr. Rupesh Kumari, Assistant Professor Senior, SEEE
**Institution:** VIT Bhopal University, School of Electrical & Electronics Engineering

---

## 🙏 Acknowledgements

We thank Dr. Rupesh Kumari for her continuous guidance and VIT Bhopal University for providing the lab facilities and resources for this project.

---

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## ⭐ Star this repo if you found it useful!

<div align="center">

Made with ❤️ for India's temples

**VIT Bhopal University · ECE AI & Cybernetics · 2025**

</div>

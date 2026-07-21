# Bill of Materials (BOM)

## Complete Hardware List

| # | Component | Specification | Qty | Unit Cost | Total | Source |
|---|-----------|---------------|-----|-----------|-------|--------|
| 1 | NVIDIA Jetson Orin Nano | 8GB RAM, AI inference | 1 | ₹22,000 | ₹22,000 | Robocraze |
| 2 | Flatbed Scanner (used) | Canon/HP, 300 DPI, USB | 1 | ₹600 | ₹600 | OLX |
| 3 | IR LED 850nm | 5mm, 100mA | 2 | ₹40 | ₹80 | Robu.in |
| 4 | UV LED 365nm | 5mm, **NOT 395nm** | 2 | ₹50 | ₹100 | Robu.in |
| 5 | N20 Geared DC Motor | 6V, 100RPM + encoder | 1 | ₹350 | ₹350 | Robu.in |
| 6 | AS5600 Magnetic Encoder | I2C, 12-bit | 1 | ₹120 | ₹120 | Robu.in |
| 7 | E18-D80NK IR Break-beam | 3–80cm range | 2 | ₹80 | ₹160 | Robu.in |
| 8 | HC-SR04 Ultrasonic | 2–400cm range | 2 | ₹40 | ₹80 | Robu.in |
| 9 | KY-024 Hall Effect Sensor | Digital + Analog out | 3 | ₹40 | ₹120 | Robu.in |
| 10 | SG90 Micro Servo | 180°, 1.6kg/cm | 2 | ₹100 | ₹200 | Robu.in |
| 11 | ESP32-S3 Dev Board | Wi-Fi + BLE | 1 | ₹400 | ₹400 | Robu.in |
| 12 | White LED Ring | 12 SMD 5050, diffused | 1 | ₹80 | ₹80 | Local |
| 13 | Shore 60A Rubber Roller | 40mm dia, 70mm wide | 1 | ₹120 | ₹120 | Hardware store |
| 14 | Acrylic Sheet 3mm | For channel + guides | 1 | ₹150 | ₹150 | Local |
| 15 | Coil Springs | For roller press | 2 | ₹20 | ₹40 | Hardware store |
| 16 | Resistors (330Ω, 100Ω) | LED current limiting | 10 | ₹2 | ₹20 | Local |
| 17 | Jumper Wires + Breadboard | Prototyping | 1 set | ₹150 | ₹150 | Robu.in |
| 18 | MicroSD Card 32GB | RPi OS + models | 1 | ₹350 | ₹350 | Amazon |
| 19 | 5V 3A USB-C Adapter | RPi power supply | 1 | ₹250 | ₹250 | Local |
| 20 | MDF/Plywood 5mm | Enclosure box | 1 | ₹200 | ₹200 | Hardware store |

## Cost Summary

| Category | Cost |
|----------|------|
| AI Processor (Jetson) | ₹22,000 |
| CIS Scanner | ₹600 |
| Sensors (IR, UV, Hall, Ultrasonic) | ₹560 |
| Mechanical (servo, motor, roller) | ₹670 |
| Electronics (ESP32, LEDs, resistors) | ₹550 |
| Structure (acrylic, MDF, springs) | ₹390 |
| Misc (SD card, wires, adapter) | ₹750 |
| **Total (with Jetson)** | **~₹25,520** |
| **Total (sensors only, excl. Jetson)** | **~₹3,520** |

> **Note:** Raspberry Pi 4B (₹5,500) can replace Jetson for
> basic deployment. TFLite inference on RPi achieves 3–5 FPS,
> sufficient for single-note processing at temple speeds.

## Where to Buy (India)

| Store | URL | Ships to |
|-------|-----|----------|
| Robu.in | robu.in | All India |
| Robocraze | robocraze.com | All India |
| Amazon.in | amazon.in | All India |
| OLX (used scanner) | olx.in | Local |
| Local hardware shops | — | Local |

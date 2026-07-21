# Hardware Wiring Diagram

## Raspberry Pi 4 GPIO Connections

```
RPi 4B GPIO Header
┌─────────────────────────────────────┐
│  3.3V  [ 1][ 2]  5V                │
│   SDA  [ 3][ 4]  5V                │
│   SCL  [ 5][ 6]  GND               │
│ GPIO4  [ 7][ 8]  TX                │
│   GND  [ 9][10]  RX                │
│GPIO17* [11][12]  GPIO18*           │  ← IR-A, Servo-A
│GPIO27  [13][14]  GND               │
│GPIO22  [15][16]  GPIO23*           │  ← IR-B
│  3.3V  [17][18]  GPIO24*           │  ← White LED
│ MOSI   [19][20]  GND               │
│ MISO   [21][22]  GPIO25*           │  ← IR 850nm LED
│ SCLK   [23][24]  GPIO8*            │  ← UV 365nm LED
│   GND  [25][26]  GPIO7             │
│  ID_SD [27][28]  ID_SC             │
│GPIO5   [29][30]  GND               │
│GPIO6   [31][32]  GPIO12            │
│GPIO13  [33][34]  GND               │
│GPIO19* [35][36]  GPIO16            │  ← Servo-B
│GPIO26  [37][38]  GPIO20            │
│   GND  [39][40]  GPIO21            │
└─────────────────────────────────────┘
* = used in this project
```

## Component Connections

### IR Sensors (E18-D80NK)
```
IR Sensor A (Entry detection)
  VCC  → Pin 1  (3.3V)
  GND  → Pin 9  (GND)
  OUT  → Pin 11 (GPIO 17)

IR Sensor B (Camera zone stop)
  VCC  → Pin 1  (3.3V)
  GND  → Pin 14 (GND)
  OUT  → Pin 16 (GPIO 23)
```

### Servo Motors (SG90)
```
Servo A (Entry gate)
  Red   → Pin 2  (5V)
  Brown → Pin 6  (GND)
  Orange → Pin 12 (GPIO 18, PWM)

Servo B (Camera stop gate)
  Red   → Pin 4  (5V)
  Brown → Pin 20 (GND)
  Orange → Pin 35 (GPIO 19, PWM)
```

### LED Illumination
```
White LED (RGB capture)
  Anode  → Pin 18 (GPIO 24) via 330Ω resistor
  Cathode → GND

IR 850nm LED (IR capture)
  Anode  → Pin 22 (GPIO 25) via 100Ω resistor
  Cathode → GND

UV 365nm LED (UV capture)
  Anode  → Pin 24 (GPIO 8) via 100Ω resistor
  Cathode → GND
```

### Camera Module
```
RPi Camera V2 / HQ Camera
  → CSI ribbon cable to Camera port on RPi 4B
  → No GPIO needed — uses dedicated CSI interface
```

## ESP32-S3 Connections (Additional Sensors)

```
ESP32-S3 → RPi Communication
  TX (ESP32) → RX (RPi GPIO15)
  RX (ESP32) → TX (RPi GPIO14)
  GND        → GND (shared)

KY-024 Hall Sensors (×3, Magnetic ink detection)
  Sensor 1 (left zone):   VCC→3.3V, GND→GND, DO→GPIO32
  Sensor 2 (centre zone): VCC→3.3V, GND→GND, DO→GPIO33
  Sensor 3 (right zone):  VCC→3.3V, GND→GND, DO→GPIO34

HC-SR04 Ultrasonic (×2, Double-feed detection)
  Sensor 1: VCC→5V, GND→GND, TRIG→GPIO12, ECHO→GPIO14
  Sensor 2: VCC→5V, GND→GND, TRIG→GPIO13, ECHO→GPIO15

AS5600 Magnetic Encoder (Motor speed)
  VCC  → 3.3V
  GND  → GND
  SDA  → GPIO21 (I2C)
  SCL  → GPIO22 (I2C)
```

## Power Supply

```
Main: 5V 3A USB-C → Raspberry Pi 4B
      (powers RPi + camera + 2x servos)

Sensors: Powered from RPi 3.3V/5V GPIO pins
         (IR sensors, LEDs, ESP32)

Note: If servos draw too much current, use separate
      5V 2A supply for servos with shared GND.
```

## Safety Notes

- Always use resistors with LEDs (330Ω for white, 100Ω for IR/UV)
- Do not exceed 3.3V on RPi GPIO inputs
- UV 365nm LED — avoid direct eye exposure
- Use logic level shifter if connecting 5V sensors to 3.3V GPIO

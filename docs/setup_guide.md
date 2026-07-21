# Setup Guide — Digital Daan-Peti

## Prerequisites

- Python 3.9+
- Google Account (for Colab training)
- Firebase account (free tier is enough)
- Razorpay account (for UPI payments)

---

## Step 1 — Clone & Install

```bash
git clone https://github.com/YOUR_USERNAME/digital-daan-peti.git
cd digital-daan-peti
pip install -r requirements.txt
```

---

## Step 2 — Train the CNN Model

### Option A: Google Colab (Recommended)

1. Upload `ml/training/train_mobilenetv2.py` to Colab
2. Mount Google Drive and upload your dataset
3. Change `--dataset` path to your Drive path
4. Run with GPU runtime (Runtime → Change runtime → T4 GPU)
5. Download `mobilenetv2_currency.keras` to `ml/models/`

### Option B: Local GPU

```bash
python ml/training/train_mobilenetv2.py \
    --dataset /path/to/dataset \
    --epochs 50 \
    --output ml/models/
```

### Convert to TFLite (for Raspberry Pi)

```bash
python ml/training/convert_tflite.py \
    --model ml/models/mobilenetv2_currency.keras \
    --dataset dataset/val \
    --output ml/models/
```

---

## Step 3 — Firebase Setup

1. Go to [console.firebase.google.com](https://console.firebase.google.com)
2. Create new project: `digital-daan-peti`
3. Enable **Realtime Database** (start in test mode)
4. Go to Project Settings → Service Accounts → Generate New Private Key
5. Save as `firebase_credentials.json` in project root
6. Copy your database URL (looks like `https://xxx.firebaseio.com`)

```bash
# Add to .env file
FIREBASE_URL=https://your-project.firebaseio.com
FIREBASE_CREDENTIALS=firebase_credentials.json
```

---

## Step 4 — Razorpay Setup

1. Create account at [razorpay.com](https://razorpay.com)
2. Get API Key ID and Secret from Dashboard → Settings → API Keys
3. Add to `.env`:

```bash
RAZORPAY_KEY_ID=rzp_test_xxxxx
RAZORPAY_KEY_SECRET=xxxxx
```

---

## Step 5 — Raspberry Pi Setup

```bash
# On Raspberry Pi 4B
sudo apt update
sudo apt install -y python3-pip libatlas-base-dev

# Install Python packages
pip3 install -r requirements.txt

# Enable camera
sudo raspi-config
# → Interface Options → Camera → Enable

# Install SANE for scanner
sudo apt install -y sane sane-utils
scanimage --list-devices   # verify scanner detected

# Copy model to Pi
scp ml/models/currency_model_int8.tflite pi@raspberrypi:/home/pi/daan-peti/

# Run the system
python3 system/main.py
```

---

## Step 6 — Admin Dashboard

1. Open `dashboard/index.html` in any browser
2. Update `dashboard/app.js` with your Firebase config:

```javascript
const firebaseConfig = {
  apiKey: "your-api-key",
  databaseURL: "https://your-project.firebaseio.com",
  projectId: "your-project-id"
};
```

3. Deploy to GitHub Pages (free hosting):
   - Push dashboard folder to `gh-pages` branch
   - Enable Pages in repo Settings

---

## Environment Variables (.env)

```bash
# Firebase
FIREBASE_URL=https://your-project.firebaseio.com
FIREBASE_CREDENTIALS=firebase_credentials.json

# Razorpay
RAZORPAY_KEY_ID=rzp_test_xxxxx
RAZORPAY_KEY_SECRET=xxxxx

# System config
CONFIDENCE_THRESHOLD=0.90
MOTOR_SPEED_MM_S=50
SERVO_DELAY_MS=150
```

> ⚠️ Never commit `.env` or `firebase_credentials.json` to GitHub.
> Both are in `.gitignore`.

---

## Testing Without Hardware

```bash
# Test CNN prediction on any image
python ml/inference/predict.py \
    --image path/to/any/note_image.jpg \
    --model ml/models/mobilenetv2_currency.keras

# Expected output:
# Predicted: ₹500
# Confidence: 97.3%
```

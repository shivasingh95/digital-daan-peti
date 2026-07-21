"""
Digital Daan-Peti — Convert Keras model to TFLite INT8
for deployment on Raspberry Pi / Jetson

Usage:
    python convert_tflite.py --model models/mobilenetv2_currency.keras
                             --dataset dataset/val
                             --output models/
"""

import os
import argparse
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator

parser = argparse.ArgumentParser()
parser.add_argument('--model', type=str, required=True)
parser.add_argument('--dataset', type=str, required=True,
                    help='Validation dataset path (for INT8 calibration)')
parser.add_argument('--output', type=str, default='models')
args = parser.parse_args()

os.makedirs(args.output, exist_ok=True)

# ── Load model ───────────────────────────────────────────────
print(f"Loading model: {args.model}")
model = tf.keras.models.load_model(args.model)

# ── Calibration dataset for INT8 ────────────────────────────
datagen = ImageDataGenerator(
    preprocessing_function=tf.keras.applications.mobilenet_v2.preprocess_input
)
gen = datagen.flow_from_directory(
    args.dataset,
    target_size=(224, 224),
    batch_size=1,
    class_mode=None,
    shuffle=False
)

def representative_dataset():
    for i, batch in enumerate(gen):
        if i >= 200:   # 200 samples enough for INT8 calibration
            break
        yield [batch.astype(np.float32)]

# ── Convert to TFLite INT8 ───────────────────────────────────
converter = tf.lite.TFLiteConverter.from_keras_model(model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
converter.representative_dataset = representative_dataset
converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
converter.inference_input_type  = tf.int8
converter.inference_output_type = tf.int8

tflite_model = converter.convert()

out_path = os.path.join(args.output, 'currency_model_int8.tflite')
with open(out_path, 'wb') as f:
    f.write(tflite_model)

original_size = os.path.getsize(args.model) / 1024 / 1024
tflite_size   = os.path.getsize(out_path)   / 1024 / 1024

print(f"\nTFLite INT8 model saved: {out_path}")
print(f"Original size : {original_size:.2f} MB")
print(f"TFLite INT8   : {tflite_size:.2f} MB")
print(f"Size reduction: {original_size/tflite_size:.1f}x")

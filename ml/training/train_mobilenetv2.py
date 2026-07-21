"""
Digital Daan-Peti — MobileNetV2 Currency Classifier
VIT Bhopal University | ECE AI & Cybernetics

Train a MobileNetV2 model on Indian currency images.
Run on Google Colab (GPU) for best results.

Usage:
    python train_mobilenetv2.py --dataset /path/to/dataset --epochs 50
"""

import os
import argparse
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, Model
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
import matplotlib.pyplot as plt
from sklearn.utils.class_weight import compute_class_weight

# ── Config ──────────────────────────────────────────────────
IMG_SIZE    = 224
BATCH_SIZE  = 32
NUM_CLASSES = 8
CLASS_NAMES = ['10', '100', '20', '200', '5', '50', '500', 'None']

# ── Argument parser ─────────────────────────────────────────
parser = argparse.ArgumentParser()
parser.add_argument('--dataset', type=str, default='dataset',
                    help='Path to dataset root (train/val/test subdirs)')
parser.add_argument('--epochs', type=int, default=50)
parser.add_argument('--output', type=str, default='models',
                    help='Directory to save trained model')
args = parser.parse_args()

os.makedirs(args.output, exist_ok=True)

# ── Data generators ─────────────────────────────────────────
train_datagen = ImageDataGenerator(
    preprocessing_function=tf.keras.applications.mobilenet_v2.preprocess_input,
    rotation_range=8,
    brightness_range=[0.6, 1.3],
    zoom_range=0.10,
    width_shift_range=0.05,
    shear_range=5,
    channel_shift_range=20,   # simulate staining
    horizontal_flip=False     # do NOT flip — numerals would mirror
)

val_datagen = ImageDataGenerator(
    preprocessing_function=tf.keras.applications.mobilenet_v2.preprocess_input
)

train_gen = train_datagen.flow_from_directory(
    os.path.join(args.dataset, 'train'),
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=True
)

val_gen = val_datagen.flow_from_directory(
    os.path.join(args.dataset, 'val'),
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)

# ── Class weights (handle ₹5 imbalance) ─────────────────────
labels = train_gen.classes
class_weights = compute_class_weight(
    class_weight='balanced',
    classes=np.unique(labels),
    y=labels
)
class_weight_dict = dict(enumerate(class_weights))
print("\nClass weights:", class_weight_dict)

# ── Model architecture ───────────────────────────────────────
def build_model(trainable=False):
    base = MobileNetV2(
        input_shape=(IMG_SIZE, IMG_SIZE, 3),
        include_top=False,
        weights='imagenet'
    )
    base.trainable = trainable

    x = base.output
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dense(256, activation='relu')(x)
    x = layers.Dropout(0.5)(x)
    out = layers.Dense(NUM_CLASSES, activation='softmax')(x)

    return Model(inputs=base.input, outputs=out)

# ── STAGE 1: Feature extraction ──────────────────────────────
print("\n[Stage 1] Feature extraction — frozen backbone")
model = build_model(trainable=False)
model.compile(
    optimizer=tf.keras.optimizers.Adam(1e-4),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

callbacks_s1 = [
    ModelCheckpoint(
        os.path.join(args.output, 'stage1_best.keras'),
        monitor='val_accuracy', save_best_only=True, verbose=1
    ),
    EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)
]

history1 = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=20,
    class_weight=class_weight_dict,
    callbacks=callbacks_s1,
    verbose=1
)

# ── STAGE 2: Fine-tuning ─────────────────────────────────────
print("\n[Stage 2] Fine-tuning — last 30 layers unfrozen")
base_model = model.layers[1]  # MobileNetV2 base
for layer in base_model.layers[-30:]:
    layer.trainable = True

model.compile(
    optimizer=tf.keras.optimizers.Adam(1e-5),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

callbacks_s2 = [
    ModelCheckpoint(
        os.path.join(args.output, 'mobilenetv2_final.keras'),
        monitor='val_accuracy', save_best_only=True, verbose=1
    ),
    EarlyStopping(monitor='val_loss', patience=8, restore_best_weights=True),
    ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, verbose=1)
]

history2 = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=args.epochs,
    class_weight=class_weight_dict,
    callbacks=callbacks_s2,
    verbose=1
)

# ── Save final model ─────────────────────────────────────────
final_path = os.path.join(args.output, 'mobilenetv2_currency.keras')
model.save(final_path)
print(f"\nModel saved: {final_path}")

# ── Plot training curves ─────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

all_acc = history1.history['accuracy'] + history2.history['accuracy']
all_val_acc = history1.history['val_accuracy'] + history2.history['val_accuracy']
all_loss = history1.history['loss'] + history2.history['loss']
all_val_loss = history1.history['val_loss'] + history2.history['val_loss']

axes[0].plot(all_acc, label='Train Acc')
axes[0].plot(all_val_acc, label='Val Acc')
axes[0].axvline(x=20, color='gray', linestyle='--', label='Fine-tune start')
axes[0].set_title('Accuracy')
axes[0].legend()

axes[1].plot(all_loss, label='Train Loss')
axes[1].plot(all_val_loss, label='Val Loss')
axes[1].axvline(x=20, color='gray', linestyle='--', label='Fine-tune start')
axes[1].set_title('Loss')
axes[1].legend()

plt.tight_layout()
plt.savefig(os.path.join(args.output, 'training_curves.png'), dpi=150)
plt.show()
print("Training curves saved.")

"""
Digital Daan-Peti — Single Image Prediction
Works with both .keras (full model) and .tflite (embedded)

Usage:
    # Full model
    python predict.py --image note.jpg --model models/mobilenetv2_currency.keras

    # TFLite (for RPi)
    python predict.py --image note.jpg --tflite models/currency_model_int8.tflite
"""

import argparse
import numpy as np
import cv2
import tensorflow as tf

CLASS_NAMES = ['₹10', '₹100', '₹20', '₹200', '₹5', '₹50', '₹500', 'None']

def preprocess(img_path, size=224):
    img = cv2.imread(img_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (size, size), interpolation=cv2.INTER_AREA)
    img = img.astype(np.float32)
    img = tf.keras.applications.mobilenet_v2.preprocess_input(img)
    return np.expand_dims(img, axis=0)

def predict_keras(model_path, img_array):
    model = tf.keras.models.load_model(model_path)
    preds = model.predict(img_array, verbose=0)[0]
    return preds

def predict_tflite(tflite_path, img_array):
    interpreter = tf.lite.Interpreter(model_path=tflite_path)
    interpreter.allocate_tensors()

    inp  = interpreter.get_input_details()[0]
    out  = interpreter.get_output_details()[0]

    # Quantize input if INT8
    if inp['dtype'] == np.int8:
        scale, zero_point = inp['quantization']
        img_array = (img_array / scale + zero_point).astype(np.int8)

    interpreter.set_tensor(inp['index'], img_array)
    interpreter.invoke()
    raw = interpreter.get_tensor(out['index'])[0]

    # Dequantize output if INT8
    if out['dtype'] == np.int8:
        scale, zero_point = out['quantization']
        raw = (raw.astype(np.float32) - zero_point) * scale

    return raw

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--image',  type=str, required=True)
    parser.add_argument('--model',  type=str, default=None)
    parser.add_argument('--tflite', type=str, default=None)
    args = parser.parse_args()

    if not args.model and not args.tflite:
        raise ValueError("Provide --model or --tflite")

    img = preprocess(args.image)

    if args.tflite:
        preds = predict_tflite(args.tflite, img)
    else:
        preds = predict_keras(args.model, img)

    top3 = np.argsort(preds)[::-1][:3]

    print(f"\n{'='*40}")
    print(f"Image: {args.image}")
    print(f"{'='*40}")
    print(f"Predicted: {CLASS_NAMES[top3[0]]}")
    print(f"Confidence: {preds[top3[0]]*100:.2f}%")
    print(f"\n--- Top 3 ---")
    for i, idx in enumerate(top3):
        bar = '█' * int(preds[idx] * 20)
        print(f"{i+1}. {CLASS_NAMES[idx]:<6}  {preds[idx]*100:5.1f}%  {bar}")
    print('='*40)

    # Reject if confidence too low
    if preds[top3[0]] < 0.85:
        print("⚠️  Low confidence — recommend re-capture")
    elif CLASS_NAMES[top3[0]] == 'None':
        print("❌  No valid note detected")
    else:
        print(f"✅  Accepted: {CLASS_NAMES[top3[0]]}")

if __name__ == '__main__':
    main()

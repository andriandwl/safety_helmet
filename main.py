# main.py

import io
import cv2
import numpy as np
import tensorflow as tf
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from PIL import Image

# --- Inisialisasi Aplikasi dan Model ---

# Inisialisasi aplikasi FastAPI
app = FastAPI(title="Safety Helmet Detection API",
              description="API untuk mendeteksi penggunaan helm keselamatan dari gambar.",
              version="1.0")

# Muat model Keras Anda HANYA SEKALI saat aplikasi dimulai
try:
    model = tf.keras.models.load_model("safety_helmet_lokalisasi.keras", compile=False)
    print("Model .keras berhasil dimuat.")
except Exception as e:
    print(f"Error memuat model: {e}")
    model = None

# Definisikan konfigurasi yang sama seperti saat training
IMAGE_SIZE = (224, 224)
# Definisikan mapping kelas secara manual (HARUS SAMA DENGAN SAAT TRAINING)
CLASS_MAPPING = {'Hardhat': 0, 'NO-Hardhat': 1}
# Buat mapping terbalik untuk kemudahan pembacaan hasil
INV_CLASS_MAPPING = {v: k for k, v in CLASS_MAPPING.items()}


# --- Endpoint untuk Prediksi ---

@app.post("/predict/")
async def predict_image(file: UploadFile = File(...)):
    """
    Endpoint untuk menerima file gambar dan mengembalikan hasil deteksi.

    - **file**: File gambar dalam format (JPG, PNG, dll).
    - **Returns**: JSON berisi kelas yang terdeteksi, tingkat kepercayaan,
      dan koordinat bounding box.
    """
    if not model:
        return JSONResponse(status_code=500, content={"error": "Model tidak berhasil dimuat."})

    # 1. Baca dan proses gambar dari request
    image_bytes = await file.read()
    nparr = np.frombuffer(image_bytes, np.uint8)
    img_cv = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    original_h, original_w, _ = img_cv.shape

    # 2. Preprocessing gambar sesuai kebutuhan model
    img_resized = cv2.resize(img_cv, IMAGE_SIZE)
    img_input = np.expand_dims(img_resized / 255.0, axis=0)

    # 3. Lakukan prediksi dengan model
    try:
        class_pred, box_pred = model.predict(img_input)
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": f"Gagal melakukan prediksi: {e}"})

    # 4. Post-processing hasil prediksi
    predicted_class_idx = int(np.argmax(class_pred[0]))
    confidence = float(np.max(class_pred[0]))
    predicted_class_name = INV_CLASS_MAPPING.get(predicted_class_idx, "Unknown")
    
    box = box_pred[0]
    x_center, y_center, w, h = box[0], box[1], box[2], box[3]
    
    xmin = int((x_center - w / 2) * original_w)
    ymin = int((y_center - h / 2) * original_h)
    width = int(w * original_w)
    height = int(h * original_h)

    # 5. Siapkan response dalam format JSON
    result = {
        "detected_class": predicted_class_name,
        "confidence": confidence,
        "bounding_box": {
            "xmin": xmin,
            "ymin": ymin,
            "width": width,
            "height": height
        }
    }

    return JSONResponse(content=result)

@app.get("/")
def read_root():
    return {"message": "Selamat datang di API Deteksi Helm Keselamatan. Gunakan endpoint /predict/ untuk inferensi."}
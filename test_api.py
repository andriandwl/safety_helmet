# test_api.py
import requests

# Alamat API Anda
API_URL = "http://127.0.0.1:8000/predict/"

# Path ke gambar yang ingin Anda uji
IMAGE_PATH = "/Users/Apple/Documents/data-science/BACTERIA-1135262-0003.jpeg" # GANTI DENGAN PATH GAMBAR ANDA

try:
    # Buka file gambar dalam mode binary
    with open(IMAGE_PATH, "rb") as image_file:
        # Kirim request POST dengan file tersebut
        response = requests.post(API_URL, files={"file": image_file})

        # Cek jika request berhasil (status code 200)
        if response.status_code == 200:
            print("Prediksi Berhasil:")
            print(response.json())
        else:
            print(f"Error: Server merespon dengan status code {response.status_code}")
            print(response.text)

except FileNotFoundError:
    print(f"Error: File tidak ditemukan di {IMAGE_PATH}")
except requests.exceptions.ConnectionError:
    print("Error: Tidak dapat terhubung ke server API. Pastikan server sudah berjalan.")
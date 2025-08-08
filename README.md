# **Safety Helmet Detection API**

REST API ini menyediakan layanan backend untuk model *deep learning* yang dapat mendeteksi penggunaan helm keselamatan (*safety helmet*) pada gambar. API ini menerima sebuah file gambar dan mengembalikan hasil prediksi berupa kelas objek (misalnya, Hardhat, Person) beserta koordinat kotak pembatas (*bounding box*) dan tingkat kepercayaan (*confidence score*).

Proyek ini dibangun menggunakan **FastAPI** untuk performa tinggi dan **TensorFlow/Keras** untuk inferensi model.

## **Fitur Utama**

* **Deteksi Objek Multi-Tugas**: Melakukan klasifikasi dan lokalisasi dalam satu kali prediksi.  
* **Backend Cepat**: Dibangun dengan FastAPI untuk latensi rendah dan *throughput* tinggi.  
* **Mudah Digunakan**: Endpoint sederhana yang menerima unggahan file gambar.  
* **Dokumentasi Interaktif**: Dokumentasi API otomatis (Swagger UI & ReDoc) tersedia untuk pengujian yang mudah.  
* **Siap untuk Kontainerisasi**: Mudah untuk "dibungkus" dalam Docker container untuk deployment.

## **Prasyarat**

Sebelum memulai, pastikan Anda telah menginstal:

* Python 3.8+  
* pip (Python package installer)

## **Instalasi & Pengaturan**

Ikuti langkah-langkah ini untuk menjalankan server API secara lokal.

1. **Clone Repositori**  
   git clone https://github.com/your-username/safety-helmet-api.git  
   cd safety-helmet-api

2. **Buat dan Aktifkan Virtual Environment** (Sangat Direkomendasikan)  
   \# Untuk Windows  
   python \-m venv venv  
   .\\venv\\Scripts\\activate

   \# Untuk macOS/Linux  
   python3 \-m venv venv  
   source venv/bin/activate

3. Instal Dependensi  
   Buat file requirements.txt dengan isi berikut:  
   fastapi  
   "uvicorn\[standard\]"  
   python-multipart  
   tensorflow  
   opencv-python-headless  
   numpy

   Lalu, jalankan perintah instalasi:  
   pip install \-r requirements.txt

4. Tempatkan File Model  
   Unduh atau salin file model yang sudah dilatih (safety\_helmet\_lokalisasi.keras) dan letakkan di direktori utama proyek.  
   Struktur folder Anda sekarang seharusnya terlihat seperti ini:  
   /safety-helmet-api  
   |-- main.py  
   |-- safety\_helmet\_lokalisasi.keras  
   |-- requirements.txt  
   \`-- venv/

## **Menjalankan Server**

Untuk memulai server API, jalankan perintah berikut dari direktori utama proyek:

uvicorn main:app \--reload

* main: Nama file Python Anda (main.py).  
* app: Objek FastAPI yang dibuat di dalam main.py.  
* \--reload: Server akan otomatis restart setiap kali ada perubahan kode.

Server akan berjalan di http://127.0.0.1:8000.

## **Cara Menggunakan API**

### **1\. Dokumentasi Interaktif (Swagger UI)**

Cara termudah untuk menguji API adalah melalui browser:

1. Buka **http://127.0.0.1:8000/docs**.  
2. Pilih endpoint POST /predict/.  
3. Klik **"Try it out"**.  
4. Klik **"Choose File"** dan pilih gambar yang ingin Anda uji.  
5. Klik **"Execute"**.

Hasil prediksi dalam format JSON akan ditampilkan langsung di halaman tersebut.

### **2\. Menggunakan curl**

Anda juga bisa menguji dari terminal menggunakan curl.

curl \-X POST "http://127.0.0.1:8000/predict/" \-H "accept: application/json" \-H "Content-Type: multipart/form-data" \-F "file=@/path/to/your/image.jpg"

Ganti /path/to/your/image.jpg dengan path file gambar Anda.

### **3\. Menggunakan Skrip Python**

Ini adalah contoh bagaimana aplikasi lain (misalnya aplikasi seluler backend) akan berinteraksi dengan API Anda.

import requests

\# URL endpoint API  
api\_url \= "http://127.0.0.1:8000/predict/"

\# Path ke gambar lokal  
image\_path \= "path/to/your/test\_image.jpg"

\# Buka file gambar dan kirim sebagai request  
with open(image\_path, "rb") as image\_file:  
    files \= {"file": (image\_file.name, image\_file, "image/jpeg")}  
    response \= requests.post(api\_url, files=files)

\# Cetak hasil  
if response.status\_code \== 200:  
    print("Prediksi Berhasil:")  
    print(response.json())  
else:  
    print(f"Error: {response.status\_code}")  
    print(response.text)

**Contoh Respon Sukses (JSON):**

{  
  "detected\_class": "Hardhat",  
  "confidence": 0.9875,  
  "bounding\_box": {  
    "xmin": 152,  
    "ymin": 88,  
    "width": 120,  
    "height": 115  
  }  
}  

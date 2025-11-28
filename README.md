# Tugas Multimedia

## Joshia Fernandes Sectio Purba-122140170

## Deskripsi Tugas Besar:
Tugas besar ini bertujuan untuk membangun aplikasi pemantauan sinyal vital seperti **respirasi** dan **rPPG** (remote photoplethysmography) menggunakan teknik pengolahan citra dan pemrosesan sinyal. Aplikasi ini memanfaatkan **OpenCV**, **MediaPipe**, dan **Tkinter** untuk menampilkan video serta visualisasi sinyal vital secara real-time.

## Nama:
* Joshia Fernandes Sectio Purba (122140170)

## Logbook:
Aplikasi ini dirancang untuk mendeteksi sinyal **respirasi** dan **rPPG** dari pengguna melalui webcam, dan menampilkan hasilnya dalam antarmuka grafis menggunakan Tkinter. Setiap langkah mulai dari pengambilan video, pemrosesan sinyal, hingga visualisasi dijalankan secara real-time.

## Instruksi instalasi dan penggunaan program:

### 1. Persyaratan:
- Python 3.x
- **OpenCV** (untuk pengambilan video)
- **MediaPipe** (untuk deteksi wajah dan pose)
- **NumPy** (untuk pemrosesan sinyal)
- **Tkinter** (untuk antarmuka pengguna)

### 2. Instalasi Dependencies:
Sebelum menjalankan aplikasi, pastikan semua dependencies telah terinstal dengan menjalankan perintah berikut di terminal:

```bash
pip install -r requirements.txt

File requirements.txt yang menyertakan pustaka-pustaka berikut:

OpenCV: Untuk pengolahan video dari webcam.

MediaPipe: Untuk deteksi wajah dan pose tubuh.

NumPy: Untuk pemrosesan sinyal.

Tkinter: Untuk membangun antarmuka grafis pengguna.

matplotlib: Untuk visualisasi grafik sinyal.

Tugas Multimedia/
│
├── main.py                    # File utama untuk menjalankan aplikasi
├── main_dashboard.py           # Antarmuka pengguna menggunakan Tkinter
├── rppg_processor.py           # Pemrosesan sinyal rPPG
├── respirasi_processor.py      # Pemrosesan sinyal respirasi
├── signal_utils.py             # Fungsi pendukung pemrosesan sinyal (filtering, normalisasi, dll)
├── visualization.py            # Visualisasi grafik sinyal
├── requirements.txt            # Daftar dependencies yang dibutuhkan
├── README.md                   # Dokumentasi proyek

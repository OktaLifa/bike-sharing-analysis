# Bike Sharing Data Analysis Dashboard 🚲

## Deskripsi
Proyek ini merupakan dashboard analisis data interaktif yang mengeksplorasi tren dan pola pada dataset Bike Sharing. [cite_start]Analisis difokuskan untuk menjawab pertanyaan bisnis strategis terkait pertumbuhan penyewaan harian, identifikasi jam-jam sibuk operasional, serta pengaruh kondisi cuaca terhadap jumlah pengguna[cite: 10, 11]. [cite_start]Proyek ini dikembangkan sebagai syarat kelulusan submission akhir kelas "Belajar Analisis Data dengan Python"[cite: 481, 482].

## Struktur Proyek
- **/dashboard**: Direktori utama untuk aplikasi dashboard.
  - [cite_start]`dashboard.py`: File kode utama untuk menjalankan antarmuka Streamlit[cite: 36, 40].
  - [cite_start]`main_data.csv`: Dataset yang telah melalui proses pembersihan dan siap digunakan[cite: 24, 103].
- [cite_start]**/data**: Berisi dataset mentah (raw data) dalam format CSV[cite: 104].
- [cite_start]`notebook.ipynb`: Dokumentasi lengkap proses analisis (Data Wrangling, EDA, Visualisasi, dan Conclusion)[cite: 21, 159].
- `requirements.txt`: Daftar pustaka (library) Python yang dibutuhkan untuk menjalankan proyek.
- `README.md`: Panduan dokumentasi proyek ini.

## Instalasi

### 1. Clone Repositori
```bash
git clone [https://github.com/OktaLifa/bike-sharing-analysis.git](https://github.com/OktaLifa/bike-sharing-analysis.git)
cd bike-sharing-analysis
```

### 2. Membuat Virtual Environment (Opsional)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. Instalasi Library
Pastikan Anda menginstal semua library yang diperlukan melalui berkas `requirements.txt`:
```bash
pip install -r requirements.txt
```

## Cara Menjalankan Dashboard
Pastikan Anda berada di direktori utama proyek (root directory), lalu jalankan perintah berikut:

```bash
streamlit run dashboard/dashboard.py
```
*Catatan: Jika dashboard tidak terbuka otomatis, akses alamat lokal `http://localhost:8501` pada browser Anda.*

## Fitur Utama
- [cite_start]**Filter Rentang Waktu**: Pengguna dapat menyesuaikan periode data yang ditampilkan melalui sidebar[cite: 114, 125].
- [cite_start]**Ringkasan Metrik**: Menampilkan total penyewaan dan rata-rata harian secara real-time[cite: 170, 180].
- **Visualisasi Interaktif**: 
  - [cite_start]**Daily Rentals Trend**: Grafik garis untuk memantau performa bisnis harian[cite: 171].
  - [cite_start]**Hourly Patterns**: Bar chart yang menyoroti jam tersibuk untuk optimasi operasional[cite: 206].
  - **Weather Analysis**: Analisis dampak kondisi cuaca terhadap minat penyewaan.

## Kontak
- **Nama**: Okta Nuzulifa
- **Email**: cdcc179d6x0991@student.devacademy.id
- **ID Dicoding**: okta_nuzulifa_KQlC

### **Catatan Akhir**:
* Pastikan file `requirements.txt` diletakkan sejajar dengan folder `dashboard` agar perintah `pip install` berjalan lancar.
* Ganti link GitHub pada bagian instalasi jika Anda sudah mengunggah proyek ini ke repositori Anda sendiri.

# Dashboard Monitoring Kualitas Udara Jakarta

Dashboard Monitoring Kualitas Udara Jakarta adalah aplikasi web interaktif untuk menampilkan kondisi kualitas udara di wilayah Jakarta. Dashboard ini menampilkan data PM2.5, suhu, kelembaban, status kualitas udara, peta lokasi pemantauan, grafik perbandingan, tren kualitas udara, ringkasan dataset, proses preprocessing, serta fitur AI sederhana berbasis aturan atau Rule-Based AI untuk memberikan prediksi dan rekomendasi kepada pengguna.

Proyek ini dikembangkan menggunakan HTML, CSS, JavaScript, Chart.js, Leaflet.js, Python, CSV dataset, dan Open-Meteo API. Dashboard ini dibuat untuk mendukung visualisasi data kualitas udara, pengolahan dataset, dan penerapan AI sederhana dalam bentuk sistem rekomendasi.

---

## Tujuan Proyek

Tujuan utama proyek ini adalah membangun dashboard monitoring kualitas udara Jakarta yang mudah dipahami, informatif, dan interaktif. Dashboard ini membantu pengguna melihat kondisi PM2.5 di beberapa lokasi Jakarta, mengetahui status kualitas udara, memahami tren data, dan memperoleh saran tindakan berdasarkan hasil prediksi AI sederhana.

Tujuan khusus proyek ini adalah:

1. Menampilkan data kualitas udara Jakarta secara visual dan interaktif.
2. Menyediakan dataset kualitas udara dalam bentuk `raw_data.csv` dan `clean_data.csv`.
3. Menampilkan ringkasan dataset seperti total data, jumlah variabel, rentang tanggal, dan status dataset.
4. Menampilkan proses preprocessing data secara sederhana.
5. Menampilkan data dalam bentuk kartu ringkasan, grafik, tabel, dan peta.
6. Menerapkan AI sederhana berbasis aturan untuk memprediksi kondisi PM2.5 keesokan hari.
7. Memberikan rekomendasi perjalanan dan tindakan berdasarkan status kualitas udara.

---

## Fitur Utama

Fitur utama pada dashboard ini meliputi:

1. Menampilkan rata-rata PM2.5 di wilayah Jakarta.
2. Menampilkan status kualitas udara: Baik, Sedang, Tidak Sehat, dan Berbahaya.
3. Menampilkan jumlah lokasi pemantauan.
4. Menampilkan suhu dan kelembaban Jakarta.
5. Menampilkan grafik perbandingan PM2.5 antar lokasi.
6. Menampilkan tren PM2.5 selama 7 hari terakhir berdasarkan lokasi terpilih.
7. Menampilkan peta sebaran kualitas udara menggunakan Leaflet.js.
8. Menampilkan tabel data lokasi pemantauan.
9. Menyediakan filter lokasi.
10. Menyediakan filter tanggal dataset.
11. Menampilkan ringkasan dataset.
12. Menampilkan ringkasan preprocessing data.
13. Menampilkan evaluasi sederhana Rule-Based AI.
14. Menampilkan informasi edukatif tentang PM2.5.
15. Menampilkan prediksi PM2.5, suhu, dan kelembaban untuk keesokan hari.
16. Menyediakan tombol tanya AI untuk saran perjalanan dan tindakan.

---

## Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| HTML | Membuat struktur halaman dashboard |
| CSS | Mengatur tampilan dashboard agar rapi dan responsif |
| JavaScript | Mengolah dataset, menampilkan grafik, peta, tabel, dan AI |
| Chart.js | Membuat grafik batang, grafik garis, dan grafik prediksi |
| Leaflet.js | Menampilkan peta interaktif Jakarta |
| OpenStreetMap | Menyediakan tampilan peta untuk Leaflet |
| Open-Meteo API | Mengambil data suhu dan kelembaban Jakarta |
| Python | Membuat dataset simulasi realistis |
| CSV | Menyimpan dataset mentah dan dataset bersih |

---

## Struktur Folder Proyek

Struktur folder proyek yang benar adalah sebagai berikut:

```bash
Dashboard-Monitoring-Kualitas-Udara-Jakarta-main/
│
├── index.html
├── style.css
├── script.js
├── generate_dataset.py
├── README.md
│
└── dataset/
    ├── raw_data.csv
    └── clean_data.csv
```

Pastikan file `index.html`, `style.css`, `script.js`, `generate_dataset.py`, `README.md`, dan folder `dataset` berada dalam satu folder utama yang sama.

Jika struktur folder salah, dashboard atau script Python dapat gagal berjalan.

---

## Penjelasan File

### 1. `index.html`

File `index.html` adalah struktur utama halaman dashboard. File ini berisi komponen utama seperti:

- Header dashboard
- Kartu ringkasan data
- Filter lokasi
- Ringkasan dataset
- Filter tanggal dataset
- Ringkasan preprocessing
- Evaluasi Rule-Based AI
- Grafik PM2.5
- Peta Jakarta
- Tabel data lokasi
- Informasi PM2.5
- Panel AI prediksi kualitas udara dan cuaca

### 2. `style.css`

File `style.css` digunakan untuk mengatur tampilan dashboard. Styling mencakup:

- Header
- Kartu ringkasan
- Filter lokasi
- Ringkasan dataset
- Filter tanggal
- Tabel preprocessing
- Evaluasi AI
- Grafik
- Peta
- Tabel data
- Panel informasi PM2.5
- Panel AI
- Tampilan responsif untuk layar kecil

### 3. `script.js`

File `script.js` berisi logika utama dashboard. File ini bertugas untuk:

- Membaca data dari `dataset/clean_data.csv`
- Mengubah data CSV menjadi data JavaScript
- Menampilkan ringkasan dataset
- Memfilter data berdasarkan tanggal
- Mengelompokkan data berdasarkan lokasi
- Menghitung rata-rata PM2.5
- Menentukan status kualitas udara
- Membuat grafik menggunakan Chart.js
- Menampilkan peta menggunakan Leaflet.js
- Menampilkan tabel data lokasi
- Mengambil data suhu dan kelembaban dari Open-Meteo API
- Menghasilkan prediksi AI berbasis aturan
- Memberikan saran perjalanan dan tindakan kepada pengguna

### 4. `generate_dataset.py`

File `generate_dataset.py` digunakan untuk membuat dataset simulasi realistis. Script ini menghasilkan data dari 15 lokasi pemantauan di Jakarta selama 60 hari.

Jumlah data yang dibuat:

```text
15 lokasi × 60 hari = 900 data
```

File yang dihasilkan:

```text
dataset/raw_data.csv
dataset/clean_data.csv
```

### 5. `dataset/raw_data.csv`

File `raw_data.csv` berisi data awal hasil generate. File ini dapat dianggap sebagai data mentah.

### 6. `dataset/clean_data.csv`

File `clean_data.csv` adalah dataset bersih yang digunakan langsung oleh dashboard. File ini dibaca oleh `script.js` untuk menampilkan grafik, peta, tabel, ringkasan dataset, filter tanggal, dan prediksi AI.

---

## Struktur Dataset

Dataset memiliki 8 variabel utama:

| Kolom | Keterangan |
|---|---|
| `date` | Tanggal data |
| `location` | Nama lokasi pemantauan |
| `pm25` | Nilai PM2.5 dalam µg/m³ |
| `temperature` | Suhu dalam derajat Celsius |
| `humidity` | Kelembaban dalam persen |
| `latitude` | Koordinat lintang lokasi |
| `longitude` | Koordinat bujur lokasi |
| `status` | Kategori kualitas udara |

Contoh isi dataset:

```csv
date,location,pm25,temperature,humidity,latitude,longitude,status
2026-05-01,Bundaran HI,57.18,28.1,84.5,-6.195,106.823,Tidak Sehat
2026-05-01,Kelapa Gading,48.16,30.8,76.0,-6.158,106.905,Tidak Sehat
2026-05-01,Jagakarsa,42.93,30.6,66.1,-6.334,106.821,Tidak Sehat
```

---

## Kategori Kualitas Udara PM2.5

Dashboard menggunakan kategori PM2.5 sederhana sebagai berikut:

| Nilai PM2.5 | Status | Makna |
|---|---|---|
| 0 - 15 | Baik | Aman untuk aktivitas luar ruangan |
| 16 - 35 | Sedang | Orang sensitif perlu berhati-hati |
| 36 - 75 | Tidak Sehat | Disarankan memakai masker dan mengurangi aktivitas luar ruangan |
| 76+ | Berbahaya | Hindari aktivitas luar ruangan terlalu lama |

---

## Preprocessing Data

Preprocessing adalah proses menyiapkan data sebelum ditampilkan di dashboard. Pada proyek ini, preprocessing dilakukan dengan beberapa langkah:

1. Membuat data berdasarkan lokasi dan tanggal.
2. Memastikan nilai PM2.5 berupa angka.
3. Memastikan suhu dan kelembaban berupa angka.
4. Menambahkan label status kualitas udara berdasarkan nilai PM2.5.
5. Memastikan setiap data memiliki latitude dan longitude.
6. Menyimpan data hasil olahan ke dalam `clean_data.csv`.

Ringkasan preprocessing yang ditampilkan di dashboard:

| Proses | Hasil |
|---|---|
| Missing value handling | Completed |
| PM2.5 numeric conversion | Completed |
| Status labeling | Completed |
| Outlier checking | Completed |
| Clean records | 900 rows |

---

## Rule-Based AI

Fitur AI pada dashboard ini menggunakan pendekatan Rule-Based AI. Sistem tidak menggunakan proses training machine learning, tetapi menggunakan aturan sederhana untuk menghasilkan prediksi dan rekomendasi.

Input AI:

- Rata-rata PM2.5
- Suhu terkini
- Kelembaban terkini

Rumus prediksi PM2.5:

```text
predicted_PM25 = average_PM25 + humidity_factor - temperature_factor
```

Aturan yang digunakan:

```text
Jika kelembaban > 80%, humidity_factor = 4
Jika kelembaban <= 80%, humidity_factor = 2

Jika suhu > 32°C, temperature_factor = 1
Jika suhu <= 32°C, temperature_factor = 0
```

Prediksi suhu:

```text
predicted_temperature = current_temperature + 0.5
```

Prediksi kelembaban:

```text
predicted_humidity = current_humidity + 2
```

Nilai kelembaban maksimum dibatasi sampai 100%.

---

## Evaluasi Rule-Based AI

Evaluasi sederhana yang ditampilkan di dashboard:

| Evaluasi | Keterangan |
|---|---|
| Rule Coverage | Semua kategori PM2.5 memiliki aturan |
| Recommendation Consistency | Rekomendasi sesuai status PM2.5 |
| Black-Box Testing | Fungsi utama dashboard berjalan |

Status evaluasi yang ditampilkan:

```text
Rule Coverage: 100%
Recommendation Consistency: Passed
Black-Box Testing: Passed
```

---

## Cara Menjalankan Proyek di VS Code

### 1. Buka Folder Proyek

Buka VS Code, lalu pilih:

```text
File → Open Folder
```

Pilih folder:

```text
Dashboard-Monitoring-Kualitas-Udara-Jakarta-main
```

Pastikan file berikut terlihat di Explorer VS Code:

```text
index.html
style.css
script.js
generate_dataset.py
README.md
dataset/
```

### 2. Install Live Server

Jika belum ada Live Server:

1. Buka menu Extensions.
2. Cari `Live Server`.
3. Install extension dari Ritwick Dey.
4. Setelah terpasang, buka `index.html`.
5. Klik kanan.
6. Pilih `Open with Live Server`.

Dashboard akan terbuka di browser, biasanya dengan alamat:

```text
http://127.0.0.1:5500/index.html
```

Jangan membuka `index.html` dengan double click langsung dari folder, karena pembacaan file CSV bisa bermasalah.

---

## Cara Membuat Dataset

Jika folder `dataset` belum ada, buat terlebih dahulu:

```bash
mkdir dataset
```

Lalu jalankan script Python:

```bash
python generate_dataset.py
```

Jika berhasil, terminal akan menampilkan:

```text
Dataset berhasil dibuat.
Total data: 900
File: dataset/raw_data.csv
File: dataset/clean_data.csv
```

---

## Cara Memperbaiki Error `No such file or directory`

Jika muncul error seperti ini:

```text
can't open file 'generate_dataset.py': [Errno 2] No such file or directory
```

Artinya terminal sedang berada di folder yang salah atau file `generate_dataset.py` belum ada di folder tersebut.

Solusi:

1. Cek isi folder dengan perintah:

```bash
dir
```

2. Pastikan ada file:

```text
generate_dataset.py
```

3. Jika tidak ada, pindah ke folder proyek yang benar. Contoh:

```bash
cd "D:\Semester 4\Dashboard-Monitoring-Kualitas-Udara-Jakarta-main"
```

4. Jalankan lagi:

```bash
python generate_dataset.py
```

5. Pastikan nama file benar:

```text
generate_dataset.py
```

Bukan:

```text
generate_dataset.py.txt
```

---

## Cara Menambahkan Data Baru ke Dataset

Jika ingin menambahkan data baru, buka file:

```text
dataset/clean_data.csv
```

Tambahkan baris baru dengan format yang sama:

```csv
date,location,pm25,temperature,humidity,latitude,longitude,status
```

Contoh data baru:

```csv
2026-06-30,Bundaran HI,61.5,30.2,82.0,-6.195,106.823,Tidak Sehat
```

Setelah menambahkan data:

1. Simpan file `clean_data.csv`.
2. Tunggu sekitar 15 detik.
3. Dashboard akan membaca ulang dataset.
4. Atau tekan `Ctrl + F5` di browser.

Jika data baru berhasil terbaca, jumlah total data akan bertambah.

Contoh:

```text
Total Data: 901
```

---

## Cara Memastikan Dataset Terbaca di Dashboard

Buka dashboard melalui Live Server, lalu lihat bagian:

```text
Ringkasan Dataset
```

Jika berhasil, akan muncul:

```text
Total Data: 900
Jumlah Variabel: 8
Rentang Tanggal: 2026-05-01 s.d. 2026-06-29
Status Dataset: Clean Data
```

Jika data baru ditambahkan, angka pada `Total Data` akan berubah.

---

## Cara Mengecek Error JavaScript

Jika dashboard tidak berubah atau data tidak tampil:

1. Buka browser.
2. Tekan `F12`.
3. Pilih tab `Console`.
4. Lihat apakah ada error merah.

Jika script berjalan benar, console akan menampilkan:

```text
SCRIPT DATASET CSV SUDAH JALAN
Dataset berhasil dimuat: 900 baris
```

Jika muncul error:

```text
File dataset tidak ditemukan
```

berarti file `clean_data.csv` belum berada di folder:

```text
dataset/clean_data.csv
```

Jika muncul error tentang `addEventListener`, biasanya elemen HTML belum ada atau id di HTML berbeda dengan id yang dipanggil di `script.js`.

---

## Alur Kerja Sistem

Alur kerja dashboard adalah sebagai berikut:

```text
Dataset CSV → JavaScript Processing → Preprocessing Summary → Dashboard Visualization → Rule-Based AI Prediction
```

Penjelasan alur:

1. Data dibuat menggunakan `generate_dataset.py`.
2. Data disimpan ke dalam `raw_data.csv` dan `clean_data.csv`.
3. Dashboard membaca `clean_data.csv`.
4. JavaScript mengubah CSV menjadi data objek.
5. Data dikelompokkan berdasarkan lokasi.
6. Sistem menghitung rata-rata PM2.5.
7. Sistem menentukan status kualitas udara.
8. Data ditampilkan dalam kartu, grafik, peta, dan tabel.
9. Sistem menjalankan prediksi AI berbasis aturan.
10. Pengguna dapat melihat rekomendasi tindakan.

---

## Cara Membaca Dashboard

### 1. Kartu Ringkasan

Menampilkan:

- Rata-rata PM2.5
- Status udara
- Jumlah lokasi
- Suhu Jakarta
- Kelembaban

### 2. Filter Lokasi

Digunakan untuk memilih lokasi tertentu, misalnya:

- Bundaran HI
- Kelapa Gading
- Senayan
- Kuningan

### 3. Ringkasan Dataset

Menampilkan:

- Total data
- Jumlah variabel
- Rentang tanggal
- Status dataset

### 4. Filter Tanggal Dataset

Digunakan untuk memilih data berdasarkan tanggal awal dan tanggal akhir.

### 5. Preprocessing Summary

Menampilkan informasi bahwa data sudah melalui proses pembersihan dan transformasi.

### 6. Rule-Based AI Evaluation

Menampilkan evaluasi sederhana dari aturan AI.

### 7. Grafik PM2.5

Menampilkan perbandingan PM2.5 antar lokasi dan tren PM2.5 tujuh hari.

### 8. Peta Sebaran

Menampilkan lokasi pemantauan kualitas udara di Jakarta.

### 9. Tabel Data Lokasi

Menampilkan nilai PM2.5 dan status setiap lokasi.

### 10. AI Prediksi

Menampilkan prediksi PM2.5, suhu, kelembaban, dan rekomendasi tindakan.

---

## Catatan Penting

1. Gunakan Live Server untuk menjalankan dashboard.
2. Jangan membuka `index.html` dengan double click langsung dari folder.
3. Pastikan folder `dataset` berada satu folder dengan `index.html`.
4. Pastikan file `clean_data.csv` berada di dalam folder `dataset`.
5. Jika dashboard belum berubah, tekan `Ctrl + F5`.
6. Jika masih belum berubah, cek tab `Console` di browser.
7. Jika terminal tidak menemukan `generate_dataset.py`, berarti terminal sedang berada di folder yang salah.
8. Jika data baru ditambahkan ke `clean_data.csv`, simpan file dan tunggu sekitar 15 detik.
9. Dashboard membaca ulang dataset secara otomatis sesuai pengaturan di `script.js`.

---

## Kesimpulan

Dashboard Monitoring Kualitas Udara Jakarta ini dapat membantu pengguna memahami kondisi udara Jakarta secara interaktif. Dengan dukungan dataset CSV, preprocessing, visualisasi grafik, peta, tabel, dan Rule-Based AI, dashboard ini tidak hanya menampilkan data kualitas udara, tetapi juga memberikan informasi, prediksi, dan rekomendasi yang mudah dipahami.

Proyek ini masih dapat dikembangkan lebih lanjut dengan menambahkan database, backend API, data historis real-time, machine learning, notifikasi otomatis, dan validasi prediksi terhadap data aktual.

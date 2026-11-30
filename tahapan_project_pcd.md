# Panduan Pengerjaan Project Pengolahan Citra Digital (PCD)
**Program Studi Informatika — Fakultas Teknologi Informasi dan Sains Data (FATISDA)**  
**Universitas Sebelas Maret (UNS)**

---

## Informasi Kelompok & Topik
* **Kelompok:** 1
* **Anggota Tim:**
  1. Daffa Arkhan Aditama
  2. Rizal Arief Zuhdi
  3. Muhammad Ihsaan Al Fikri
* **Tema Utama:** *Image Sharpening* / Penajaman Citra (Materi Pertemuan 6 — Ranah Spasial)
* **Judul Fix:** *Analisis Perbandingan Metode Laplacian Filtering, Unsharp Masking, dan Highboost Filtering untuk Penajaman Citra Kawah Bulan*

---

## Pemetaan Target Rubrik Penilaian
Berdasarkan dokumen ketentuan *Project Mata Kuliah Pengolahan Citra Digital*, berikut target yang harus dipenuhi pada setiap aspek penilaian:

| Aspek Penilaian | Bobot | Target Implementasi Kelompok 1 |
| :--- | :---: | :--- |
| **Masalah dan Data** | 15% | Judul spesifik, masalah kaburnya detail kawah bulan dijelaskan jelas, tujuan terukur, dan sumber dataset publik (NASA LRO / Kaggle) dicantumkan lengkap. |
| **Metode dan Implementasi** | 30% | Menggunakan metode spasial non-*deep learning* (Laplacian, Unsharp Masking, Highboost), dilengkapi formulasi matematis dan diagram alur (*flowchart*). |
| **Eksperimen dan Analisis** | 30% | Membandingkan metode dengan metrik terukur (PSNR, SSIM, *Variance of Laplacian*, *Average Gradient*) serta menganalisis kasus kegagalan (*over-sharpening* & *noise*). |
| **Laporan dan Berkas** | 15% | Laporan PDF tersusun rapi sesuai format A–I, dilengkapi visualisasi *zoom-in* ROI, grafik profil intensitas, dan paket `.zip` berisi *notebook* + dataset. |
| **Presentasi dan Penguasaan** | 10% | Demo program berjalan lancar, pemahaman rumus konvolusi kuat, dan pembagian kontribusi tiap anggota terbukti jelas. |

---

## Tahapan Pengerjaan Proyek

### Tahap 1: Penentuan Masalah, Metode, dan Metrik Evaluasi
1. **Rumusan Masalah:**
   * Citra permukaan dan kawah bulan sering mengalami penurunan ketajaman (*blur*) akibat gangguan atmosferik (pada pengamatan teleskop bumi) maupun keterbatasan optik sensor.
   * Penurunan ketajaman membuat batas bibir kawah (*crater rim*), bayangan dinding kawah, dan struktur kawah mikro sulit diamati secara visual.
2. **Metode yang Dibandingkan (Minimal 2, Disarankan 3 Metode):**
   * **Laplacian Filtering (Turunan Kedua):** Menggunakan kernel konvolusi $3 \times 3$ (varian 4-tetangga dan 8-tetangga) untuk menonjolkan perubahan intensitas mendadak pada tepi kawah:
     $$g(x,y) = f(x,y) + c \left[ \nabla^2 f(x,y) \right]$$
   * **Unsharp Masking ($k = 1$):** Mengurangi citra input $f(x,y)$ dengan citra hasil *Gaussian smoothing* $\bar{f}(x,y)$ untuk mengekstrak *mask* tepi $g_{\text{mask}}(x,y)$:
     $$g_{\text{mask}}(x,y) = f(x,y) - \bar{f}(x,y)$$
     $$g(x,y) = f(x,y) + 1 \cdot g_{\text{mask}}(x,y)$$
   * **Highboost Filtering ($k > 1$):** Memperkuat kontribusi *mask* tepi dengan faktor pengali $k$ (misalnya $k = 1.5$ dan $k = 2.5$) untuk memperjelas kawah kecil ber kontras rendah:
     $$g(x,y) = f(x,y) + k \cdot g_{\text{mask}}(x,y)$$
3. **Skenario & Metrik Evaluasi:**
   * **Skenario 1 — Uji Degradasi Terkontrol (*Full-Reference*):** Citra kawah bulan tajam diberi *Gaussian Blur* sintetis ($\sigma = 1.5$), lalu ditajamkan kembali dan diukur terhadap citra asli menggunakan **PSNR** (*Peak Signal-to-Noise Ratio*) dan **SSIM** (*Structural Similarity Index*).
   * **Skenario 2 — Uji Ketajaman Langsung (*No-Reference*):** Mengukur peningkatan ketajaman pada citra hasil menggunakan **Variance of Laplacian** dan **Average Gradient** (semakin tinggi nilai gradien tepi, semakin tegas struktur kawahnya).

---

### Tahap 2: Pengumpulan dan Kurasi Dataset
* **Target Jumlah Data:** 15–30 citra kawah bulan.
* **Sumber Dataset:**
  * *NASA Lunar Reconnaissance Orbiter (LRO) / NASA Image and Video Library* (kata kunci: `Lunar Crater`, `Tycho Crater`, `Copernicus Crater`).
  * *Kaggle Public Dataset* (kata kunci: `Lunar Crater Detection` atau `Moon Surface Craters`).
  * *(Opsional)* 2–3 foto permukaan bulan hasil tangkapan kamera pribadi sebagai studi kasus citra *real-world* dengan *blur* atmosferik.
* **Struktur Folder Proyek:**
  ```text
  Project_PCD_Kelompok1/
  ├── dataset/
  │   ├── raw/              # Citra kawah bulan asli dari NASA/Kaggle
  │   └── blurred/          # Citra hasil degradasi Gaussian blur untuk uji PSNR/SSIM
  ├── output/
  │   ├── sharpened/        # Hasil keluaran tiap metode
  │   └── figures/          # Grafik perbandingan, ROI zoom, dan intensity profile
  ├── main_sharpening.ipynb # Source code utama (Jupyter Notebook / Google Colab)
  └── Laporan_PCD_Kel1.pdf  # Dokumen laporan akhir
  ```

---

### Tahap 3: Implementasi Program di Python
Gunakan pustaka standar pengolahan citra (`numpy`, `opencv-python`, `scikit-image`, `matplotlib`, `pandas`) tanpa *deep learning*:

1. **Preprocessing Citra:**
   * Konversi citra ke skala keabuan (*grayscale*, rentang intensitas $0 - 255$).
   * Normalisasi resolusi (misalnya $512 \times 512$ piksel) agar kernel konvolusi bekerja konsisten di seluruh sampel.
2. **Implementasi Kernel & Filtering:**
   * Bangun operasi konvolusi spasial untuk **Laplacian (4-tetangga & 8-tetangga)**, **Unsharp Masking**, dan **Highboost Filtering** (variasi $k \in \{1.5, 2.0, 3.5\}$).
   * Pastikan dilakukan *clipping* nilai piksel ke rentang $[0, 255]$ (`np.clip`) sebelum dikonversi kembali ke `uint8`.
3. **Pembuatan Visualisasi Analisis:**
   * **Grid Perbandingan Citra:** Menampilkan *Original | Blurred | Laplacian | Unsharp Masking | Highboost* secara berdampingan.
   * **Zoom-In ROI (*Region of Interest*):** Memperbesar area bibir kawah tertentu untuk melihat ketegasan batas tepi.
   * **Intensity Profile 1D:** Plot grafik nilai intensitas piksel sepanjang satu garis melintang di atas kawah untuk membuktikan perubahan kemiringan gradien tepi.
   * **Analisis Kegagalan (*Failure Analysis*):** Uji nilai $k$ ekstrem (misal $k = 4.0$) untuk menunjukkan munculnya *ringing artifact* (efek halo putih di sekitar tepi kawah) serta penguatan *noise* bintik di area bayangan gelap.

---

### Tahap 4: Pembagian Tugas Anggota Tim
Pembagian peran berikut disusun agar seluruh anggota memiliki kontribusi teknis yang dapat dipertanggungjawabkan pada halaman kontribusi laporan maupun sesi tanya jawab presentasi:

| Nama Anggota | Peran & Tanggung Jawab Utama | Output / Bukti Kerja |
| :--- | :--- | :--- |
| **Daffa Arkhan Aditama** | Perancangan arsitektur program Python, implementasi algoritma *Unsharp Masking* & *Highboost Filtering*, serta otomatisasi perhitungan metrik (PSNR, SSIM, *Variance of Laplacian*). | Modul fungsi penajaman, tabel rekapitulasi metrik kuantitatif (`.csv`/grafik). |
| **Rizal Arief Zuhdi** | Kurasi dan *preprocessing* dataset citra kawah bulan, implementasi algoritma *Laplacian Filtering* (4 & 8 tetangga), serta pembuatan visualisasi *ROI Zoom* dan *Intensity Profile*. | Folder `dataset/` terkurasi, modul Laplacian, gambar visualisasi perbandingan. |
| **Muhammad Ihsaan Al Fikri** | Penyusunan *Flowchart* sistem, penulisan formulasi matematis dan analisis hasil/kegagalan pada Laporan PDF, serta pengemasan berkas `.zip` dan *slide* presentasi. | Dokumen `Laporan_PCD_Kel1.pdf`, diagram alur, *slide* presentasi UAS. |

---

### Tahap 5: Checklist Berkas Pengumpulan Akhir
Pastikan seluruh komponen wajib berikut lengkap sebelum dikumpulkan:

- [ ] **1. Laporan PDF (`Laporan_PCD_Kel1.pdf`)** memuat lengkap:
  - [ ] a. Halaman Cover (Judul, Logo UNS, Identitas Kelompok 1)
  - [ ] b. Latar Belakang
  - [ ] c. Rumusan Masalah
  - [ ] d. Tujuan
  - [ ] e. Diagram Alur (*Flowchart*)
  - [ ] f. Metode (Penjelasan & persamaan matematis Laplacian, Unsharp Masking, Highboost)
  - [ ] g. Hasil dan Pembahasan (Tabel metrik, visualisasi gambar, analisis perbandingan & kegagalan)
  - [ ] h. Kesimpulan
  - [ ] i. Halaman Kontribusi Anggota
- [ ] **2. Arsip `.zip` / `.rar` (`Project_PCD_Kelompok1.zip`)** memuat:
  - [ ] a. *Source Code* / *Jupyter Notebook* (`.ipynb` / `.py`) yang sudah dijalankan lengkap dengan *output*-nya
  - [ ] b. Dataset citra kawah bulan beserta file teks tautan sumber dataset publik
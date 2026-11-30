# Analisis Perbandingan Laplacian Filtering, Unsharp Masking, dan Highboost Filtering untuk Penajaman Citra Kawah Bulan

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5.x-5C3EE8?logo=opencv&logoColor=white)
![scikit-image](https://img.shields.io/badge/scikit--image-0.26-F7931E)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![Status](https://img.shields.io/badge/status-academic%20project-blue)

Proyek akhir mata kuliah **Pengolahan Citra Digital** — Program Studi Informatika, Fakultas Teknologi Informasi dan Sains Data (FATISDA), Universitas Sebelas Maret.

Repositori ini membandingkan tiga metode penajaman citra pada ranah spasial — **Laplacian Filtering**, **Unsharp Masking**, dan **Highboost Filtering** — untuk memperjelas struktur permukaan dan bibir kawah pada citra Bulan, baik secara kuantitatif (PSNR, SSIM, Variance of Laplacian, Average Gradient) maupun visual (grid perbandingan, ROI zoom, dan profil intensitas 1D).

---

## Daftar Isi

- [Latar Belakang](#latar-belakang)
- [Tujuan](#tujuan)
- [Metode](#metode)
- [Dataset](#dataset)
- [Metrik Evaluasi](#metrik-evaluasi)
- [Struktur Repositori](#struktur-repositori)
- [Instalasi](#instalasi)
- [Cara Menjalankan](#cara-menjalankan)
- [Hasil](#hasil)
- [Visualisasi](#visualisasi)
- [Tim](#tim)
- [Referensi](#referensi)

---

## Latar Belakang

Citra permukaan Bulan yang diperoleh dari teleskop bumi maupun sensor orbit sering mengalami penurunan ketajaman (*blur*) akibat turbulensi atmosfer dan keterbatasan optik sensor. Akibatnya, bibir kawah (*crater rim*), bayangan dinding kawah, dan struktur kawah mikro sulit diamati secara visual.

Penajaman pada ranah spasial dapat memperjelas tepi tersebut tanpa memerlukan model *deep learning*, sehingga cocok untuk citra dengan jumlah sampel terbatas. Namun, penguatan tepi yang berlebihan berpotensi menimbulkan *halo*, *ringing*, dan penguatan *noise*.

## Tujuan

1. Mengimplementasikan Laplacian Filtering (4 dan 8 tetangga), Unsharp Masking, dan Highboost Filtering pada citra kawah Bulan.
2. Mengukur kualitas hasil penajaman secara *full-reference* (PSNR, SSIM) dan *no-reference* (Variance of Laplacian, Average Gradient).
3. Menganalisis pengaruh faktor penguat `k` pada Highboost Filtering serta titik munculnya artefak visual.

---

## Metode

Seluruh operasi dilakukan pada citra grayscale dengan rentang intensitas 0–255 dan hasil *clipping* `np.clip(x, 0, 255)` sebelum dikonversi ke `uint8`.

| Metode | Formulasi | Parameter |
| :--- | :--- | :--- |
| **Laplacian Filtering** | `g(x,y) = f(x,y) + c · ∇²f(x,y)` | kernel 4-tetangga dan 8-tetangga, `c = 1` |
| **Unsharp Masking** | `g = f + 1 · (f − f̄)` | Gaussian blur σ = 1.0, kernel 5×5 |
| **Highboost Filtering** | `g = f + k · (f − f̄)` | `k ∈ {1.5, 2.0, 2.5}`; `k` ekstrem 3.0–5.0 untuk uji kegagalan |

Kernel Laplacian yang digunakan:

```text
4-tetangga          8-tetangga
 0  -1   0          -1  -1  -1
-1   4  -1          -1   8  -1
 0  -1   0          -1  -1  -1
```

## Dataset

- **Sumber publik:** [NASA Moonscapes Image Gallery](https://science.nasa.gov/moon/image-galleries/moonscapes/) dan [NASA Image and Video Library](https://images.nasa.gov) (LRO, Apollo, Hubble).
- **31 citra terkurasi** pada `dataset/curated/`; **14 citra** digunakan pada eksperimen utama karena mewakili variasi kawah besar, kawah kecil, kontras rendah, dan area bayangan.
- **Degradasi terkontrol:** setiap citra diberi Gaussian blur sintetis (σ = 1.5) sebagai input penajaman, sehingga kualitas dapat diukur terhadap citra asli.

Folder dataset:

```text
dataset/
├── raw/        # unduhan mentah dari NASA (termasuk file yang tidak terpakai)
├── curated/    # citra terpilih, dinamai deskriptif  ← sumber utama
└── blurred/    # pasangan *_orig.png dan *_blur.png (σ = 1.5)
```

## Metrik Evaluasi

| Jenis | Metrik | Interpretasi |
| :--- | :--- | :--- |
| Full-reference | **PSNR** | Semakin tinggi semakin mirip citra acuan (dB) |
| Full-reference | **SSIM** | Semakin mendekati 1 semakin baik secara struktural |
| No-reference | **Variance of Laplacian** | Semakin tinggi semakin tajam/bervariasi tepinya |
| No-reference | **Average Gradient** | Semakin tinggi semakin tegas gradien tepi |

PSNR dan SSIM dihitung terhadap citra asli (`*_orig.png`), bukan terhadap citra blurred.

---

## Struktur Repositori

```text
Image-sharpening-of-lunar-craters/
├── main_sharpening.ipynb            # notebook utama (dapat dijalankan di Colab)
├── main_sharpening_executed.ipynb   # notebook dengan output eksekusi lengkap
├── download_nasa_moonscapes.py      # unduh citra dari galeri NASA
├── curate_dataset.py                # seleksi & penamaan ulang citra
├── create_blurred_dataset.py        # buat pasangan orig/blur (σ = 1.5)
├── make_report_figures.py           # Gambar 3.2 (grid + ROI)
├── make_k_sweep.py                  # Gambar 3.5 (kurva PSNR/SSIM vs k)
├── make_failure_figure.py           # Gambar 3.6 (halo & noise)
├── requirements.txt
├── dataset/
│   ├── raw/                         # unduhan mentah NASA
│   ├── curated/                     # 31 citra terkurasi
│   └── blurred/                     # 62 file (orig + blur)
└── output/
    ├── sharpened/                   # hasil tiap metode per citra
    ├── figures/                     # grid, ROI, profil, kurva, kegagalan
    └── metrics/                     # metrics_summary.csv, k_sweep.csv, dll.
```

## Instalasi

Prasyarat: Python 3.x dan pip.

```bash
git clone https://github.com/rxl2-wqwq/Image-sharpening-of-lunar-craters.git
cd Image-sharpening-of-lunar-craters
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
pip install -r requirements.txt
```

## Cara Menjalankan

### Opsi 1 — Google Colab (utama)

Notebook `main_sharpening.ipynb` dapat dijalankan langsung di Google Colab; seluruh dependensi inti sudah tersedia, hanya `opencv-python-headless` dan `scikit-image` yang perlu dipasang.

1. Buka [Google Colab](https://colab.research.google.com/), lalu unggah `main_sharpening.ipynb` (atau buka dari GitHub: *File → Open notebook → GitHub*).
2. Siapkan dataset di `/content` dengan menjaga struktur folder:
   - unggah folder `dataset/` secara langsung, **atau**
   - mount Google Drive berisi folder proyek, lalu `cd` ke direktori tersebut.
3. Pasang dependensi tambahan:

   ```bash
   pip install opencv-python-headless scikit-image
   ```

4. Jalankan seluruh sel dari atas ke bawah (*Runtime → Run all*). Hasil tersimpan di `/content/output/`.

> Notebook memakai path relatif (`dataset/blurred`, `output/...`), sehingga folder kerja harus berada di root proyek.

### Opsi 2 — Jupyter Notebook (lokal)

Selesaikan langkah pada bagian [Instalasi](#instalasi), lalu:

```bash
jupyter notebook main_sharpening.ipynb
```

Jalankan sel dari atas ke bawah. Notebook mencakup implementasi metode, perhitungan metrik, grid perbandingan, ROI zoom, profil intensitas, analisis kegagalan, dan ekspor visualisasi untuk seluruh citra.

### Opsi 3 — Script pembuat gambar laporan

Setelah notebook dijalankan (folder `output/sharpened/` dan `output/metrics/` terisi):

```bash
python make_report_figures.py   # fig_3_2a, fig_3_2b, dan versi ROI
python make_k_sweep.py          # fig_3_5_k_sweep, fig_3_5_halo_roi, k_sweep.csv
python make_failure_figure.py   # fig_3_6_failure_visual
```

Urutan reproduksi dataset dari nol:

```bash
python download_nasa_moonscapes.py   # butuh koneksi internet
python curate_dataset.py
python create_blurred_dataset.py
jupyter notebook main_sharpening.ipynb
```

---

## Hasil

Rata-rata 14 citra kawah Bulan (semua metode, `k` sesuai tabel):

| Metode | PSNR (dB) | SSIM | Var. Laplacian | Avg. Gradient |
| :--- | ---: | ---: | ---: | ---: |
| Unsharp Masking | 27.070 | 0.735 | 32.90 | 34.90 |
| Highboost k = 1.5 | 27.365 | 0.751 | 45.53 | 37.21 |
| Highboost k = 2.0 | 27.644 | 0.765 | 58.18 | 39.55 |
| Highboost k = 2.5 | 27.885 | 0.777 | 75.46 | 41.98 |
| Laplacian 4-tetangga | 27.925 | 0.778 | 115.20 | 41.78 |
| **Laplacian 8-tetangga** | **28.335** | **0.828** | **332.36** | **65.35** |

**Temuan utama:**

- Laplacian 8-tetangga unggul pada seluruh metrik full-reference, tetapi nilai Variance of Laplacian yang jauh lebih tinggi (332 vs 33 pada Unsharp) menandakan respons tepi yang sangat agresif dan rawan artefak.
- Unsharp Masking paling konservatif; Highboost menawarkan keseimbangan antara ketegasan dan kestabilan.
- Sapuan `k` (1.0–8.0) menunjukkan PSNR memuncak pada **k = 5.0** (28.47 dB) dan SSIM mendatar pada **k ≈ 6.75**, sementara halo mulai terlihat secara visual pada **k ≈ 3.0**. Artinya metrik full-reference saja tidak cukup untuk menentukan batas penajaman.

Detail per citra tersedia di `output/metrics/metrics_summary.csv`, sedangkan ringkasan mean/std ada di `output/metrics/final_summary_for_report.csv`.

## Visualisasi

| Gambar | Berkas | Keterangan |
| :--- | :--- | :--- |
| Grid + ROI perbandingan | `output/figures/fig_3_2a_tycho_crater_terrestrial.png`, `fig_3_2b_pierazzo_crater.png` | 5 metode (+ blurred), baris kedua berupa ROI bibir kawah |
| ROI pembesaran | `output/figures/fig_3_2a_roi_*.png`, `fig_3_2b_roi_*.png` | ROI 6× pada koordinat yang sama untuk semua metode |
| Profil intensitas 1D | `output/figures/profile_tycho_crater_terrestrial.png` | Transisi intensitas melintasi bibir kawah (baris y = 473) |
| Kurva sapuan k | `output/figures/fig_3_5_k_sweep.png` | PSNR & SSIM terhadap `k` (rata-rata ± std) |
| Halo per nilai k | `output/figures/fig_3_5_halo_roi.png` | Perbesaran ROI pada k = 1.5–5.0 |
| Kegagalan visual | `output/figures/fig_3_6_failure_visual.png` | Halo di bibir kawah dan penguatan tekstur di area bayangan |
| Grafik metrik | `output/figures/metrics_psnr_ssim_bar.png`, `metrics_noref_bar.png` | Perbandingan antar-metode |

<img src="output/figures/fig_3_2a_tycho_crater_terrestrial.png" alt="Perbandingan metode penajaman pada kawah Tycho" width="900">

*Perbandingan Original, Blurred, Laplacian 8-tetangga, Unsharp Masking, dan Highboost k = 2.0 pada kawah Tycho; baris bawah adalah ROI 4× pada bibir kawah.*

## Tim

**Kelompok 1** — Pengolahan Citra Digital, Semester 5 (2026/2027)

| Nama | NIM | Peran |
| :--- | :--- | :--- |
| **Daffa Arkhan Aditama** | L0324010 | Arsitektur program, implementasi Unsharp Masking & Highboost Filtering, perhitungan metrik |
| **Rizal Arief Zuhdi** | L0324031 | Kurasi & preprocessing dataset, implementasi Laplacian 4/8 tetangga, visualisasi ROI dan profil intensitas |
| **Muhammad Ihsaan Al Fikri** | L0324024 | Diagram alur, formulasi matematis, analisis hasil & kegagalan, penyusunan laporan dan presentasi |

## Referensi

1. Qiu, Y. dkk. (2026). *High-resolution lunar crater detection and chronology estimation through generative enhancement and redundancy filtering.* Signal Processing: Image Communication.
2. Santoso, S., Setiadi, D. R. I. M., & Pramunendar, R. A. (2025). *Comparative No-Reference Evaluation of Classical Image Sharpening Techniques under Varying Degradation Conditions.* JAIC, 9(6).
3. Hidayat, J. dkk. (2025). *Parameter Optimization of CLAHE Method and Unsharp Mask Filter for Historic Image Quality Improvement.* JCoSITTE, 6(2).
4. Rajagukguk, A. L. (2022). *Kombinasi Metode Unsharp Masking dan Filter High Boost dalam Meningkatkan Kualitas Video Call.* JIMAT, 2(4).
5. Shi, Z. dkk. (2021). *Unsharp Mask Guided Filtering.* IEEE Transactions on Image Processing.
6. Mohammad, N. I. S. (2025). *Hierarchical Spatial Algorithms for High-Resolution Image Quantization and Feature Extraction.* arXiv:2510.08449.

---

> Proyek ini dibuat untuk keperluan akademik mata kuliah Pengolahan Citra Digital, Universitas Sebelas Maret. Citra Bulan berasal dari sumber publik NASA dan digunakan hanya untuk kepentingan penelitian/pembelajaran.

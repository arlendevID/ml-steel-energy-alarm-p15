# Paket Pengumpulan Tugas 15 — Machine Learning

**Nama:** Arlen Prima Dinova | **NIM:** `241730003` | **Kelas:** `5 INF A`  
**Proyek:** Klasifikasi Konsumsi Energi Tinggi pada Industri Baja dengan Ambang Berbasis Biaya  
**Dataset:** `Steel_industry_data.csv` (UCI, DOI `10.24432/C52G8C`, CC BY 4.0)  
**Artikel:** `Artikel_JTIM_Arlen_Prima_Dinova.docx` — **Submitted** (JTIM Polinema, ID Manuskrip `#12378`, 24 Desember 2026; bukti lokal di `UAS Pembelajaran Mesin/bukti-submit/`)  
**Repositori & Live Demo:** https://github.com/arlendevID/ml-steel-energy-alarm-p15 · https://arlendevid.github.io/ml-steel-energy-alarm-p15/

## Isi Folder `P15_Final/`

1. `241730003_Arlen_Prima_Dinova_P15_TugasML.ipynb` — Notebook Tugas 15 lengkap (dieksekusi berurutan, 0 error, memuat tabel dan 6 grafik tertanam).
2. `241730003_Arlen_Prima_Dinova_Presentasi_P15.pdf` — Slide presentasi (10 halaman, estimasi 7 menit 25 detik).
3. `241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf` — Lembar peer review yang telah diisi oleh **Ahmad Fahmirifa Fahrurozi (`241730025`)**.
4. `Panduan_Latihan_Arlen.pdf` — Panduan narasi 10 slide, alur demo 3 menit, ringkasan 10 tanya jawab, dan checklist seusai sesi (2 halaman A4).
5. `Pitch_60_detik.pdf` — Naskah elevator pitch 60 detik (1 halaman A4).
6. `Rencana_revisi_artikel.pdf` — Daftar prioritas revisi artikel P1–P5, ringkasan peer review `LT-06`, dan keputusan tindak lanjut (1 halaman A4).
7. `Demo_Alarm_Energi_Baja.html` — Demo interaktif prediksi 6.240 slot uji terkunci (berjalan *offline* di browser).
8. `Simulasi_Operator_Pabrik.html` — Simulasi kapasitas inspeksi dan sensitivitas ambang OOF (berjalan *offline* di browser).
9. `Naskah_Demo_P15.md` — Panduan langkah demo 3 menit beserta rencana cadangan *offline*.
10. `demo_p15.py` — Skrip demo CLI ringan (hanya `pandas` dan pustaka standar).
11. `Log_Telaah_P15.csv` — Log telaah terpadu (`LT-01`–`LT-07`).
12. `README_P15.md` — Ringkasan isi folder dan cara menjalankan demo.
13. `assets/` — Salinan grafik eksperimen `G01_cv.png` s.d. `G06_kelompok_error.png`.

## Cara Menjalankan Demo Singkat

- **Via browser (*offline*):** buka `Demo_Alarm_Energi_Baja.html` atau `Simulasi_Operator_Pabrik.html`.
- **Via browser (*online*):** buka https://arlendevid.github.io/ml-steel-energy-alarm-p15/.
- **Via terminal:** jalankan dari folder root proyek:
  ```powershell
  python P15_Final/demo_p15.py --ringkasan
  python P15_Final/demo_p15.py --demo-default --tampilkan-gagal
  python P15_Final/demo_p15.py --harian 2018-10-29
  ```
- **Notebook:** buka `241730003_Arlen_Prima_Dinova_P15_TugasML.ipynb` di VS Code/Jupyter lalu pilih *Restart Kernel and Run All*.

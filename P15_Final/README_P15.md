# Paket Luaran Tugas 15 — Machine Learning (`P15_Final/`)

**Identitas:** Arlen Prima Dinova | **NIM:** `241730003` | **Kelas:** `5 INF A`  
**Proyek:** Klasifikasi Konsumsi Energi Tinggi pada Industri Baja dengan Ambang Berbasis Biaya  
**Dataset Utama:** `UAS Pembelajaran Mesin/data/Steel_industry_data.csv` (UCI, DOI `10.24432/C52G8C`, CC BY 4.0)  
**Artikel Basis:** `UAS Pembelajaran Mesin/artikel/Artikel_JTIM_Arlen_Prima_Dinova.pdf` (Status: **Draf, belum disubmit**)

**Tautan Publik:**  
- Repositori GitHub: https://github.com/arlendevID/ml-steel-energy-alarm-p15  
- Live Demo HTML (GitHub Pages): https://arlendevID.github.io/ml-steel-energy-alarm-p15/  
- Demo Prediksi Slot 15 Menit: https://arlendevID.github.io/ml-steel-energy-alarm-p15/Demo_Alarm_Energi_Baja.html  
- Simulasi Kapasitas Operator: https://arlendevID.github.io/ml-steel-energy-alarm-p15/Simulasi_Operator_Pabrik.html  

---

## Daftar Isi Folder `P15_Final/`

| No | Berkas / Folder | Fungsi |
|---:|---|---|
| 1 | `241730003_Arlen_Prima_Dinova_P15_TugasML.ipynb` | Notebook Tugas 15 lengkap (17 bagian resmi dosen), sudah dieksekusi dari awal sampai akhir tanpa error, memuat tabel HTML dan 6 gambar PNG tertanam. |
| 2 | `241730003_Arlen_Prima_Dinova_Presentasi_P15.pdf` | Presentasi profesional 10 slide (16:9, estimasi **7 menit 25 detik** ≤ 8 menit) memuat grafik asli `G01`–`G06`, metrik `T01`–`T19`, dan tautan publik repo/demo. |
| 3 | `241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf` | Template lembar peer review resmi A4 (1 halaman), siap diisi manual oleh rekan/responden. |
| 4 | `Panduan_Latihan_Arlen.pdf` | **Panduan latihan lengkap (2 halaman A4):** narasi 10 slide, tabel demo 3 menit, ringkasan 10 Q&A, & checklist seusai sesi. |
| 5 | `Pitch_60_detik.pdf` | **Naskah Elevator Pitch 60 detik (1 halaman A4):** ~148 kata + pembagian tempo & 3 angka wajib lancar. |
| 6 | `Rencana_revisi_artikel.pdf` | **Daftar revisi artikel UAS (1 halaman A4):** prioritas P1–P5 + ringkasan simulasi + slot masukan aktual dosen/rekan. |
| 7 | `Simulasi_PeerReview_Presentasi_Arlen_P15.md` | **Simulasi Telaah Pra-Sesi (Roleplay Rekan oleh AI)** terhadap presentasi 10 slide dan demo Arlen (berlabel jujur, bukan pengganti review kelas). |
| 8 | `Demo_Alarm_Energi_Baja.html` | **Demo HTML interaktif mandiri (*offline*)** berisi seluruh 6.240 prediksi uji terkunci (`T12`), 4 preset (`TN`/`TP`/`FN`/`FP`), dan ringkasan segmen `T17`. |
| 9 | `Simulasi_Operator_Pabrik.html` | **Simulasi HTML kapasitas & sensitivitas ambang OOF (*offline*)** berbasis `T08_threshold_oof.csv` (biaya FN `1/4/8`, kapasitas `21/32/40` alarm/hari). |
| 10 | `Naskah_Presentasi_P15.md` | Naskah narasi presenter per slide (Slide 1–10) lengkap dengan isyarat visual dan estimasi waktu kumulatif. |
| 11 | `Naskah_Demo_P15.md` | Panduan & skenario demo 3 menit (HTML interaktif + CLI `demo_p15.py`), data sampel aktual, dan rencana cadangan *offline*. |
| 12 | `demo_p15.py` | Skrip CLI demo ringan (hanya `pandas` + stdlib) yang membaca langsung arsip terkunci UAS (`T11`, `T12`, `konfigurasi_final.json`, `verifikasi_reproduksi.json`). |
| 13 | `Persiapan_QA_P15.md` | Elevator pitch 60 detik + jawaban teknis berbasis bukti untuk 10 pertanyaan kritis. |
| 14 | `Rencana_Revisi_P15.md` | Rencana revisi artikel JTIM terurut (P1–P5), masukan simulasi pra-sesi (`LT-06`–`LT-07`), & slot masukan sesi aktual (`LT-08`–`LT-09`). |
| 15 | `Log_Telaah_P15.csv` | Log telaah 9 baris: 5 QC internal (`LT-01`–`LT-05`) + 2 simulasi rekan AI (`LT-06`–`LT-07`) + 2 menunggu sesi aktual (`LT-08`–`LT-09`). |
| 16 | `README_P15.md` | Dokumentasi isi folder dan cara menjalankan notebook/demo (berkas ini). |
| 17 | `FINAL_AUDIT_P15.md` | Laporan verifikasi akhir, konsistensi lintas berkas, rekonsiliasi instruksi, dan daftar tindakan manual. |
| 18 | `assets/` | Salinan byte-identik grafik resmi `G01_cv.png` s.d. `G06_kelompok_error.png` dari `UAS Pembelajaran Mesin/outputs/`. |

---

## Cara Menjalankan Demonstrasi 3 Menit (`demo_p15.py`)

Pastikan posisi terminal berada di folder root workspace (`Pembelajaran Mesin - Clone`), tempat folder `P15_Final/` dan `UAS Pembelajaran Mesin/` berada sejajar.

```powershell
# Tahap 1 (0:00–0:45): Inventaris T01-T19, G01-G06, konfigurasi final & bukti reproduksi
python P15_Final/demo_p15.py --ringkasan

# Tahap 2 (0:45–1:45): Demo sampel normal (TN), alarm aktif (TP), dan kontras gagal (FN)
python P15_Final/demo_p15.py --demo-default --tampilkan-gagal

# (Opsional interaktif) Sembunyikan nilai aktual terlebih dahulu agar audiens menebak:
python P15_Final/demo_p15.py --demo-default --sembunyikan-aktual

# Tahap 3 (1:45–2:55): Transformasi probabilitas menjadi alarm harian (Senin, 29 Okt 2018)
python P15_Final/demo_p15.py --harian 2018-10-29

# Menjalankan prediksi satu timestamp spesifik dari periode test (28 Okt–31 Des 2018):
python P15_Final/demo_p15.py --timestamp "2018-10-29 09:30:00"
```

---

## Cara Menjalankan Notebook Tugas 15

Notebook `241730003_Arlen_Prima_Dinova_P15_TugasML.ipynb` hanya membutuhkan `python` (3.11+), `numpy`, `pandas`, `matplotlib`, dan `IPython` (tidak memerlukan `scikit-learn` karena membaca arsip terkunci dan menghitung ulang metrik secara independen).

1. Buka folder `P15_Final/` di VS Code atau Jupyter.
2. Pilih kernel Python yang memiliki `pandas`, `numpy`, dan `matplotlib`.
3. Jalankan **Restart Kernel and Run All**. Seluruh 14 sel kode akan berjalan berurutan tanpa error.

*(Untuk menjalankan ulang pipeline pelatihan UAS asli dari awal, ikuti panduan environment Python 3.12.14 / scikit-learn 1.6.1 pada `UAS Pembelajaran Mesin/README.md`.)*

---

## Tindakan Manual yang Masih Diperlukan Sebelum Pengumpulan Akhir

1. Lengkapi `241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf` setelah mengamati presentasi aktual rekan kelas.
2. Isi baris `LT-08` dan `LT-09` pada `Log_Telaah_P15.csv` (serta tabel bawah di `Rencana_Revisi_P15.md`) dengan masukan aktual dosen dan rekan kelas pasca sesi.
3. Untuk tahap *submission* artikel JTIM (bukan syarat selesai P15): peroleh persetujuan tertulis co-author (Ahmad Tabrani), konfirmasi nomor SK & masa berlaku akreditasi SINTA 4 JTIM, dan lengkapi tanda tangan `Author_Agreement_Statement_Arlen_Prima_Dinova.docx`.

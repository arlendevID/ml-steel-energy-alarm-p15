# FINAL AUDIT — Paket Tugas 15 Machine Learning (`P15_Final/`)

**Tanggal Audit:** 24 Desember 2026  
**Identitas:** Arlen Prima Dinova | **NIM:** `241730003` | **Kelas:** `5 INF A`  
**Proyek:** Klasifikasi Konsumsi Energi Tinggi pada Industri Baja dengan Ambang Berbasis Biaya  
**Tautan Publik:**  
- **Repositori GitHub:** https://github.com/arlendevID/ml-steel-energy-alarm-p15  
- **Live Demo HTML (GitHub Pages):** https://arlendevID.github.io/ml-steel-energy-alarm-p15/  
- **Prediksi Satu Slot (6.240 slot test):** https://arlendevID.github.io/ml-steel-energy-alarm-p15/Demo_Alarm_Energi_Baja.html  
- **Simulasi Kapasitas Operator (OOF):** https://arlendevID.github.io/ml-steel-energy-alarm-p15/Simulasi_Operator_Pabrik.html  

**Status Keseluruhan:** **LULUS VERIFIKASI OTOMATIS** — siap diperiksa & dikumpulkan (hanya menyisakan pengisian aktual pasca sesi kelas & administrasi jurnal JTIM).

---

## 1. Checklist Hasil Verifikasi Akhir

| No | Kriteria Verifikasi | Hasil | Bukti Pengujian |
|---:|---|---|---|
| 1 | Notebook `241730003_Arlen_Prima_Dinova_P15_TugasML.ipynb` dieksekusi dari awal sampai akhir | **LULUS** | 40 sel total, 14 sel kode, `execution_count = 1..14`, **0 error output**, 17 tabel HTML, 6 PNG tertanam, memuat `Log_Telaah_P15.csv` terbaru (7 baris, termasuk peer review aktual `LT-06`). |
| 2 | Panjang kesimpulan 250–400 kata | **LULUS** | **325 kata** (`assert 250 <= jumlah_kata <= 400`). |
| 3 | Konsistensi angka antar seluruh dokumen & demo HTML | **LULUS** | Verifikasi independen `T12_prediksi_test.csv` (`float_precision="round_trip"`) cocok `< 1e-12` terhadap `test_final.json`; `Demo_Alarm_Energi_Baja.html` (6.240 slot test) & `Simulasi_Operator_Pabrik.html` (data riil `T08_threshold_oof.csv`) diuji langsung terhadap arsip UAS saat dibangkitkan. |
| 4 | Seluruh grafik `G01`–`G06` asli & lengkap judul, sumbu, satuan, $n$ | **LULUS** | SHA-256 6/6 berkas di `P15_Final/assets/` identik byte-demi-byte dengan `UAS Pembelajaran Mesin/outputs/`. |
| 5 | Presentasi maksimal 10 slide & estimasi maksimal 8 menit | **LULUS** | `241730003_Arlen_Prima_Dinova_Presentasi_P15.pdf` tepat **10 halaman**, Slide 1 sudah mencantumkan tautan publik repo & live demo (terverifikasi visual). Total durasi **445 detik (7m 25s)**. |
| 6 | Demo HTML interaktif (*offline* & publik) + Demo CLI ≤ 3 menit | **LULUS** | `Demo_Alarm_Energi_Baja.html` (`197 KB`), `Simulasi_Operator_Pabrik.html` (`10,5 KB`), zero CDN eksternal, ditambah `demo_p15.py` (`exit code 0`). |
| 7 | Peer Review Aktual Rekan & Integrasi Revisi | **LULUS** | `241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf` telah diisi **Ahmad Fahmirifa Fahrurozi (NIM `241730025`)** pada 24 Desember 2026 dan diintegrasikan penuh ke `Log_Telaah_P15.csv` (`LT-06`), `Rencana_Revisi_P15.md`, dan `Rencana_revisi_artikel.pdf`. |
| 8 | Repositori Publik & GitHub Pages aktif, bebas kredensial | **LULUS** | `https://github.com/arlendevID/ml-steel-energy-alarm-p15` (`PUBLIC`, terverifikasi `gh repo view`); tidak memuat `.env`, token, `Author_Agreement_Statement*`, maupun folder `contoh/`. |
| 9 | Bebas kontaminasi data mahasiswa pada folder `contoh/` | **LULUS** | Pemindaian teks pada `.md`, `.csv`, `.py`, `.ipynb`, dan `.html` menemukan **0 kemunculan** identitas, dataset, atau angka mahasiswa contoh. |
| 10 | PDF pendukung latihan, pitch 60 detik, & daftar revisi artikel | **LULUS** | `Panduan_Latihan_Arlen.pdf` (2 hal. A4, seluruh checklist tercentang), `Pitch_60_detik.pdf` (1 hal. A4, tanpa footnote), dan `Rencana_revisi_artikel.pdf` (1 hal. A4, berisi data real `LT-06`). |
| 11 | Status submission artikel JTIM terverifikasi | **LULUS** | Seluruh berkas P15 telah diperbarui ke status **Submitted (ID Manuskrip `#12378`, 24 Desember 2026, 16.55 WIB — tahap Submission / menunggu review)** sesuai bukti tangkapan layar OJS & email konfirmasi di `UAS Pembelajaran Mesin/bukti-submit/`. |

---

## 2. Daftar Tindakan Manual yang Masih Terbuka

1. *(Opsional bila ada masukan tambahan dosen)*: catat pada baris `LT-07` `Log_Telaah_P15.csv` dan baris bawah `Rencana_revisi_artikel.pdf`.
2. **Tahap Review / Pasca-Submission Artikel JTIM (ID Manuskrip `#12378`):**
   - Status saat ini: **Submitted** (24 Desember 2026, 16.55 WIB; tahap Submission — menunggu proses review/editorial; bukti di `UAS Pembelajaran Mesin/bukti-submit/`).
   - Konfirmasi **nomor SK dan masa berlaku akreditasi SINTA 4** JTIM Polinema serta pantau koreksi metadata kontributor OJS (mis. peran penulis kedua & duplikasi nama tampilan di OJS) saat komunikasi dengan editor/reviewer.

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
| 1 | Notebook `241730003_Arlen_Prima_Dinova_P15_TugasML.ipynb` dieksekusi dari awal sampai akhir | **LULUS** | 40 sel total, 14 sel kode, `execution_count = 1..14`, **0 error output**, 17 tabel HTML, 6 PNG tertanam, memuat `Log_Telaah_P15.csv` terbaru (9 baris). |
| 2 | Panjang kesimpulan 250–400 kata | **LULUS** | **325 kata** (`assert 250 <= jumlah_kata <= 400`). |
| 3 | Konsistensi angka antar seluruh dokumen & demo HTML | **LULUS** | Verifikasi independen `T12_prediksi_test.csv` (`float_precision="round_trip"`) cocok `< 1e-12` terhadap `test_final.json`; `Demo_Alarm_Energi_Baja.html` (6.240 slot test) & `Simulasi_Operator_Pabrik.html` (data riil `T08_threshold_oof.csv`) diuji langsung terhadap arsip UAS saat dibangkitkan. |
| 4 | Seluruh grafik `G01`–`G06` asli & lengkap judul, sumbu, satuan, $n$ | **LULUS** | SHA-256 6/6 berkas di `P15_Final/assets/` identik byte-demi-byte dengan `UAS Pembelajaran Mesin/outputs/`. |
| 5 | Presentasi maksimal 10 slide & estimasi maksimal 8 menit | **LULUS** | `241730003_Arlen_Prima_Dinova_Presentasi_P15.pdf` tepat **10 halaman**, Slide 1 sudah mencantumkan tautan publik repo & live demo (terverifikasi visual). Total durasi **445 detik (7m 25s)**. |
| 6 | Demo HTML interaktif (*offline* & publik) + Demo CLI ≤ 3 menit | **LULUS** | `Demo_Alarm_Energi_Baja.html` (`197 KB`), `Simulasi_Operator_Pabrik.html` (`10,5 KB`), zero CDN eksternal, ditambah `demo_p15.py` (`exit code 0`). |
| 7 | Simulasi Telaah Pra-Sesi & Lembar Peer Review Resmi | **LULUS** | `Simulasi_PeerReview_Presentasi_Arlen_P15.md` berlabel jujur (*Roleplay Rekan oleh AI*). `241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf` tepat **1 halaman A4**, tetap bersih tanpa data rekan fiktif. |
| 8 | Repositori Publik & GitHub Pages aktif, bebas kredensial | **LULUS** | `https://github.com/arlendevID/ml-steel-energy-alarm-p15` (`PUBLIC`, terverifikasi `gh repo view`); tidak memuat `.env`, token, `Author_Agreement_Statement*`, maupun folder `contoh/`. |
| 9 | Bebas kontaminasi data mahasiswa pada folder `contoh/` | **LULUS** | Pemindaian teks pada `.md`, `.csv`, `.py`, `.ipynb`, dan `.html` menemukan **0 kemunculan** identitas, dataset, atau angka mahasiswa contoh. |
| 10 | PDF pendukung latihan, pitch 60 detik, & daftar revisi artikel | **LULUS** | `Panduan_Latihan_Arlen.pdf` (2 hal. A4), `Pitch_60_detik.pdf` (1 hal. A4), dan `Rencana_revisi_artikel.pdf` (1 hal. A4) telah diinspeksi visual seluruh halamannya. |

---

## 2. Daftar Tindakan Manual yang Masih Terbuka

1. **Peer Review Aktual (`241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf`):** isi identitas rekan kelas, judul proyek, 2 kekuatan, 1 risiko utama, dan 1 saran terukur langsung setelah mengamati presentasi aktual rekan pada sesi P15.
2. **Log Telaah & Revisi Pasca Sesi Aktual (`Log_Telaah_P15.csv` baris `LT-08`–`LT-09` & `Rencana_Revisi_P15.md`):** catat masukan aktual dosen dan rekan kelas beserta keputusan terima/tolak/tunda dan alasannya.
3. **Administrasi Artikel JTIM (Untuk Tahap UAS / Submission Jurnal):**
   - Konfirmasi **nomor SK dan masa berlaku akreditasi SINTA 4** JTIM Polinema.
   - Peroleh persetujuan tertulis penulis kedua (**Ahmad Tabrani**) atas pencantuman nama, urutan, kontribusi, dan versi naskah.
   - Lengkapi kota, tanggal, dan tanda tangan pada `UAS Pembelajaran Mesin/artikel/Author_Agreement_Statement_Arlen_Prima_Dinova.docx`.
   - Status artikel saat ini: **Draf (belum disubmit)**.

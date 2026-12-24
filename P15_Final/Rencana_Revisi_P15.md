# Rencana Revisi Prioritas Artikel JTIM — Pertemuan 15

**Artikel Target:** `UAS Pembelajaran Mesin/artikel/Artikel_JTIM_Arlen_Prima_Dinova.docx` & `.pdf` (8 halaman A4, template JTIM Polinema, target SINTA 4)  
**Penulis Tercantum:** Arlen Prima Dinova* (korespondensi, `dinovaarlen@gmail.com`), Ahmad Tabrani (`ahmad.tabrani@uinbanten.ac.id`) — UIN SMH Banten  
**Status Artikel Saat Ini:** **Draf (Belum Disubmit)** — nomor manuskrip, tanggal *submission*, dan bukti editorial belum tersedia (`bukti-jurnal/verifikasi_jtim.md`).  
**Sumber Utama:** `artikel/Catatan_QC_dan_Referensi_JTIM.txt`, `bukti-jurnal/verifikasi_jtim.md`, `model_card.md`, `outputs/qc.json`, `Simulasi_PeerReview_Presentasi_Arlen_P15.md`, serta `Log_Telaah_P15.csv`.

---

## Ringkasan 5 Prioritas Revisi Sebelum UAS / Submission

| Prioritas | Bagian Artikel | Temuan / Dasar Bukti | Rencana Revisi Spesifik & Terukur | Status |
|---|---|---|---|---|
| **P1** | **Pendahuluan & Perumusan Masalah** (Bagian I & II) | `Catatan_QC_dan_Referensi_JTIM.txt`; `Log_Telaah_P15.csv` (`LT-03`) | Pertegas hubungan langsung antara peringatan dini pra-slot (`t−15 menit`), keputusan inspeksi manusia (*human-in-the-loop*), serta **pemisahan dua angka batas**: `59,26 kWh` (P80 definisi kelas) vs `0,50` (ambang probabilitas alarm). Pastikan perbandingan terhadap studi [5] Demirtas dkk. (2026) dan [6] Abdulnabi dkk. (2026) hanya membandingkan rancangan/protokol, bukan peringkat akurasi lintas-target. | Terjadwal untuk revisi naskah |
| **P2** | **Metodologi & Pencegahan *Data Leakage*** (Bagian III) | `T01`, `T02`, `T03`, `konfigurasi_final.json`, `qc.json` (`LT-01`, `LT-03`, `LT-07`) | Verifikasi kejelasan empat lapis anti-*leakage* (eksklusi fitur kontemporer, P80 dari Latih P11, *encoder/scaler* dalam pipeline dengan `gap=1`, penguncian test 1×). Pastikan catatan **pengurutan ulang 365 langkah mundur** timestamp literal, perbedaan validasi internal acak MLP vs evaluasi kronologis, risiko pemakaian ulang fold (*LT-07*), dan catatan **`float_precision="round_trip"`** dicantumkan dengan tegas agar reproduksibilitas penuh. | Terjadwal untuk revisi naskah |
| **P3** | **Hasil & Evaluasi** (Bagian IV, Tabel 1–4, Gambar 1–4) | `T05`, `T06`, `T08`, `T10`, `T14`, `T17`, `G01`–`G06`, `sensitivitas-ho00sxyj` (`LT-01`, `LT-02`, `LT-06`) | Cocokkan ulang 100% angka artikel terhadap arsip terkunci (`AP CV 0,45462 ± 0,20138`, `AP Test 0,63418`, `ROC-AUC 0,91620`, `Brier 0,08722`, `1.283 alarm`, `0/65 hari >32`). Tambahkan **ringkasan sensitivitas ambang OOF** lintas biaya FN (`1, 4, 8`) & kapasitas (`21, 32, 40` alarm/hari — tervisualisasi di `Simulasi_Operator_Pabrik.html`). Pastikan **kalibrasi (`T14`/`G04`)** dan **sensitivitas lingkungan** (Python 3.13.5/sklearn 1.8.0 memilih `C=10,0`, selisih AP `0,00002`, berhenti di *decision lock*) tercantum jelas tanpa mengklaim signifikansi statistik antarfold. | Terjadwal untuk revisi naskah |
| **P4** | **Diskusi & Keterbatasan** (Bagian V & VI) | `model_card.md`, `T17`, `G06`, `T13` (`LT-02`, `LT-04`, `LT-07`) | Pertajam narasi bahwa kepatuhan kapasitas `0/65 hari` **tidak menjamin cakupan segmen** karena **94/94 kejadian tinggi di luar hari kerja 07.00–20.45 terlewat** (89 akhir pekan siang + 5 hari kerja malam). Tekankan tiga batasan kunci: (1) satu pabrik tahun 2018 & periode uji pernah ditelaah; (2) biaya `1:4` dan batas `32 alarm/hari` bersifat ilustratif; (3) penyebab operasional pasti memerlukan jadwal produksi riil. Tetapkan target eksperimen lanjutan: uji fitur pra-slot legal & *nested temporal validation* dengan target menurunkan FNR akhir pekan siang dari `100% (89/89)` tanpa melampaui kapasitas harian. | Terjadwal untuk revisi naskah |
| **P5** | **Referensi, Etika, & *Quality Control* Jurnal** (Daftar Pustaka & Administrasi JTIM) | `Catatan_QC_dan_Referensi_JTIM.txt`, `verifikasi_jtim.md`, `Author_Agreement_Statement_Arlen_Prima_Dinova.docx` (`LT-05`) | 1) Pertahankan dan cek ulang tautan DOI aktif pada 13 referensi IEEE ([1]–[13], memenuhi minimal 10 rujukan JTIM).<br>2) Konfirmasi **nomor SK dan masa berlaku akreditasi SINTA 4** JTIM Polinema.<br>3) Peroleh **persetujuan tertulis penulis kedua (Ahmad Tabrani)** atas nama, urutan, kontribusi, dan versi naskah.<br>4) Periksa kembali kebijakan AI generatif JTIM terbaru dan lengkapi pengungkapan penggunaan AI.<br>5) Lengkapi kota, tanggal, dan tanda tangan pada `Author_Agreement_Statement_Arlen_Prima_Dinova.docx` hanya setelah seluruh penulis menyetujui naskah final.<br>6) **Tautan repositori publik:** sudah dipublikasikan di `https://github.com/arlendevID/ml-steel-energy-alarm-p15` (ganti catatan "belum dipublikasikan" saat revisi naskah JTIM). | Sebagian selesai; persetujuan co-author & SK SINTA menunggu penulis |

---

## Masukan Simulasi Telaah Pra-Sesi *(Roleplay Rekan oleh AI — Transparan & Terpisah dari Sesi Kelas)*

| ID Log | Tanggal | Pemberi Masukan | Ringkasan Masukan & Bukti | Keputusan | Revisi / Tindak Lanjut |
|---|---|---|---|---|---|
| `LT-06` | 2026-12-24 | Simulasi Rekan Kelas *(Roleplay AI)* | Slide 8 hanya menampilkan satu kombinasi asumsi biaya (`1:4`) dan kapasitas (`32/hari`); perlu sensitivitas lintas asumsi (`T08_threshold_oof.csv`). | **Diterima** | Dibuat demo interaktif **`Simulasi_Operator_Pabrik.html`** (biaya FN `1/4/8`, kapasitas `21/32/40`) dan dijadwalkan ringkasannya pada revisi Bagian IV artikel JTIM. |
| `LT-07` | 2026-12-24 | Simulasi Rekan Kelas *(Roleplay AI)* | Pemakaian ulang 5 fold untuk seleksi, grid, dan OOF berpotensi optimisme seleksi (`AP 0,16988–0,74867`). | **Diterima (lanjut UAS)** | Dijadwalkan eksperimen *nested temporal validation* dan uji fitur pra-slot legal untuk menurunkan FNR akhir pekan siang (`< 100%`, `n=89`) tanpa melanggar kapasitas harian. |

---

## Tabel Penerimaan Masukan Sesi Presentasi Aktual P15 *(Diisi Pasca Sesi Kelas)*

> **Catatan integritas:** Belum ada masukan dosen atau rekan kelas aktual dari sesi P15 yang berlangsung. Jangan mengisi baris di bawah dengan komentar fiktif. Gunakan tabel ini bersama `Log_Telaah_P15.csv` baris `LT-08` dan `LT-09`.

| ID Log | Tanggal Sesi | Pemberi Masukan (Dosen / Rekan Aktual) | Kutipan Masukan & Bukti Slide/Menit | Keputusan (Terima / Tolak / Tunda) | Alasan Berbasis Bukti | Bagian Artikel & Perubahan Terukur |
|---|---|---|---|---|---|---|
| `LT-08` | `[DD Des 2026]` | `[Nama Dosen Pengampu]` | `[Catat masukan aktual]` | `[ ]` | `[ ]` | `[Bagian I–VI / Referensi]` |
| `LT-09` | `[DD Des 2026]` | `[Nama Rekan Kelas Aktual]` | `[Catat masukan aktual]` | `[ ]` | `[ ]` | `[Bagian I–VI / Referensi]` |

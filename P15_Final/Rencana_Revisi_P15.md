# Rencana Revisi Prioritas Artikel JTIM — Pertemuan 15

**Artikel Target:** `UAS Pembelajaran Mesin/artikel/Artikel_JTIM_Arlen_Prima_Dinova.docx` & `.pdf` (8 halaman A4, template JTIM Polinema, target SINTA 4)  
**Penulis Tercantum:** Arlen Prima Dinova* (korespondensi, `dinovaarlen@gmail.com`), Ahmad Tabrani (`ahmad.tabrani@uinbanten.ac.id`) — UIN SMH Banten  
**Status Artikel Saat Ini:** **Submitted (ID Manuskrip `#12378`, File ID `53018`, 24 Desember 2026 pukul 16.55 WIB)** — saat ini pada **tahap Submission (menunggu proses review/editorial)**. Bukti tangkapan layar OJS dan email `[jtim] Submission Acknowledgement` (`Admin <jurnal@polinema.ac.id>`) tersimpan di `UAS Pembelajaran Mesin/bukti-submit/`.  
**Sumber Utama:** `241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf` (**Ahmad Fahmirifa Fahrurozi, NIM `241730025`**), `artikel/Catatan_QC_dan_Referensi_JTIM.txt`, `bukti-jurnal/verifikasi_jtim.md`, `model_card.md`, `outputs/qc.json`, serta `Log_Telaah_P15.csv`.

---

## Ringkasan 5 Prioritas Revisi Tahap Review / Pasca-Submission

| Prioritas | Bagian Artikel | Temuan / Dasar Bukti | Rencana Revisi Spesifik & Terukur | Status |
|---|---|---|---|---|
| **P1** | **Pendahuluan & Perumusan Masalah** (Bagian I & II) | `Catatan_QC_dan_Referensi_JTIM.txt`; `Log_Telaah_P15.csv` (`LT-03`) | Pertegas hubungan langsung antara peringatan dini pra-slot (`t−15 menit`), keputusan inspeksi manusia (*human-in-the-loop*), serta **pemisahan dua angka batas**: `59,26 kWh` (P80 definisi kelas) vs `0,50` (ambang probabilitas alarm). Pastikan perbandingan terhadap studi [5] Demirtas dkk. (2026) dan [6] Abdulnabi dkk. (2026) hanya membandingkan rancangan/protokol, bukan peringkat akurasi lintas-target. | Terjadwal untuk revisi naskah |
| **P2** | **Metodologi & Pencegahan *Data Leakage*** (Bagian III) | `T01`, `T02`, `T03`, `konfigurasi_final.json`, `qc.json` (`LT-01`, `LT-03`) | Verifikasi kejelasan empat lapis anti-*leakage* (eksklusi fitur kontemporer, P80 dari Latih P11, *encoder/scaler* dalam pipeline dengan `gap=1`, penguncian test 1×). Pastikan catatan **pengurutan ulang 365 langkah mundur** timestamp literal, perbedaan validasi internal acak MLP vs evaluasi kronologis, dan catatan **`float_precision="round_trip"`** dicantumkan dengan tegas agar reproduksibilitas penuh. | Terjadwal untuk revisi naskah |
| **P3** | **Hasil & Evaluasi** (Bagian IV, Tabel 1–4, Gambar 1–4) | `PeerReview_P15.pdf` (`LT-06`); `T05`, `T06`, `T08`, `T10`, `T14`, `T17`, `sensitivitas-ho00sxyj` (`LT-01`, `LT-02`) | Tindak lanjut masukan **Ahmad Fahmirifa Fahrurozi (`241730025`)**: perketat judul/klaim perbandingan agar tidak menyatakan unggulan lintas-model pada uji bila DT & MLP tidak dievaluasi pada test (menjaga protokol *decision lock* 1× test), serta cantumkan secara eksplisit **acuan Dummy prior uji** (`AP = 0,18109` [prevalensi uji], `ROC-AUC = 0,50000`, selisih AP Logistic Regression **`+0,45309`**). Cocokkan ulang 100% angka terhadap arsip terkunci (`AP CV 0,45462 ± 0,20138`, `AP Test 0,63418`, `ROC-AUC 0,91620`, `Brier 0,08722`, `1.283 alarm`, `0/65 hari >32`). Pertahankan catatan sensitivitas lingkungan (`C=1,0` vs `C=10,0`, selisih AP `0,00002`, berhenti di *decision lock*). | Dijadwalkan pada revisi naskah |
| **P4** | **Diskusi & Keterbatasan** (Bagian V & VI) | `model_card.md`, `T17`, `G06`, `T13` (`LT-02`, `LT-04`) | Pertajam narasi bahwa kepatuhan kapasitas `0/65 hari` **tidak menjamin cakupan segmen** karena **94/94 kejadian tinggi di luar hari kerja 07.00–20.45 terlewat** (89 akhir pekan siang + 5 hari kerja malam). Tekankan tiga batasan kunci: (1) satu pabrik tahun 2018 & periode uji pernah ditelaah; (2) biaya `1:4` dan batas `32 alarm/hari` bersifat ilustratif; (3) penyebab operasional pasti memerlukan jadwal produksi riil. Cantumkan larangan *out-of-scope* (kontrol mesin, keselamatan, tarif, penilaian personel). | Terjadwal untuk revisi naskah |
| **P5** | **Referensi, Etika, & *Quality Control* Jurnal** (Daftar Pustaka & Administrasi JTIM) | `bukti-submit/`, `Catatan_QC_dan_Referensi_JTIM.txt`, `verifikasi_jtim.md` (`LT-05`) | 1) **Submission selesai:** artikel telah diajukan ke JTIM Polinema (**ID `#12378`**, 24 Desember 2026, 16.55 WIB; bukti di `bukti-submit/`).<br>2) Pertahankan dan cek ulang tautan DOI aktif pada 13 referensi IEEE ([1]–[13], memenuhi minimal 10 rujukan JTIM).<br>3) Konfirmasi **nomor SK dan masa berlaku akreditasi SINTA 4** JTIM Polinema.<br>4) Pantau tahapan review/editorial serta pastikan metadata kontributor OJS rapi sebelum tahap produksi.<br>5) Perbarui catatan ketersediaan kode dengan tautan repositori publik: `https://github.com/arlendevID/ml-steel-energy-alarm-p15` bila ada revisi. | Submitted (`#12378`); pantau review & SK SINTA |

---

## Hasil Peer Review Rekan Aktual *(24 Desember 2026)*

- **Penelaah:** Ahmad Fahmirifa Fahrurozi (`NIM 241730025`)
- **Responden:** Arlen Prima Dinova (`NIM 241730003`)
- **Berkas Bukti:** `241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf`
- **Dua Kekuatan:**
  1. **Slide 4:** Pencegahan *data leakage* konkret dan dapat diperiksa (pembagian kronologis jeda 1 slot, P80 59,26 kWh hanya dari data latih, encoder & scaler dalam pipeline 5 fold *expanding-window*, model & ambang 0,50 dikunci sebelum uji 6.240 slot dibuka 1×, reproduksi byte-identik).
  2. **Slide 7–8:** Analisis kesalahan menjawab kelompok yang dirugikan dengan angka (`94/94` lonjakan di luar hari kerja 07.00–20.45 terlewat; FNR 100%, akhir pekan siang `89/89`, hari kerja malam `5/5`) dan tersambung langsung ke rekomendasi Slide 8 serta batas penggunaan Slide 9.
- **Risiko / Kelemahan Penting (Slide 6):** Judul *"Logistic Regression mengungguli baseline pada CV dan uji historis"* tidak didukung pembanding uji di tabel karena kolom uji Dummy prior, Decision Tree, dan MLP berisi `"—"`. Garis prevalensi uji (`0,181`) pada kurva PR hanya acuan kasar, dan Slide 9 menyebut periode uji pernah ditelaah sebelumnya.
- **Saran Spesifik & Terukur:** Lengkapi tabel Slide 6 dengan AP dan ROC-AUC uji untuk keempat model (`n = 6.240` slot; `1.130` positif), **atau** ubah judul menjadi *"pada CV, dan Logistic Regression pada uji"*, dengan minimal satu selisih AP uji terhadap Dummy prior (acuan sekitar `0,181`).

## Keputusan Tindak Lanjut & Slot Masukan Dosen

| ID Log | Tanggal | Pemberi Masukan | Ringkasan Masukan & Bukti | Keputusan | Alasan & Perubahan Terukur |
|---|---|---|---|---|---|
| `LT-06` | 2026-12-24 | Ahmad Fahmirifa Fahrurozi (`241730025`) | Judul Slide 6 mengklaim keunggulan pada uji historis tanpa kolom uji pembanding (`PeerReview_P15.pdf`, Slide 6). | **Diterima** *(opsi penyelarasan judul + acuan Dummy prior uji)* | Menjaga protokol *decision lock* (DT & MLP tidak dibuka pada test agar bebas *selection bias*). Judul/teks hasil diperketat dan selisih AP uji Logistic Regression terhadap acuan Dummy prior (`0,63418 − 0,18109 = +0,45309`; ROC-AUC `0,91620` vs `0,50000`) dicantumkan eksplisit pada revisi Bagian IV artikel JTIM & Slide 6. |
| `LT-07` | `[DD Des 2026]` | `[Nama Dosen Pengampu — Bila Ada]` | `[Catat masukan aktual dosen saat sesi/evaluasi]` | `[ ]` | `[Bagian I–VI / Referensi]` |

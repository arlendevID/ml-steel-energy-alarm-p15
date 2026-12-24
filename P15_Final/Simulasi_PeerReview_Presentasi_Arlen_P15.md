# Simulasi Telaah Rekan (Pra-Sesi) terhadap Presentasi Arlen — Pertemuan 15

> **STATUS & TRANSPARANSI INTEGRITAS AKADEMIK:**  
> Dokumen ini adalah **Simulasi Telaah Pra-Sesi (Roleplay Rekan oleh AI)** untuk membantu Arlen berlatih menerima kritik objektif sebelum sesi presentasi aktual di kelas.  
> Dokumen ini **bukan** pengganti peer review rekan kelas yang sesungguhnya dan **tidak mengarang nama/NIM mahasiswa nyata**. Lembar resmi [241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf](file:///C:/Users/ARLEN/Documents/Pembelajaran%20Mesin%20-%20Clone/P15_Final/241730003_Arlen_Prima_Dinova_PeerReview_P15.pdf) tetap disiapkan bersih untuk diisi saat mengamati presentasi rekan aktual.

---

- **Posisi Penelaah:** Simulasi Rekan Mahasiswa Kelas 5 INF A *(Roleplay oleh AI)*
- **Pemateri yang Ditelaah:** Arlen Prima Dinova (`241730003`)
- **Materi yang Diamati:** `241730003_Arlen_Prima_Dinova_Presentasi_P15.pdf` (10 slide), `Naskah_Presentasi_P15.md`, `demo_p15.py`, `Demo_Alarm_Energi_Baja.html`, & `Simulasi_Operator_Pabrik.html`
- **Tanggal Telaah Pra-Sesi:** 24 Desember 2026

---

## 1. Dua Kekuatan Presentasi (Berbasis Bukti Konkret)

### Kekuatan 1 — Disiplin anti-leakage dan reproduksibilitas yang jarang setegas ini *(Slide 4 & Demo Tahap 1, ≈ 2:00–2:45)*
Dari sudut pandang teman sekelas yang juga mengerjakan proyek *time series*, alur di **Slide 4** enak diikuti karena tidak cuma bilang "pakai split kronologis", tapi langsung memperlihatkan angka slot dan jedanya (**23.999 Latih P11 + 1 gap + 4.799 Validasi P11 + 1 gap + 6.240 Test**) plus empat lapis proteksi kebocoran. Lebih kuat lagi, waktu demo kamu tidak menyembunyikan masalah perbedaan versi Python/scikit-learn (`3.12.14 / 1.6.1` vs `3.13.5 / 1.8.0`) dan menjelaskan kenapa *decision lock* menghentikan tes serta kenapa `float_precision="round_trip"` wajib dipakai. Buat dosen atau penguji teknis, transparansi seperti itu langsung membangun kepercayaan.

### Kekuatan 2 — Jujur membongkar titik buta model sendiri *(Slide 7, `G06`, & Demo Kasus 3, ≈ 4:25–5:20)*
Banyak presentasi mahasiswa berhenti di angka bagus seperti ROC-AUC **0,91620** dan "0 dari 65 hari lewat batas alarm". Di **Slide 7**, kamu justru langsung menyoroti angka paling tidak nyaman: **94 dari 94** lonjakan di luar hari kerja 07.00–20.45 terlewat (**89/89** akhir pekan siang + **5/5** hari kerja malam), lengkap dengan contoh kasus Sabtu 17 November jam 15.00 (**133,42 kWh**, probabilitas cuma **0,2289**). Pemisahan antara **59,26 kWh** (batas label) dan **0,50** (ambang alarm) di **Slide 2** juga bikin audiens tidak bingung.

---

## 2. Satu Risiko atau Kelemahan Penting

- **Bagian yang dikritisi:** **Slide 5, 6, dan 8** (*pemilihan model, grid search, dan ambang OOF `0,50`*).
- **Bukti spesifik yang teramati:**  
  1. Lima fold *expanding-window* yang sama (`T03_fold.csv`, 959 slot/fold) dipakai berulang kali untuk memilih kandidat (*Logistic Regression*), menjalankan *GridSearchCV* (`T06_grid.csv`), dan menghasilkan prediksi OOF penentu ambang (`T08_threshold_oof.csv`). Padahal rentang AP antarfold sangat lebar (**0,16988** di Fold 2 sampai **0,74867** di Fold 4).
  2. Pada **Slide 8**, keputusan `τ = 0,50` hanya ditampilkan pada satu kombinasi asumsi tunggal (**biaya FP:FN = 1:4** dan **kapasitas 32 alarm/hari**). Jika di lapangan petugas shift hanya sanggup meninjau 21 slot/hari atau biaya lonjakan terlewat ternyata 8× lebih mahal, audiens belum langsung melihat apakah `0,50` masih layak atau langsung runtuh.
- **Dampak terhadap keputusan:**  
  Jika penguji kritis bertanya *"apakah pilihan C=1,0 dan ambang 0,50 masih stabil kalau kondisi pabrik berubah?"*, angka tunggal pada Slide 8 belum cukup kuat untuk membela ketahanan kebijakan tanpa analisis sensitivitas dan pengakuan optimisme seleksi fold.

---

## 3. Satu Saran Perbaikan yang Spesifik dan Dapat Diukur

- **Tindakan konkret:**  
  1. Tambahkan **uji sensitivitas ambang OOF lintas kombinasi biaya FN (`1, 4, 8`) dan kapasitas (`21, 32, 40` alarm/hari)** saat sesi demo/tanya jawab—sekarang bisa diperagakan langsung lewat **`Simulasi_Operator_Pabrik.html`** (tombol *"Putaran kedua · kapasitas turun ke 21 alarm/hari"* menggeser ambang optimal dari **0,50** [biaya 1.336, 186 FN] ke **0,60** [biaya 2.172, 493 FN]).
  2. Pada rencana revisi / eksperimen lanjutan UAS, pisahkan pemilihan *hyperparameter* dari evaluasi ambang (*nested temporal validation* atau blok validasi prospektif baru) dan uji penambahan **minimal satu fitur pra-slot legal** (misalnya indikator hari libur atau *lag* energi `t−15 menit`).
- **Pembanding / Acuan:** Model kalender saat ini (`Logistic Regression C=1,0`, `τ = 0,50`) pada `T08_threshold_oof.csv` dan `T17_kelompok_error.csv`.
- **Metrik & Kriteria Keberhasilan Terukur:**  
  - FNR segmen `Akhir pekan 07.00–20.45` turun dari **100% (`89/89`)** secara terukur (lengkap dengan pembilang/penyebut baru) **tanpa** melanggar batas kapasitas harian pada periode validasi prospektif.
  - Seluruh klaim ambang operasional menyertakan rentang sensitivitas biaya/kapasitas, bukan satu angka asumsi.

---

## 4. Catatan Pengamatan Gaya Penyampaian (Latihan Tempo)

- **Slide 6 & 7 paling padat (masing-masing 55 detik):** Jangan membaca semua angka di tabel satu per satu. Di Slide 6 cukup ucapkan AP CV (`0,45462` vs `0,13326`), AP test (`0,63418`), ROC-AUC (`0,91620`), dan Brier (`0,08722`). Di Slide 7 langsung tunjuk `0/65 hari lewat batas`, lalu gebrak dengan `94/94 terlewat di luar jam kerja`.
- **Transisi ke Demo HTML (`Demo_Alarm_Energi_Baja.html`):** Pakai *Kasus 1 (Normal)* dan *Kasus 2 (Alarm Aktif)* dengan mengajak kelas menebak dulu sebelum klik **"Jalankan Prediksi Model"**, lalu tutup cepat dengan *Kasus 3 (Sabtu 15:00 — 133,42 kWh)* supaya benang merahnya langsung nyambung ke Slide 7.
- **Saran antisipasi Q&A:** Siapkan jawaban 2 kalimat tentang *"kenapa tidak pakai Random Forest/XGBoost?"* dan *"kenapa tidak langsung pakai data `Usage_kWh` 15 menit lalu?"* — pastikan tegas menjawab bahwa protokol awal UAS menetapkan empat model (`Dummy`, `LogReg`, `DT`, `MLP`) dan fokus pada ketersediaan informasi kalender murni pra-slot.

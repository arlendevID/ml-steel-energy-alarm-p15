# Elevator Pitch & Persiapan Tanya Jawab Teknis (Q&A) — Pertemuan 15

**Identitas:** Arlen Prima Dinova | **NIM:** `241730003` | **Kelas:** `5 INF A`  
**Proyek:** Klasifikasi Konsumsi Energi Tinggi pada Industri Baja dengan Ambang Berbasis Biaya  
**Sumber Bukti:** `UAS Pembelajaran Mesin/outputs/` (`T01`–`T19`, `G01`–`G06`, `qc.json`, `test_final.json`) & `runs/`

---

## Bagian A — Elevator Pitch (60 Detik)

*(≈ 148 kata; kecepatan bicara tenang ≈ 145–155 kata/menit)*

- **0:00–0:15 (Masalah & Data):**
  > “Halo, saya Arlen Prima Dinova, NIM 241730003. Pada proyek UAS Pembelajaran Mesin ini, saya membangun sistem alarm dini untuk memprediksi konsumsi energi di atas **59,26 kWh** per slot 15 menit pada satu pabrik baja dari dataset UCI (`35.040` slot). Masalah utamanya adalah memberi peringatan sebelum slot berakhir tanpa membebani petugas dengan alarm palsu.”
- **0:15–0:40 (Metode, Solusi & Hasil Utama):**
  > “Untuk mencegah *data leakage*, saya hanya memakai fitur kalender pra-slot dan memisahkan data secara kronologis. Dari perbandingan empat model pada lima fold *expanding-window*, *Logistic Regression* terpilih dengan mean *Average Precision* **0,45462**, jauh di atas baseline Dummy **0,13326**. Ambang **0,50** dikunci dari prediksi *out-of-fold* dengan batas ilustratif **32 alarm per hari**. Pada `6.240` slot uji historis, model mencapai AP **0,63418**, ROC-AUC **0,91620**, dan **0 dari 65 hari** melampaui batas kapasitas.”
- **0:40–1:00 (Kontribusi, Keterbatasan & Penutup):**
  > “Kontribusinya adalah memisahkan pemeringkatan risiko dari keputusan ambang berbasis kapasitas. Namun, **94 dari 94** lonjakan di luar jam kerja hari kerja terlewat, sehingga model direkomendasikan hanya sebagai alat bantu inspeksi manusia.”

---

## Bagian B — 10 Pertanyaan Teknis & Jawaban Berbasis Bukti

### 1. Mengapa model tersebut (*Logistic Regression*) dipilih?
- **Bukti:** `outputs/T04_skor_fold.csv`, `outputs/T05_ringkasan_cv.csv`, `outputs/T06_grid.csv`, `outputs/G01_cv.png`.
- **Jawaban Inti:**  
  Pada lima fold validasi kronologis, *Logistic Regression* mencapai mean AP tertinggi (**`0,45462 ± 0,20138`**), unggul **`+0,32136`** terhadap baseline *Dummy prior* (`0,13326 ± 0,06954`), jauh di atas *Decision Tree* (`0,21213 ± 0,08828`), dan unggul tipis secara deskriptif atas *MLP* (`0,44400 ± 0,21271`). Selain itu, waktu *fit* rata-rata *Logistic Regression* hanya **`0,13592` detik/fold** (~6,5× lebih cepat daripada MLP `0,89096` detik/fold), koefisiennya mudah diinterpretasi, dan hasil *GridSearchCV* enam konfigurasi mempertahankan konfigurasi awal (`C=1,0`, `class_weight=None`).

### 2. Bagaimana *data leakage* dicegah?
- **Bukti:** `outputs/T01_audit_kolom.csv`, `outputs/T02_partisi.csv`, `outputs/T03_fold.csv`, `outputs/konfigurasi_final.json`.
- **Jawaban Inti:**  
  Empat lapis pencegahan diterapkan secara ketat:
  1. **Eksklusi fitur kontemporer (`T01`):** Hanya `timestamp` target (tersedia `t−15` menit sebelum slot selesai) yang digunakan sebagai fitur (`slot_tipe_hari`, `hari_pekan`). Kolom `Usage_kWh`, daya reaktif *lagging/leading*, faktor daya, `CO2(tCO2)`, dan `Load_Type` dibuang.
  2. **Batas target terisolasi (`T02`):** Ambang kelas positif `59,26 kWh` (P80) dihitung eksklusif dari 23.999 slot *Latih P11*, tidak pernah menyentuh data uji.
  3. **Transformasi di dalam pipeline per fold (`T03`):** *OneHotEncoder* (`ignore`) dan *StandardScaler* (`with_mean=False`) di-*fit* hanya pada data latih setiap fold *expanding-window* dengan **`gap=1` slot**.
  4. **Pemisahan keputusan & evaluasi test:** Seleksi model, *grid search*, dan pemilihan ambang (`0,50`) diselesaikan hanya pada data pengembangan/OOF dan dikunci sebelum data uji (`28 Okt–31 Des 2018`, 6.240 slot) dibuka **satu kali** (`test_probability_calls = 1`).  
  *(Kejujuran tambahan: pengurutan ulang `timestamp` dilakukan di awal karena data mentah memiliki 365 langkah mundur urutan baris.)*

### 3. Mengapa menggunakan metrik evaluasi tersebut (*Average Precision* sebagai metrik utama)?
- **Bukti:** `outputs/T03_fold.csv`, `outputs/T05_ringkasan_cv.csv`, `outputs/T10_metrik_test.csv`, `outputs/G03_roc_pr_test.png`.
- **Jawaban Inti:**  
  Kelas positif relatif tidak seimbang dan prevalensinya berfluktuasi tajam antarperiode (**3,75%** di Fold 2 hingga **23,67%** di Fold 4; **18,11%** di test). Dalam kondisi tersebut, *accuracy* bisa tampak tinggi hanya dengan menebak semua negatif (contoh: *Dummy prior* mendapat accuracy validasi rata-rata `86,67%` dengan recall `0%`!). *Average Precision* (AP) fokus pada presisi dan *recall* kelas positif lintas seluruh ambang, sehingga jauh lebih informatif untuk mengukur kemampuan pemeringkatan risiko sebelum menetapkan ambang keputusan. Metrik pelengkap (ROC-AUC, Brier, *precision*, *recall*, F1, biaya, dan kepatuhan kapasitas harian) digunakan untuk menilai kinerja operasional secara menyeluruh.

### 4. Bagaimana *threshold* operasional (`0,50`) ditentukan?
- **Bukti:** `outputs/T07_oof.csv`, `outputs/T08_threshold_oof.csv`, `outputs/T09_alarm_harian_oof.csv`, `outputs/G02_threshold_oof.png`.
- **Jawaban Inti:**  
  Ambang dipilih murni dari **4.795 prediksi *out-of-fold* (OOF)** pengembangan (48 hari lengkap + 2 hari parsial) pada kisi `0,05` sampai `0,95` (langkah `0,05`). Fungsi biaya ilustratifnya adalah `C(τ) = 1×FP + 4×FN`, dengan syarat kelayakan kapasitas **≤ 32 alarm/hari** pada seluruh hari lengkap OOF.
  - `τ = 0,40` → biaya `1.234`, tetapi **20/48** hari melanggar batas (puncak 39) — **tidak layak**.
  - `τ = 0,45` → biaya `1.252`, tetapi **1/48** hari melanggar batas (puncak 33) — **tidak layak**.
  - **`τ = 0,50` (terpilih)** → biaya **`1.336`** (`592 FP + 4×186 FN`), recall OOF `70,89%`, **`0/48`** hari melanggar (puncak 32) — **layak berbiaya terendah**.
  - `τ = 0,55` → biaya `1.582`, **`0/48`** hari melanggar (lebih mahal).  
  Aturan pemecah seri: biaya terendah → *recall* tertinggi → ambang terbesar.

### 5. Bagaimana kualitas kalibrasi probabilitas model?
- **Bukti:** `outputs/T14_kalibrasi_test.csv`, `outputs/G04_kalibrasi_test.png`, `outputs/test_final.json`.
- **Jawaban Inti:**  
  Pada data uji (`n = 6.240`), **Brier score mencapai `0,08722`** (jauh lebih baik dibanding Dummy prior validasi rata-rata `0,11953`). Pada tujuh bin aktif (rentang probabilitas `0,00–0,70`), kurva kalibrasi cukup dekat dengan diagonal ideal:
  - Bin 0: `mean p = 0,020` vs `fraksi positif = 0,013` (`n = 3.817`) — sangat akurat di area risiko rendah.
  - Bin 1–3 (`0,16–0,36`): probabilitas rata-rata `0,161 / 0,229 / 0,355` sedikit di atas observasi `0,096 / 0,159 / 0,274` (*sedikit overconfident*).
  - Bin 4–6 (`0,47–0,64`): probabilitas rata-rata `0,470 / 0,554 / 0,637` sedikit di bawah observasi `0,496 / 0,593 / 0,681` (*sedikit underconfident*).  
  Secara keseluruhan, probabilitas cukup terkalibrasi untuk mendukung pengurutan risiko dan aturan ambang prototipe, namun tetap perlu pemantauan ulang bila distribusi beban berubah.

### 6. Apa konsekuensi *False Positive* (FP) dan *False Negative* (FN)?
- **Bukti:** `outputs/T10_metrik_test.csv`, `outputs/T12_prediksi_test.csv`, `outputs/G05_matriks_alarm_test.png`, `model_card.md`.
- **Jawaban Inti:**  
  - **FP (`490` slot pada uji, biaya ilustratif 1 unit/FP = `490`):** memicu pemeriksaan tidak perlu, membuang waktu petugas, dan berisiko menimbulkan *alarm fatigue*. Contoh aktual: Senin `2018-10-29 08:45`, prediksi `p = 0,64665` (alarm aktif), padahal aktual `57,96 kWh` (hanya `1,30 kWh` di bawah batas `59,26 kWh`).
  - **FN (`337` slot pada uji, biaya ilustratif 4 unit/FN = `1.348`):** membuat lonjakan konsumsi tinggi terlewat tanpa peringatan dini. Contoh ekstrem: Sabtu `2018-11-17 15:00`, prediksi `p = 0,22887` (tanpa alarm), padahal aktual **`133,42 kWh`**.  
  Total biaya ilustratif pada uji = **`1.838` unit**. Bobot `1:4` adalah asumsi skenario penelitian, bukan tarif listrik aktual.

### 7. Kelompok mana yang memiliki tingkat kesalahan lebih tinggi?
- **Bukti:** `outputs/T17_kelompok_error.csv`, `outputs/G06_kelompok_error.png`.
- **Jawaban Inti:**  
  - **Tinggi pada FNR (kejadian terlewat):**  
    1. **`Akhir pekan 07.00–20.45`:** `89` dari `89` kejadian tinggi terlewat (**FNR = `100%`**, `n = 1.064`, biaya `356` unit).  
    2. **`Hari kerja 21.00–06.45`:** `5` dari `5` kejadian tinggi terlewat (**FNR = `100%`**, `n = 1.840`, prevalensi `0,27%`, biaya `20` unit — sampel positif sangat kecil sehingga FNR tidak stabil).  
    *(Total **94/94** kejadian di luar jam kerja hari kerja terlewat seluruhnya!)*
  - **Tinggi pada FPR (alarm palsu):** **`Hari kerja 07.00–20.45`** menampung seluruh `1.283` alarm, seluruh `490` FP (**FPR = `31,82%`**), dan `243` FN (**FNR = `23,46%`**, `n = 2.576`).
  - **Tak terdefinisi:** **`Akhir pekan 21.00–06.45`** memiliki `0` positif dari `760` slot, sehingga FNR tidak boleh dilaporkan sebagai `0%`.

### 8. Bagaimana memastikan eksperimen dapat direproduksi?
- **Bukti:** `requirements.txt`, `outputs/environment.json`, `outputs/konfigurasi_final.json`, `outputs/qc.json`, `runs/reproduksi-o2aun0it/verifikasi_reproduksi.json`, `runs/sensitivitas-ho00sxyj/sensitivitas_lingkungan.json`.
- **Jawaban Inti:**  
  1. Mengunci versi pustaka dan platform (`Python 3.12.14`, `scikit-learn 1.6.1`, `pandas 2.2.3`, `NumPy 2.2.6`, `SciPy 1.15.3`, `seed=42`, `1 thread`).
  2. Menyimpan checksum SHA-256 dataset (`9b1cee6f...72eacc`), konfigurasi terkunci (`e3386a69...7610b`), dan CSV prediksi (`eb2f8de4...5df8`).
  3. Menjalankan mode reproduksi aman yang memverifikasi kecocokan *environment* & *decision lock* sebelum membuka test: hasil `runs/reproduksi-o2aun0it` **LULUS** (byte-identik).
  4. Menggunakan `float_precision="round_trip"` saat membaca CSV untuk verifikasi metrik — pembacaan default terbukti menggeser AP sebesar `-1,46e-5`.
  5. Menerapkan *guard* sensitivitas: ketika dicoba di `Python 3.13.5 / scikit-learn 1.8.0`, pilihan grid bergeser ke `C=10,0` (AP `0,45464`, selisih `0,00002`), dan *decision lock* menghentikan evaluasi test secara otomatis.

### 9. Apa keterbatasan penelitian?
- **Bukti:** `model_card.md`, `outputs/T16_outlier_prevalensi.csv`, `artikel/Artikel_JTIM_Arlen_Prima_Dinova.pdf` (Bagian V).
- **Jawaban Inti:**  
  1. **Satu fasilitas, satu tahun (2018):** belum dapat digeneralisasi ke pabrik baja lain atau musim/tahun operasional berbeda.
  2. **Periode uji historis pernah dianalisis sebelumnya:** penguncian keputusan tetap menjaga disiplin eksperimen, tetapi hasilnya tidak setara dengan *holdout* eksternal murni.
  3. **Hanya fitur kalender:** tidak melihat jadwal produksi aktual, perawatan mesin, hari libur nasional, atau *lag* energi — konsisten dengan 94/94 FN di luar jam kerja.
  4. **Asumsi biaya & kapasitas ilustratif:** rasio `FP:FN = 1:4` dan `32 alarm/hari` belum dikonfirmasi operator riil.
  5. **Pemakaian ulang fold & validasi internal MLP:** seleksi kandidat dan *tuning* berbagi 5 fold yang sama (rentan optimisme seleksi), sementara MLP memakai *early stopping* acak yang berbeda dari validasi kronologis penuh.

### 10. Apa eksperimen lanjutan yang paling bernilai?
- **Bukti:** `outputs/T17_kelompok_error.csv`, `model_card.md`, `runs/sensitivitas-ho00sxyj/sensitivitas_lingkungan.json`.
- **Jawaban Inti:**  
  1. **Menambahkan fitur pra-slot legal untuk menutup celah 94 FN:** uji jadwal produksi terencana, kalender hari libur nasional, dan fitur *lag/rolling* konsumsi yang sudah tersedia sebelum `t−15 menit` dengan pemisahan kronologis ketat.
  2. **Validasi prospektif & pemantauan *drift*:** bekukan model dan ambang lalu uji pada periode operasional baru (atau fasilitas kedua), pantau AP, kalibrasi (Brier), serta pembilang/penyebut FNR malam dan akhir pekan secara berkala.
  3. **Kalibrasi biaya & kapasitas bersama operator:** ukur rasio biaya FP:FN riil dan batas inspeksi per *shift* kerja, lalu jalankan analisis sensitivitas ambang pada blok validasi baru (serta evaluasi *nested temporal validation* agar pemilihan dan tuning terpisah).

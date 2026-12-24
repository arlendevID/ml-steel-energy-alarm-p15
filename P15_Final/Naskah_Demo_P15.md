# Naskah Demonstrasi Pipeline (Maksimal 3 Menit) — Pertemuan 15

**Identitas:** Arlen Prima Dinova | **NIM:** `241730003` | **Kelas:** `5 INF A`  
**Proyek:** Klasifikasi Konsumsi Energi Tinggi pada Industri Baja (`Steel_industry_data.csv`)  
**Alat Demo Utama:**
- **Demo HTML Interaktif (Offline & Publik):** [Demo_Alarm_Energi_Baja.html](file:///C:/Users/ARLEN/Documents/Pembelajaran%20Mesin%20-%20Clone/P15_Final/Demo_Alarm_Energi_Baja.html) & [Simulasi_Operator_Pabrik.html](file:///C:/Users/ARLEN/Documents/Pembelajaran%20Mesin%20-%20Clone/P15_Final/Simulasi_Operator_Pabrik.html)
- **Demo CLI Ringan:** `P15_Final/demo_p15.py` (hanya memerlukan `pandas` + pustaka standar)
- **Tautan Publik (GitHub Repo & GitHub Pages):**
  - Repositori: https://github.com/arlendevID/ml-steel-energy-alarm-p15
  - Hub Live Demo HTML: https://arlendevID.github.io/ml-steel-energy-alarm-p15/
  - Prediksi Satu Slot (6.240 slot test): https://arlendevID.github.io/ml-steel-energy-alarm-p15/Demo_Alarm_Energi_Baja.html
  - Simulasi Kapasitas Operator (OOF): https://arlendevID.github.io/ml-steel-energy-alarm-p15/Simulasi_Operator_Pabrik.html

**Rujukan Notebook Utama UAS:** `UAS Pembelajaran Mesin/241730003_Arlen_Prima_Dinova_UAS_Pembelajaran_Mesin.ipynb`  
**Bukti Reproduksibilitas:** `UAS Pembelajaran Mesin/runs/reproduksi-o2aun0it/verifikasi_reproduksi.json` dan `outputs/run_all.json`

## Alur Demo HTML Interaktif (Disarankan Saat Presentasi · Tekan `F11`)

1. **0:00–0:45:** Buka **`Demo_Alarm_Energi_Baja.html`** (atau jalankan `python P15_Final/demo_p15.py --ringkasan`). Jelaskan bahwa seluruh 6.240 prediksi uji terkunci tertanam lokal dan bebas internet; tekankan dua angka batas berbeda (`59,26 kWh` untuk label vs `0,50` untuk alarm).
2. **0:45–1:45:** Ajak audiens menebak *Kasus 1 · Normal (TN)* (`2018-10-29 00:00`, `p=0,059819`, aktual `3,64 kWh`), lalu *Kasus 2 · Alarm Aktif (TP)* (`2018-10-29 09:30`, `p=0,678497`, aktual `101,23 kWh`), dan tutup cepat dengan *Kasus 3 · Gagal Akhir Pekan (FN)* (`2018-11-17 15:00`, `p=0,228873`, aktual `133,42 kWh`).
3. **1:45–2:55:** Klik **Lihat Hasil Seluruh Periode Uji** (`793/1.130` terdeteksi, `0/65` hari >32, namun `94/94` FN di luar hari kerja 07.00–20.45), lalu buka **`Simulasi_Operator_Pabrik.html`** untuk menekan *"Putaran kedua · kapasitas turun ke 21 alarm/hari"* — tunjukkan secara langsung bagaimana ambang optimal OOF bergeser dari `0,50` (`1.336` unit, `186` FN) ke `0,60` (`2.172` unit, `493` FN).

---

## Persiapan Sebelum Sesi (H-1 / 5 Menit Sebelum Presentasi)

1. Pastikan folder `UAS Pembelajaran Mesin/` berada sejajar dengan folder `P15_Final/` (sesuai struktur workspace).
2. Buka PowerShell atau terminal di root workspace (`Pembelajaran Mesin - Clone`).
3. Uji singkat bahwa perintah `python P15_Final/demo_p15.py --ringkasan` berjalan tanpa error.
4. Siapkan pula `P15_Final/assets/G01_cv.png` s.d. `G06_kelompok_error.png` dan `UAS Pembelajaran Mesin/model_card.md` sebagai cadangan *offline*.

---

## Alur Live Demo (Total: 2 menit 55 detik ≤ 3 menit)

### Tahap 1 — Struktur Artefak, Konfigurasi Final, & Reproduksibilitas *(0:00–0:45 | 45 detik)*

**Perintah CLI:**
```powershell
python P15_Final/demo_p15.py --ringkasan
```
*(Alternatif sel notebook UAS: Sel `[04]` konfigurasi reproducibility, Sel `[25]` penguncian `decision_lock` & `konfigurasi_final.json`, serta berkas `outputs/run_all.json`.)*

**Output aktual yang diharapkan:**
- `Tabel output T01-T19: 19 berkas CSV`
- `Grafik G01-G06      : 6 berkas PNG`
- `Model terkunci      : Logistic Regression (C=1.0, class_weight=None)`
- `Target kelas positif: Usage_kWh > 59,26 kWh (P80 Latih P11)`
- `Fitur masukan       : timestamp -> slot_tipe_hari, hari_pekan`
- `Threshold alarm     : p >= 0,50 | Biaya FP=1, FN=4 | Kapasitas=32 alarm/hari`
- `SHA-256 lock resmi  : e3386a699383d014af64705de58edcc65bc9efcf3c8f12464bad65aa5be7610b`
- `Status reproduksi   : LULUS (run: reproduksi-o2aun0it) | CSV byte-identik: True`
- `AP test (round_trip): 0,63418 | ROC-AUC: 0,91620 | Test prob calls: 1`

**Narasi singkat:**  
> “Di Tahap pertama, saya memperlihatkan bahwa seluruh 19 tabel `T01`–`T19` dan 6 grafik `G01`–`G06` tersimpan terorganisir. Konfigurasi final terkunci pada *Logistic Regression* `C=1,0` dengan ambang `0,50`. Reproduksi di `reproduksi-o2aun0it` berstatus **LULUS** dengan CSV prediksi byte-identik dan evaluasi test hanya dipanggil satu kali.”

---

### Tahap 2 — Sampel Normal (TN) vs Alarm Aktif (TP) *(0:45–1:45 | 60 detik)*

**Perintah CLI (bisa dijalankan dengan `--sembunyikan-aktual` dulu agar audiens ikut menebak, lalu tanpa flag tersebut):**
```powershell
python P15_Final/demo_p15.py --demo-default --tampilkan-gagal
```
*(Alternatif sel notebook UAS: Sel `[27]` evaluasi final pada test set yang menghasilkan `T12_prediksi_test.csv`, atau Notebook P15 Bagian 9.)*

**Data sampel aktual dari `T12_prediksi_test.csv`:**

| Skenario | `sorted_index` | Timestamp Target | Waktu Terbit (`t−15 mnt`) | Probabilitas `p` | Keputusan (`τ=0,50`) | Aktual `Usage_kWh` | Outcome |
|---|---:|---|---|---:|---|---:|---|
| **Normal (TN)** | `28896` | `2018-10-29 00:00:00` (Senin) | `2018-10-28 23:45` | `0,059819` (5,98%) | PEMANTAUAN RUTIN | `3,64 kWh` (`y=0`) | **TN** |
| **Alarm Aktif (TP)** | `28934` | `2018-10-29 09:30:00` (Senin) | `2018-10-29 09:15` | `0,678497` (67,85%) | **ALARM AKTIF** | `101,23 kWh` (`y=1`) | **TP** |
| **Kontras Gagal (FN)** *(opsional)* | `30780` | `2018-11-17 15:00:00` (Sabtu) | `2018-11-17 14:45` | `0,228873` (22,89%) | PEMANTAUAN RUTIN | `133,42 kWh` (`y=1`) | **FN** |

**Narasi singkat:**  
> “Di Tahap kedua, kita bandingkan dua slot pada hari yang sama, Senin 29 Oktober 2018. Tengah malam (`00:00`), probabilitasnya hanya **0,0598**—di bawah 0,50—jadi sistem memberi status *pemantauan rutin*; konsumsi aktualnya 3,64 kWh (benar negatif). Pukul **09:30** pagi, probabilitas naik menjadi **0,6785**—melewati 0,50—memicu *alarm aktif* untuk ditinjau petugas; aktualnya 101,23 kWh (benar positif).  
> Sebagai transparansi, Sabtu 17 November pukul 15:00 konsumsi melonjak 133,42 kWh tetapi model hanya memberi 0,2289 sehingga terlewat (**FN**). Nilai aktual baru diketahui setelah slot 15 menit selesai.”

---

### Tahap 3 — Mekanisme Threshold & Agregasi Alarm Harian *(1:45–2:55 | 70 detik)*

**Perintah CLI:**
```powershell
python P15_Final/demo_p15.py --harian 2018-10-29
```
*(Alternatif sel notebook UAS: Sel `[27]` & `[31]` yang membentuk `T11_alarm_harian_test.csv` dan `T17_kelompok_error.csv`, atau Notebook P15 Bagian 9 & 12.)*

**Output aktual yang diharapkan:**
- Tanggal `2018-10-29` (Senin): `96 slot` (hari lengkap `True`).
- Aturan alarm per slot: `p >= 0,50`.
- Jumlah alarm aktif: **`32 / 96 slot (33,3%)`**, rentang waktu **`08:30 s.d. 17:30`** (`p = 0,5129 s.d. 0,6785`).
- Kepatuhan batas: `over_capacity = False` (batas `32 alarm/hari`).
- Hasil inspeksi hari tersebut: `TP = 30`, `FP = 2`, `TN = 61`, `FN = 3`.
- Agregat seluruh 65 hari test: **`1.283` alarm**, puncak **`32 alarm/hari`**, **`0 / 65` hari melebihi batas**, distribusi harian `{0: 19 hari, 21: 9 hari, 22: 9 hari, 32: 28 hari}` (Sab/Min = 0, Jum = 21, Rab = 22, Sen/Sel/Kam = 32).

**Narasi singkat:**  
> “Pada Tahap ketiga, beginilah probabilitas berubah menjadi keputusan harian. Setiap slot yang mencapai **p ≥ 0,50** menyumbang 1 alarm ke daftar inspeksi tanggal tersebut. Pada Senin 29 Oktober, tepat **32 dari 96 slot** aktif—rentang 08.30 sampai 17.30—sehingga batas kapasitas 32 alarm tetap terpenuhi. Petugas energi meninjau 32 slot tersebut (*human-in-the-loop*): 30 benar tinggi dan 2 alarm palsu, sementara 3 lonjakan tidak terdeteksi.  
> Sepanjang 65 hari uji, tidak satu pun hari melampaui 32 alarm. Namun karena Sabtu dan Minggu menerima nol alarm, operator tetap wajib melakukan pemantauan manual pada jadwal lembur atau shift malam.”

---

## Rencana Cadangan (Offline / Jika Live Demo Bermasalah)

1. **Terminal/Python gagal:** Buka **`P15_Final/241730003_Arlen_Prima_Dinova_P15_TugasML.ipynb`** yang sudah ter-eksekusi lengkap (sel Bagian 9 menampilkan output identik).
2. **Jupyter tidak bisa dibuka:** Tampilkan gambar lokal di `P15_Final/assets/`:
   - `G02_threshold_oof.png` untuk menjelaskan aturan ambang `0,50` & batas 32 alarm/hari;
   - `G05_matriks_alarm_test.png` untuk menunjukkan confusion matrix (`TN=4.620, FP=490, FN=337, TP=793`) dan pola alarm harian;
   - `G06_kelompok_error.png` untuk menyoroti kegagalan 94/94 FN di luar jam kerja hari kerja;
   - `UAS Pembelajaran Mesin/model_card.md` untuk menjelaskan batas penggunaan.
3. **Proyektor/layar gagal:** Bacakan secara lisan tiga angka kunci skenario Senin 29 Oktober 2018 (`00:00` → `p=0,0598`, aktual `3,64 kWh`, TN; `09:30` → `p=0,6785`, aktual `101,23 kWh`, TP; total `32/96` slot alarm) dan satu kontras gagal Sabtu 17 November (`15:00` → `p=0,2289`, aktual `133,42 kWh`, FN).

> **Catatan teknis penting:** Skrip `demo_p15.py` menggunakan data *prediksi test terkunci* (`T12_prediksi_test.csv`) yang dibaca dengan `float_precision="round_trip"`, **bukan** model `.joblib` yang di-fit ulang di Python 3.11. Hal ini disengaja agar sesuai dengan *decision lock* dan reproduksibilitas lingkungan referensi resmi (Python 3.12.14 / scikit-learn 1.6.1).

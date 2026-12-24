# Klasifikasi Konsumsi Energi Tinggi pada Industri Baja — Paket Tugas 15

**Arlen Prima Dinova** | NIM `241730003` | Kelas `5 INF A`  
Universitas Islam Negeri Sultan Maulana Hasanuddin Banten

## Live Demo Interaktif (GitHub Pages)

- **Hub Demo:** https://arlendevID.github.io/ml-steel-energy-alarm-p15/
- **Demo 1 — Prediksi Slot 15 Menit (6.240 slot test):** https://arlendevID.github.io/ml-steel-energy-alarm-p15/Demo_Alarm_Energi_Baja.html
- **Demo 2 — Simulasi Kapasitas & Sensitivitas Ambang OOF:** https://arlendevID.github.io/ml-steel-energy-alarm-p15/Simulasi_Operator_Pabrik.html

Kedua demo berjalan penuh di browser (*client-side*, tanpa server, juga berfungsi *offline*) dari arsip eksperimen terkunci UAS.

## Ringkasan Hasil Utama

- **Dataset:** *Steel Industry Energy Consumption* (`Steel_industry_data.csv`, 35.040 slot 15 menit, tahun 2018, 1 pabrik di Gwangyang, Korea Selatan), UCI Machine Learning Repository, DOI [`10.24432/C52G8C`](https://doi.org/10.24432/C52G8C), lisensi **CC BY 4.0**.
- **Model Terpilih:** *Logistic Regression* (`C=1,0`, `class_weight=None`) dengan fitur kalender pra-slot (`slot_tipe_hari`, `hari_pekan`). Target kelas positif: `Usage_kWh > 59,26 kWh` (P80 Latih P11).
- **Validasi Silang 5-fold *expanding-window* (`T05`):** Mean AP **`0,45462 ± 0,20138`** vs baseline *Dummy prior* **`0,13326 ± 0,06954`** (`+0,32136`).
- **Ambang Operasional OOF (`T08`):** `τ = 0,50` (biaya ilustratif `1.336`, `1.045` alarm, `0/48` hari lengkap >32 alarm).
- **Uji Historis Terkunci (`T10`–`T14`, `n = 6.240` slot, 65 hari):** AP **`0,63418`**, ROC-AUC **`0,91620`**, Brier **`0,08722`**, Precision **`61,81%`**, Recall **`70,18%`**, F1 **`0,65727`**, `1.283` alarm, `0/65` hari >32 alarm.
- **Temuan Kritis (`T17`, `G06`):** Seluruh **94/94 kejadian tinggi di luar hari kerja 07.00–20.45 terlewat** (`89/89` akhir pekan siang + `5/5` hari kerja malam). Model diposisikan sebagai alat bantu inspeksi manusia (*human-in-the-loop*).
- **Reproduksibilitas:** `runs/reproduksi-o2aun0it/verifikasi_reproduksi.json` berstatus **LULUS** (CSV prediksi byte-identik, diverifikasi dengan `float_precision="round_trip"`).

## Struktur Repositori

- `index.html`, `Demo_Alarm_Energi_Baja.html`, `Simulasi_Operator_Pabrik.html` — Demo interaktif publik (GitHub Pages).
- `P15_Final/` — Paket lengkap Tugas 15 (notebook P15 ter-eksekusi, presentasi PDF 10 slide, template peer review PDF, simulasi telaah rekan pra-sesi, naskah presentasi/demo, `demo_p15.py`, Q&A, rencana revisi, log telaah, audit akhir, & grafik `G01`–`G06`).
- `UAS Pembelajaran Mesin/` — Arsip publik reproduksi UAS (notebook utama, dataset + atribusi, `outputs/T01–T19` & `G01–G06`, `runs/`, `model_card.md`, `requirements.txt`).
  *(Catatan: dokumen tanda tangan administratif & draf artikel `.docx` tidak diunggah ke repositori publik.)*

## Lisensi & Atribusi

Dataset dilisensikan di bawah **CC BY 4.0** (Sathishkumar V E, C. Shin, & Y. Cho, 2021, UCI ML Repository).

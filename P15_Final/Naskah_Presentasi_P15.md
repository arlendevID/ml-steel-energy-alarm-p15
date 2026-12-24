# Naskah Presentasi Tugas 15 — Machine Learning

**Judul:** Klasifikasi Konsumsi Energi Tinggi pada Industri Baja dengan Ambang Berbasis Biaya  
**Pemateri:** Arlen Prima Dinova | **NIM:** `241730003` | **Kelas:** `5 INF A`  
**Berkas Slide:** `241730003_Arlen_Prima_Dinova_Presentasi_P15.pdf` (10 slide, rasio 16:9)  
**Total Estimasi Waktu:** **7 menit 25 detik** (445 detik — menyisakan **35 detik** cadangan dari batas maksimal 8 menit)

| Slide | Fokus Utama | Durasi | Waktu Kumulatif |
|---:|---|---:|---:|
| 1 | Judul, identitas, & ringkasan eksekutif 3 poin | 30 dtk | 0:00–0:30 |
| 2 | Masalah, pengguna, unit analisis, & dampak FP/FN | 45 dtk | 0:30–1:15 |
| 3 | Sumber data, audit kolom, karakteristik, & batasan | 45 dtk | 1:15–2:00 |
| 4 | Pembagian kronologis, preprocessing, anti-leakage, & reproduksi | 45 dtk | 2:00–2:45 |
| 5 | Baseline, kandidat model, CV 5-fold, & grid (`G01`) | 45 dtk | 2:45–3:30 |
| 6 | Hasil evaluasi CV vs test, ROC/PR, & kalibrasi (`G03`, `G04`) | 55 dtk | 3:30–4:25 |
| 7 | Matriks alarm test & analisis error per segmen (`G05`, `G06`) | 55 dtk | 4:25–5:20 |
| 8 | Rekomendasi threshold OOF & keterlacakan bukti (`G02`, `T18`) | 45 dtk | 5:20–6:05 |
| 9 | Risiko, keterbatasan, uji sensitivitas, & etika | 40 dtk | 6:05–6:45 |
| 10 | Kesimpulan utama, eksperimen lanjutan, & status naskah | 40 dtk | 6:45–7:25 |

---

## Slide 1 — Judul, Identitas, dan Ringkasan Eksekutif *(0:00–0:30 | 30 detik)*
**Isyarat visual:** Tunjuk judul, identitas, lalu tiga kotak ringkasan eksekutif.

> “Assalamualaikum / selamat pagi/siang Bapak/Ibu dosen dan rekan-rekan. Saya Arlen Prima Dinova, NIM 241730003 dari kelas 5 INF A. Hari ini saya mempresentasikan proyek UAS Pembelajaran Mesin berjudul *Klasifikasi Konsumsi Energi Tinggi pada Industri Baja dengan Ambang Berbasis Biaya* pada dataset `Steel_industry_data.csv`.  
> Secara ringkas: pertama, petugas energi butuh peringatan dini sebelum slot 15 menit selesai. Kedua, *Logistic Regression* berbasis fitur kalender melampaui baseline pada validasi silang maupun data uji. Ketiga, kami menggunakan ambang *out-of-fold* 0,50 dengan batas ilustratif 32 alarm per hari sebagai alat bantu inspeksi manusia.”

---

## Slide 2 — Masalah, Pengguna, dan Keputusan *(0:30–1:15 | 45 detik)*
**Isyarat visual:** Tekankan perbedaan antara `59,26 kWh` (label) dan `0,50` (alarm), lalu kotak FP vs FN.

> “Unit keputusan dalam studi ini adalah satu slot 15 menit. Sinyal alarm harus terbit pada *t minus 15 menit*, sebelum pengukuran konsumsi selesai. Tanpa model, petugas hanya bereaksi setelah lonjakan terjadi atau mengandalkan aturan statis. Dengan model, alarm harian dipicu bila probabilitas mencapai ambang operasional.  
> Perlu dibedakan dua angka: **59,26 kWh**—persentil ke-80 data latih awal—mendefinisikan *kelas positif*, sedangkan **0,50** adalah *ambang probabilitas* pemicu alarm. Kesalahan *False Positive* menambah beban inspeksi dengan asumsi biaya 1 unit, sedangkan *False Negative* melewatkan lonjakan beban dengan asumsi biaya 4 unit.”

---

## Slide 3 — Sumber, Karakteristik, dan Batasan Data *(1:15–2:00 | 45 detik)*
**Isyarat visual:** Tunjuk strip KPI (35.040 slot, 0 missing) lalu tabel kolom fitur legal vs terbuang.

> “Data berasal dari dataset publik UCI *Steel Industry Energy Consumption* berlisensi CC BY 4.0, berisi 35.040 slot 15 menit dari satu pabrik baja di Gwangyang, Korea Selatan sepanjang 2018. Audit `T01` dan `T15` memastikan nol nilai hilang, nol baris duplikat, dan nol nilai numerik tak valid. Namun berkas mentah memiliki 365 langkah urutan mundur, sehingga kami urutkan menurut *timestamp* literal terlebih dahulu.  
> Satu-satunya masukan model adalah *timestamp* target yang diubah menjadi `slot_tipe_hari` dan `hari_pekan`. Daya reaktif, faktor daya, CO₂, dan `Load_Type` dikeluarkan karena ketersediaannya sebelum slot belum terjamin. Batasan utamanya: data hanya mencakup satu pabrik dan satu tahun tanpa jadwal produksi aktual.”

---

## Slide 4 — Pembagian Data, Preprocessing, dan Pencegahan Leakage *(2:00–2:45 | 45 detik)*
**Isyarat visual:** Telusuri diagram alur dari kiri ke kanan (Latih P11 → Gap → Validasi P11 → Gap → Test Terkunci).

> “Untuk mencegah *data leakage*, seluruh pemisahan dilakukan secara kronologis. Pengembangan berjumlah 28.798 slot—terdiri atas 23.999 slot Latih P11, 1 slot jeda, dan 4.799 slot Validasi P11—dipisahkan 1 slot jeda dari 6.240 slot uji terkunci (28 Oktober hingga 31 Desember 2018).  
> Ada empat lapis proteksi: eksklusi fitur masa depan, batas P80 hanya dihitung dari Latih P11, *OneHotEncoder* dan *StandardScaler* dipasang di dalam pipeline pada lima *fold expanding-window* dengan `gap=1`, serta penguncian model dan ambang sebelum test dibuka satu kali. Reproduksibilitas telah teruji pada `reproduksi-o2aun0it` dengan CSV prediksi byte-identik.”

---

## Slide 5 — Baseline, Kandidat Model, dan Skema Validasi *(2:45–3:30 | 45 detik)*
**Isyarat visual:** Arahkan ke grafik `G01_cv.png` panel kiri (AP per fold) dan panel kanan (waktu *fit*).

> “Kami membandingkan baseline `Dummy prior` dengan tiga kandidat: *Logistic Regression*, *Decision Tree*, dan *MLP* pada lima fold kronologis yang sama. Kami memakai *Average Precision* (AP) sebagai metrik utama karena kelas positif tidak seimbang—prevalensi validasi berubah dari 3,75 persen di Fold 2 hingga 23,67 persen di Fold 4.  
> Pada grafik `G01`, *Logistic Regression* dan *MLP* sama-sama naik-turun mengikuti prevalensi, tetapi *Logistic Regression* jauh lebih cepat dilatih: rata-rata 0,13592 detik per fold dibandingkan 0,89096 detik pada MLP. *GridSearchCV* enam konfigurasi pada *Logistic Regression* mempertahankan `C=1,0` tanpa pembobotan kelas.”

---

## Slide 6 — Hasil Evaluasi dan Perbandingan Model *(3:30–4:25 | 55 detik)*
**Isyarat visual:** Baca baris `Dummy prior` dan `Logistic Regression` di tabel, lalu tunjuk `G03` dan `G04`.

> “Pada validasi silang lima fold (`T05`), *Logistic Regression* mencatat mean AP **0,45462 ± 0,20138**, unggul **+0,32136** di atas baseline Dummy **0,13326**. Karena jendela latih antarfold bertumpang tindih, selisih ini kami laporkan secara deskriptif, bukan sebagai uji signifikansi statistik.  
> Pada 6.240 slot uji terkunci (`T10`), AP mencapai **0,63418**—jauh di atas prevalensi uji 18,11 persen—dengan ROC-AUC **0,91620**, presisi **61,81%**, recall **70,18%**, dan F1 **0,65727**. Grafik `G04` dan tabel `T14` menunjukkan kualitas kalibrasi cukup baik dengan Brier score **0,08722**: sedikit *overconfident* di rentang 0,16–0,36 dan sedikit *underconfident* di 0,47–0,64.”

---

## Slide 7 — Analisis Kesalahan dan Kelompok Performa Penting *(4:25–5:20 | 55 detik)*
**Isyarat visual:** Tunjuk `G05` (kanan: batang alarm ≤ garis 32), lalu geser cepat ke `G06` (dua batang FNR = 1,0) dan dua baris merah pada tabel `T17`.

> “Inilah temuan terpenting penelitian ini. Di `G05`, dari 6.240 slot uji terdapat 4.620 TN, 793 TP, 490 FP, dan 337 FN. Seluruh **1.283 alarm** patuh pada batas 32 alarm per hari—nol dari 65 hari melanggar—dengan biaya total 1.838 unit.  
> Namun grafik `G06` dan tabel `T17` mengungkap celah besar: seluruh 1.283 alarm dan seluruh 490 FP terjadi di **Hari kerja pukul 07.00–20.45**. Di luar segmen itu, **94 dari 94 kejadian konsumsi tinggi terlewat**—89 pada akhir pekan siang dan 5 pada hari kerja malam. Sebagai contoh, pada Sabtu 17 November pukul 15.00 konsumsi mencapai 133,42 kWh, tetapi probabilitas model hanya 0,2289.”

---

## Slide 8 — Rekomendasi Berdasarkan Hasil Eksperimen *(5:20–6:05 | 45 detik)*
**Isyarat visual:** Tunjuk `G02_threshold_oof.png` (garis putus-putus horizontal 32 dan titik vertikal 0,50) dan tabel `T08`.

> “Mengapa kami memilih ambang **0,50** dan bukan **0,45**? Di grafik `G02`, biaya ilustratif pada 0,45 memang lebih rendah—1.252 unit dibanding 1.336 unit pada 0,50. Tetapi panel bawah menunjukkan ambang 0,45 mencapai puncak **33 alarm** dan melanggar batas kapasitas pada 1 hari lengkap *out-of-fold*, sedangkan 0,40 melanggar pada 20 hari.  
> Karena itu kami merekomendasikan ambang **0,50** sebagai titik layak berbiaya terendah, dijalankan dengan verifikasi *human-in-the-loop*, ditambah pemantauan manual khusus pada akhir pekan siang dan *shift* malam. Seluruh klaim ini terlacak ke `T18_evidence_mapping.csv`.”

---

## Slide 9 — Risiko, Keterbatasan, Etika, dan Batas Penggunaan *(6:05–6:45 | 40 detik)*
**Isyarat visual:** Tunjuk kotak oranye (*out-of-scope*), lalu kotak uji sensitivitas di bagian bawah.

> “Sesuai *model card*, model ini **dilarang** dipakai untuk kontrol mesin otomatis, penghentian produksi, penetapan tarif, keselamatan kerja, atau penilaian personel. Tiga keterbatasan utama wajib diingat: pertama, periode uji historis pernah dianalisis dalam tugas sebelumnya sehingga bukan *holdout* eksternal murni. Kedua, rasio biaya 1:4 dan kapasitas 32 alarm bersifat ilustratif. Ketiga, pada uji sensitivitas lingkungan Python 3.13.5 / scikit-learn 1.8.0, grid bergeser ke `C=10,0` dengan selisih AP hanya 0,00002; *decision lock* menghentikan evaluasi test sehingga hasil resmi tetap terkunci pada `C=1,0`.”

---

## Slide 10 — Kesimpulan serta Eksperimen Lanjutan *(6:45–7:25 | 40 detik)*
**Isyarat visual:** Baca ringkas tiga kesimpulan, tiga eksperimen lanjutan, lalu tutup dengan status artikel **Submitted (ID #12378, 24 Desember 2026)**.

> “Sebagai penutup: pertama, *Logistic Regression* berbasis kalender mengungguli baseline dari validasi silang hingga uji historis dengan waktu komputasi efisien. Kedua, kalibrasi yang wajar dan ambang OOF 0,50 menjaga kepatuhan kapasitas 0/65 hari. Ketiga, 94/94 FN di luar jam kerja membuktikan perlunya pengawasan manusia.  
> Tiga eksperimen lanjutan paling bernilai adalah menambahkan fitur jadwal produksi pra-slot, menjalankan validasi prospektif pada periode atau fasilitas baru, serta mengonfirmasi biaya dan kapasitas riil bersama petugas energi. Artikel JTIM saat ini sudah berstatus **Submitted** dengan nomor manuskrip **#12378** per 24 Desember 2026 dan sedang menunggu proses review. Terima kasih—selanjutnya saya lanjutkan ke demonstrasi pipeline selama tiga menit.”

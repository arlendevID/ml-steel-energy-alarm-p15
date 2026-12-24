# Ringkasan hasil Tahap 1

Pada lima fold validasi temporal, Dummy prior mencapai mean AP 0.13326 ±
0.06954. Logistic Regression memperoleh 0.45462
± 0.20138, Decision Tree 0.21213
± 0.08828, dan MLP 0.44400
± 0.21271 (T04–T05). Logistic Regression dipilih berdasarkan mean AP tertinggi
di antara kandidat, dengan selisih +0.32136 terhadap Dummy. AP kandidat terpilih
bervariasi dari 0.16988 hingga
0.74867. Perubahan prevalensi juga menggeser AP baseline.
Blok validasi berurutan dan data latih saling tumpang tindih, sehingga SD merangkum
variasi temporal yang teramati. Perbandingan MLP turut dipengaruhi validasi internal
acak yang memantau accuracy dan menyisihkan sebagian outer training.

Grid enam konfigurasi menghasilkan mean AP 0.45462, berubah +0.00000
dari konfigurasi awal (T06). Marginnya kecil secara praktis pada skala AP dan memerlukan pengujian prospektif. Fold yang sama dipakai untuk memilih kandidat
dan tuning. Pada 4,795 prediksi OOF, ambang 0.50 menghasilkan
biaya 1,336 unit, recall 70.89%, dan 1,045 alarm.
Ambang historis 0,45 memberi biaya 1,252 dan 1,121 alarm
pada observasi yang sama. Pemenuhan kapasitas pada OOF berlaku untuk hari lengkap pada periode itu. Hari parsial tetap berkontribusi pada biaya
per slot (T08–T09).

Pada 6,240 slot test periode akhir, konfigurasi terkunci menghasilkan AP
0.63418, ROC-AUC 0.91620, Brier
0.08722, precision 61.81%, dan recall
70.18%. Terdapat 490 FP dan 337
FN, dengan biaya 1,838 unit serta 0
dari 65 hari melebihi 32 alarm (T10–T11). Segmen dengan jumlah FN
tertinggi adalah hari kerja 07.00–20.45 (243 FN).
Segmen dengan jumlah FP tertinggi adalah hari kerja 07.00–20.45
(490 FP). Di luar hari kerja pukul 07.00–20.45, model mendeteksi
0 dari 94 kejadian tinggi. Angka itu menunjukkan letak
beban pemeriksaan dan kejadian yang
terlewat. Jadwal produksi yang sebenarnya masih diperlukan untuk menguji penjelasannya.

Dataset berasal dari satu pabrik dan tahun 2018. Periode test ini pernah digunakan
dalam tugas terdahulu. Kalender memberi informasi awal yang murah tetapi melewatkan
kondisi produksi aktual. Model layak sebagai prototipe penelitian untuk merancang uji
peringatan dini dengan pengawasan manusia. Penerapan nyata memerlukan data periode
dan lokasi tambahan, validasi waktu ketersediaan fitur, serta konfirmasi biaya dan
kapasitas bersama petugas energi. Eksperimen selanjutnya dapat membandingkan pola
kelompok pada periode prospektif dan menguji fitur jadwal yang tersedia sebelum slot,
dengan pemilihan konfigurasi terpisah dari evaluasi eksternal.

ID tabel dan gambar dirinci pada T18_evidence_mapping.csv.

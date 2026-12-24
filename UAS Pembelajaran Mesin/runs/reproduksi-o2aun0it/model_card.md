# Model card · Logistic Regression

## Tujuan dan penggunaan
Model memperkirakan risiko konsumsi di atas **59.26 kWh** untuk satu slot 15 menit.
Pengguna yang dituju adalah petugas energi dan penyelia pabrik. Dalam penelitian, alarm
diterbitkan pada awal slot untuk memprioritaskan inspeksi manusia. Penggunaan untuk kontrol
mesin, penghentian produksi, penetapan tarif, keselamatan, atau penilaian personel dilarang
dalam lingkup model ini. Kesiapan operasional memerlukan validasi prospektif.

## Data dan model
Sumber adalah DAEWOO Steel Co. Ltd., Gwangyang, Korea Selatan, 2018. UCI menerbitkan
seri 35.040 slot berlisensi CC BY 4.0, dengan DOI 10.24432/C52G8C. Kelas positif mengikuti
P80 latih P11 dan operator lebih besar. Kalender slot tujuan diubah menjadi slot_tipe_hari
dan hari_pekan, dilanjutkan one-hot serta scaling sparse. Logistic Regression dipilih melalui lima fold
temporal, lalu dituning dengan konfigurasi terbaik {'klasifier__C': 1.0, 'klasifier__class_weight': None}. AP validasi awal
0.45462 dan AP grid 0.45462. Refit memakai 28,798 slot pengembangan.
[Data dan lisensi](https://archive.ics.uci.edu/dataset/851/steel+industry+energy+consumption)

## Hasil dan alarm
Ambang probabilitas **0.50**. Memenuhi batas pada semua hari OOF lengkap. Skenario memakai biaya FP=1,
FN=4, serta 32 alarm per hari. Di 6,240 slot test historis, AP
0.63418, ROC-AUC 0.91620, Brier
0.08722, accuracy 0.86747, precision
0.61808, recall 0.70177, specificity
0.90411, dan F1 0.65727. FP 490,
FN 337, biaya 1,838 unit, 1,283
alarm, dan 0/65 hari melebihi batas.
Biaya dan kapasitas merupakan asumsi ilustratif. Test pernah dianalisis pada penelitian
terdahulu dan belum ada holdout eksternal.

## Risiko, privasi dan pemantauan
Satu pabrik, satu tahun, ketergantungan slot berdekatan, pergeseran pola produksi,
keterbatasan kalender dan perubahan jadwal membatasi generalisasi. FP menambah pekerjaan
petugas, sedangkan FN mengurangi kesempatan meninjau lonjakan. Audit per kelompok jam
dan tipe hari harus menyertakan penyebut. Sumber publik tidak memuat identitas operator.
Pada data baru, minimalkan data yang disimpan dan batasi akses ke telemetri serta log
produksi. Lindungi integritas timestamp, label, dan versi model.

Dalam uji prospektif, pantau prevalensi, distribusi probabilitas, latensi label,
kalibrasi, AP ketika label tersedia, recall, serta jumlah alarm per hari. Lakukan evaluasi
ulang jika pola shift, proses pabrik, atau karakter pengukuran berubah. Hentikan penggunaan
sinyal jika data hilang, urutan waktu rusak, alarm berulang melampaui kapasitas yang
tervalidasi, atau biaya kesalahan tidak lagi dapat diterima operator. Perubahan model dan
threshold memerlukan periode evaluasi baru serta penelaahan manusia.

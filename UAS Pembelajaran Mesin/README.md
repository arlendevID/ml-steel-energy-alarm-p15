# UAS Pembelajaran Mesin · Tahap 1

Studi ini memperkirakan apakah konsumsi energi satu slot 15 menit pada pabrik baja melebihi 59,26 kWh. Dummy prior, Logistic Regression, Decision Tree dan MLP dibandingkan pada lima fold *expanding-window*. GridSearchCV dijalankan pada kandidat dengan mean Average Precision (AP) tertinggi. Threshold alarm dipilih dari prediksi *out-of-fold* (OOF) sebelum test dibuka.

## Struktur paket

- **241730003_Arlen_Prima_Dinova_UAS_Pembelajaran_Mesin.ipynb** memuat 18 bagian template dosen serta kode dan hasil eksekusi tersimpan.
- **outputs/** adalah arsip resmi T01–T19, G01–G06, konfigurasi terkunci, hasil test, bukti Run All dan QC. Notebook membaca arsip ini saat verifikasi.
- **runs/** memuat hasil reproduksi dan pemeriksaan sensitivitas yang terpisah. Folder dot-prefixed .staging-* menandai eksekusi yang belum selesai atau belum lulus verifikasi.
- **requirements.txt** memuat versi paket environment referensi. **data/** memuat CSV dan atribusi.
- **model_card.md**, **kontribusi_individual_dan_AI.md**, dan **bukti-jurnal/** mendokumentasikan model, kontribusi, dan sumber jurnal.

## Referensi resmi dan pemeriksaan supervisor

| Eksekusi | Python | scikit-learn | Model | C | class_weight | Best CV AP | Threshold |
|---|---|---|---|---:|---|---:|---:|
| Referensi UAS | 3.12.14 | 1.6.1 | Logistic Regression | 1,0 | None | 0,45462 | 0,50 |
| Sensitivitas dilaporkan Gofar | 3.13.5 | 1.8.0 | Logistic Regression | 10,0 | None | 0,45464 | 0,50 |

AP di atas dibulatkan menjadi lima desimal. Gofar menghentikan pembentukan hasil test saat konfigurasi berbeda dan mempertahankan decision lock. Python dan dependensi numerik juga berbeda antarlingkungan, sehingga penyebab pergeseran peringkat belum terisolasi. Bukti test resmi tetap merujuk pada C=1,0 dan threshold 0,50. Pemilihan Logistic Regression didasarkan pada mean AP validasi dan bersifat deskriptif. Temuan test yang perlu diperhatikan adalah 94 dari 94 kejadian tinggi di luar segmen hari kerja pukul 07.00–20.45 terlewat.

## Dataset dan pemasangan environment referensi

Sumber data adalah *Steel Industry Energy Consumption*, V E, Shin dan Cho, UCI Machine Learning Repository, lisensi CC BY 4.0, satu fasilitas Korea Selatan selama 2018. Salinan resmi data/Steel_industry_data.csv memiliki SHA-256 **9b1cee6f9cb9cd9df2b95814ca90a9a2ff15b7f5f1fba0fae3c643e82072eacc**. Jika salinan perlu dipulihkan, ekstrak CSV dari arsip UCI dan cocokkan checksum sebelum menjalankan notebook. [UCI](https://archive.ics.uci.edu/dataset/851/steel+industry+energy+consumption) · [DOI](https://doi.org/10.24432/C52G8C) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Reproduksi resmi dijalankan pada Windows dengan Python 3.12.14, NumPy 2.2.6, pandas 2.2.3, SciPy 1.15.3, scikit-learn 1.6.1, dan satu thread. Versi paket lengkap, platform, serta OpenBLAS dan OpenMP tercatat di outputs/environment.json dan lock resmi. Jalankan PowerShell dari direktori paket menggunakan interpreter Python **3.12.14**.

    python --version
    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
    .\.venv\Scripts\python.exe -m pip check
    .\.venv\Scripts\python.exe -m ipykernel install --user --name uas-steel --display-name "Python 3 (UAS Steel)"

Pilih kernel **Python 3 (UAS Steel)** di VS Code atau Jupyter dan jalankan **Restart Kernel and Run All**. Gunakan folder paket sebagai direktori kerja kernel. Pada QC, pemasangan wheel pada venv bersih lulus pip check dan Run All menghasilkan CSV prediksi yang identik dengan arsip resmi. Rincian ada di outputs/qc.json. Kesesuaian paket saja belum menjamin kesamaan platform dan backend numerik.

## Reproduksi aman

1. Sediakan paket beserta outputs/konfigurasi_final.json, outputs/T12_prediksi_test.csv, dan outputs/test_final.json resmi. Notebook memeriksa SHA-256 lock sebelum menyiapkan staging. Ketiga berkas dipakai sebagai acuan verifikasi.
2. Jalankan dengan mode bawaan reproduce. Tabel pengembangan, grafik, dan artefak rerun ditulis ke runs/.staging-*. Seluruh keputusan dan profil lingkungan dibandingkan dengan referensi sebelum pembentukan label atau probabilitas test. Profil mencakup versi Python, platform, versi paket, backend dan jumlah thread. CPU dicatat sebagai konteks.
3. Jika lock lolos, notebook memakai konfigurasi resmi untuk satu prediksi test. Di akhir, notebook mencocokkan SHA-256 CSV prediksi, metrik test dan pembacaan probabilitas *round-trip*. Bila semua lulus, folder staging dipindahkan sebagai satu direktori ke runs/reproduksi-*. Folder itu memuat verifikasi_reproduksi.json. Arsip outputs/ tetap menjadi referensi resmi.
4. Untuk sensitivitas, setel **$env:UAS_RUN_MODE = "sensitivity"** sebelum membuka kernel, atau biarkan notebook mendeteksi perbedaan environment pada mode bawaan. Pada perbedaan environment, perbedaan keputusan, atau pilihan sensitivitas eksplisit, notebook mencatat keputusan usulan dan selisih terhadap referensi di runs/sensitivitas-*/sensitivitas_lingkungan.json. Pesan RuntimeError pada decision lock menandai pemberhentian yang direncanakan. Test tetap terkunci sekalipun keputusan lingkungan alternatif kebetulan sama.
5. Untuk menelusuri hasil, gunakan T02–T03 untuk partisi, T04–T06 untuk AP per fold dan grid, T07–T09 untuk OOF dan kapasitas, serta T10–T14 dan T17 untuk evaluasi test. T18_evidence_mapping.csv menghubungkan hasil ke bagian notebook. Log fitting ada di T19_warning.csv.

### Verifikasi AP dan ROC-AUC dari CSV

Pakai float_precision="round_trip" supaya pembaca CSV mempertahankan probabilitas seperti saat diekspor. Pembacaan default dapat mengubah representasi float dan menggabungkan skor yang tadinya berbeda. Perubahan skor atau *ties* dapat menggeser AP dan ROC-AUC meskipun hash CSV sama. Dalam uji QC, AP dari pembacaan default adalah 0,6341615120 dan AP dari round_trip adalah 0,6341761424, sama dengan referensi. ROC-AUC round_trip juga cocok persis.

    import json
    from pathlib import Path
    import pandas as pd
    from sklearn.metrics import average_precision_score, roc_auc_score

    official = Path("outputs")
    pred = pd.read_csv(official / "T12_prediksi_test.csv", float_precision="round_trip")
    expected = json.loads((official / "test_final.json").read_bytes())
    ap = average_precision_score(pred["y"], pred["probability"])
    roc_auc = roc_auc_score(pred["y"], pred["probability"])
    assert (ap, roc_auc) == (expected["AP"], expected["ROC_AUC"])

### Google Colab

Layanan Google Colab belum diuji langsung. Jika versi Python dan wheel yang tersedia kompatibel, unggah notebook, CSV, requirements.txt, dan lock resmi dengan struktur paket. Instal dependensi di sel penyiapan terpisah lalu mulai ulang kernel. Colab memakai platform yang berbeda dari referensi Windows, sehingga alur ini merupakan pemeriksaan sensitivitas pengembangan. Decision lock akan menghentikan eksekusi sebelum test.

## Batas studi dan tahap berikutnya

Data mencakup satu tahun dari satu pabrik. Fitur kalender melewatkan kondisi produksi aktual. MLP memakai validasi internal acak dengan accuracy. Seleksi kandidat, grid, dan threshold berbagi blok pengembangan. Periode test pernah dianalisis pada tugas sebelumnya. Biaya FP=1 dan FN=4 serta batas 32 alarm/hari adalah asumsi penelitian. Model masih berupa prototipe untuk validasi prospektif.

Gofar telah menuntaskan audit QC Tahap 1. Artikel masih berstatus draf. Telaah pribadi mahasiswa, kesepakatan authorship, serta konfirmasi nomor SK dan masa berlaku akreditasi masih terbuka. [Catatan verifikasi JTIM](bukti-jurnal/verifikasi_jtim.md)
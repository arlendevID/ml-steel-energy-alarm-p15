# Kontribusi individual dan penggunaan AI

**Arlen Prima Dinova (241730003), 5 INF A** menyerahkan ruang lingkup dan protokol lewat prompt Tahap 1, memberikan bahan Tugas 10–13 dan template dosen, serta memegang keputusan penelitian dan persetujuan akhir.

**ChatGPT/Gofar** membantu audit instruksi, rancangan metodologi dan penyusunan prompt. Gofar telah menyelesaikan telaah Tahap 1, termasuk audit notebook, kode dan artefak, pencocokan hash notebook, konfigurasi, data dan prediksi, serta perhitungan ulang metrik test dari CSV. Percobaan lintas lingkungan pada Python 3.13.5 dan scikit-learn 1.8.0 menghasilkan keputusan grid berbeda dari referensi. Gofar mempertahankan decision lock dan percobaan berhenti sebelum evaluasi test. Gofar melaporkan bahwa opsi float\_precision="round\_trip" pada pandas mereproduksi AP dan ROC-AUC asli.

**Codex** membaca bahan, menelusuri sumber, mengimplementasikan dan menjalankan pipeline, membuat visualisasi, dan menyusun dokumentasi dengan bantuan AI. Pada revisi QC, Codex mengisolasi penyimpanan tiap run, mempertahankan lock, menguji penghentian sebelum test, dan menjalankan ulang notebook pada lingkungan referensi. Catatan QC mendokumentasikan pemeriksaan hash dan hasil pembacaan CSV.

**Ringkasan protokol.** Pertahankan kelas positif dan kalender P11, fold P12, preprocessing P13, dan empat model yang ditetapkan. Pilih kandidat dengan mean AP, tuning hanya kandidat terpilih, pilih ambang OOF berdasarkan biaya dan kapasitas, lalu kunci keputusan sebelum test. Simpan hasil eksperimen dan versi dependensi bersama jejak verifikasi.

**Telaah pribadi yang diperlukan.** Mahasiswa sudah menelaah kode, angka, asumsi, interpretasi dan ketentuan penggunaan AI, serta menyepakati kontribusi penulis. Bukti telaah pribadi, artikel final dan status editorial masih terbuka. Bukti teknis tersedia di outputs/run\_all.json, outputs/qc.json, dan outputs/T18\_evidence\_mapping.csv.


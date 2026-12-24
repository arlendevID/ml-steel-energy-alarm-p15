#!/usr/bin/env python3
"""Demo CLI Tugas 15 — Prediksi & Sistem Alarm Operasional Industri Baja.

Arlen Prima Dinova | NIM 241730003 | Kelas 5 INF A
Dataset: Steel_industry_data.csv (UCI, DOI 10.24432/C52G8C, CC BY 4.0)

Skrip ini TIDAK membangun ulang model dan TIDAK membutuhkan scikit-learn.
Seluruh keluaran berasal dari arsip resmi terkunci UAS Pembelajaran Mesin:
  - outputs/konfigurasi_final.json
  - outputs/test_final.json
  - outputs/T01_audit_kolom.csv .. T19_warning.csv
  - outputs/G01_cv.png .. G06_kelompok_error.png
  - outputs/T11_alarm_harian_test.csv
  - outputs/T12_prediksi_test.csv (dibaca dengan float_precision="round_trip")
  - runs/reproduksi-o2aun0it/verifikasi_reproduksi.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import pandas as pd

DEFAULT_THRESHOLD = 0.50
DAILY_CAPACITY = 32
LIMIT_KWH = 59.26

DAY_ID = {
    0: "Senin",
    1: "Selasa",
    2: "Rabu",
    3: "Kamis",
    4: "Jumat",
    5: "Sabtu",
    6: "Minggu",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def resolve_uas_dir(cli_dir: str | None) -> Path:
    if cli_dir:
        return Path(cli_dir).resolve()
    here = Path(__file__).resolve().parent
    candidate = (here.parent / "UAS Pembelajaran Mesin").resolve()
    if candidate.exists():
        return candidate
    cwd_candidate = (Path.cwd() / "UAS Pembelajaran Mesin").resolve()
    if cwd_candidate.exists():
        return cwd_candidate
    raise FileNotFoundError(
        "Folder 'UAS Pembelajaran Mesin' tidak ditemukan. Gunakan argumen --uas-dir."
    )


def format_id_num(val: float, decimals: int = 4) -> str:
    return f"{val:.{decimals}f}".replace(".", ",")


def show_ringkasan(uas_dir: Path) -> None:
    out_dir = uas_dir / "outputs"
    repro_path = uas_dir / "runs" / "reproduksi-o2aun0it" / "verifikasi_reproduksi.json"
    t_files = sorted(out_dir.glob("T[0-9][0-9]_*.csv"))
    g_files = sorted(out_dir.glob("G[0-9][0-9]_*.png"))

    lock = json.loads((out_dir / "konfigurasi_final.json").read_text(encoding="utf-8"))
    dec = lock["decision"]
    test_final = json.loads((out_dir / "test_final.json").read_text(encoding="utf-8"))
    repro = json.loads(repro_path.read_text(encoding="utf-8"))

    print("=" * 72)
    print("TAHAP 1 (0:00–0:45) | RINGKASAN ARTEFAK & BUKTI REPRODUKSIBILITAS")
    print("=" * 72)
    print(f"Folder UAS          : {uas_dir}")
    print(f"Tabel output T01-T19: {len(t_files)} berkas CSV")
    print(f"Grafik G01-G06      : {len(g_files)} berkas PNG")
    print("-" * 72)
    print(f"Model terkunci      : {dec['model']} (C={dec['hyperparameters']['C']}, class_weight={dec['hyperparameters']['class_weight']})")
    print(f"Target kelas positif: {dec['target']['column']} {dec['target']['positive_operator']} {format_id_num(dec['target']['limit_kwh'], 2)} kWh (P80 Latih P11)")
    print(f"Fitur masukan       : {', '.join(dec['features']['input'])} -> {', '.join(dec['features']['derived'])}")
    print(f"Threshold alarm     : p >= {format_id_num(dec['threshold'], 2)} | Biaya FP={dec['fp_cost']}, FN={dec['fn_cost']} | Kapasitas={dec['daily_capacity']} alarm/hari")
    print(f"SHA-256 lock resmi  : {test_final['lock_sha256']}")
    print("-" * 72)
    print(f"Status reproduksi   : {repro['status'].upper()} (run: reproduksi-o2aun0it)")
    print(f"CSV byte-identik    : {repro['prediction_csv_byte_identical']}")
    print(f"SHA-256 CSV prediksi: {repro['prediction_csv_sha256']}")
    print(f"AP test (round_trip): {format_id_num(repro['AP_from_csv'], 5)} | ROC-AUC: {format_id_num(repro['ROC_AUC_from_csv'], 5)}")
    print(f"Test prob calls     : {repro['test_probability_calls']} (evaluasi test satu kali)")
    print("=" * 72)

    assert len(t_files) == 19, f"Ekspektasi 19 tabel T01-T19, ditemukan {len(t_files)}"
    assert len(g_files) == 6, f"Ekspektasi 6 grafik G01-G06, ditemukan {len(g_files)}"
    actual_pred_sha = sha256_file(out_dir / "T12_prediksi_test.csv")
    assert actual_pred_sha == repro["prediction_csv_sha256"], "Hash T12_prediksi_test.csv tidak cocok!"


def load_predictions(uas_dir: Path) -> pd.DataFrame:
    pred_path = uas_dir / "outputs" / "T12_prediksi_test.csv"
    df = pd.read_csv(pred_path, float_precision="round_trip")
    df["ts"] = pd.to_datetime(df["timestamp"])
    return df


def show_sample(df: pd.DataFrame, timestamp_str: str, reveal_actual: bool, label: str = "") -> None:
    sub = df.loc[df["timestamp"] == timestamp_str]
    if sub.empty:
        raise ValueError(
            f"Timestamp '{timestamp_str}' tidak ditemukan pada T12_prediksi_test.csv "
            f"(rentang test: {df['timestamp'].min()} s.d. {df['timestamp'].max()})."
        )
    row = sub.iloc[0]
    ts = row["ts"]
    hari = DAY_ID[int(ts.dayofweek)]
    tipe_hari = "Akhir pekan" if int(ts.dayofweek) >= 5 else "Hari kerja"
    slot_awal_ts = ts - pd.Timedelta(minutes=15)
    slot_akhir = ts.strftime("%H:%M")
    prob = float(row["probability"])
    pred_bin = int(row["prediction"])
    keputusan = (
        "ALARM AKTIF — Tinjau rencana beban (human-in-the-loop)"
        if pred_bin == 1
        else "PEMANTAUAN RUTIN — Tidak memicu alarm"
    )
    judul = f"SAMPEL {label}" if label else "SAMPEL PREDIKSI"
    print(f"\n[{judul}]")
    print(f"  sorted_index     : {int(row['sorted_index'])}")
    print(f"  Waktu terbit     : {slot_awal_ts.strftime('%Y-%m-%d %H:%M')} (waktu literal dataset, t-15 menit sebelum {slot_akhir})")
    print(f"  Konteks kalender : {hari} ({tipe_hari}) | timestamp target = {timestamp_str}")
    print(f"  Probabilitas (p) : {format_id_num(prob, 6)} ({prob*100:.2f}%)")
    print(f"  Threshold (tau)  : {format_id_num(DEFAULT_THRESHOLD, 2)} -> Keputusan: {keputusan}")
    if reveal_actual:
        kwh = float(row["Usage_kWh"])
        y = int(row["y"])
        kelas_str = "TINGGI (> 59,26 kWh)" if y == 1 else "NORMAL (<= 59,26 kWh)"
        print(f"  Realisasi aktual : Usage_kWh = {format_id_num(kwh, 2)} kWh | y = {y} ({kelas_str}) | Outcome = {row['outcome']}")
    else:
        print("  Realisasi aktual : [disembunyikan; tambahkan --ungkap-aktual setelah prediksi]")


def show_demo_default(uas_dir: Path, reveal_actual: bool, include_failure: bool) -> None:
    df = load_predictions(uas_dir)
    print("=" * 72)
    print("TAHAP 2 (0:45–1:45) | DEMONSTRASI SAMPEL NORMAL vs ALARM AKTIF")
    print("=" * 72)
    print("Catatan: Seluruh probabilitas diambil dari T12_prediksi_test.csv (test terkunci).")
    print("         Target aktual Usage_kWh hanya diketahui setelah slot 15 menit selesai.")
    show_sample(df, "2018-10-29 00:00:00", reveal_actual, label="NORMAL (TN)")
    show_sample(df, "2018-10-29 09:30:00", reveal_actual, label="ALARM AKTIF (TP)")
    if include_failure:
        show_sample(df, "2018-11-17 15:00:00", reveal_actual, label="KONTRAS KEGAGALAN — AKHIR PEKAN (FN)")
    print("=" * 72)


def show_harian(uas_dir: Path, tanggal: str) -> None:
    out_dir = uas_dir / "outputs"
    t11 = pd.read_csv(out_dir / "T11_alarm_harian_test.csv")
    df = load_predictions(uas_dir)

    row_day = t11.loc[t11["date"] == tanggal]
    if row_day.empty:
        raise ValueError(
            f"Tanggal '{tanggal}' tidak ditemukan pada T11_alarm_harian_test.csv "
            f"(rentang: {t11['date'].min()} s.d. {t11['date'].max()})."
        )
    r = row_day.iloc[0]
    day_df = df.loc[df["timestamp"].str.startswith(tanggal)].copy()
    hari = DAY_ID[int(day_df["ts"].iloc[0].dayofweek)]
    active = day_df.loc[day_df["prediction"] == 1]

    print("=" * 72)
    print(f"TAHAP 3 (1:45–3:00) | AGREGASI ALARM HARIAN — {tanggal} ({hari})")
    print("=" * 72)
    print(f"Jumlah slot pada tanggal ini : {int(r['slots'])} slot (hari lengkap: {bool(r['complete_day'])})")
    print(f"Aturan alarm per slot        : p >= {format_id_num(DEFAULT_THRESHOLD, 2)}")
    print(f"Jumlah alarm aktif           : {int(r['alarms'])} / {int(r['slots'])} slot ({int(r['alarms'])/int(r['slots'])*100:.1f}%)")
    print(f"Batas kapasitas operasional  : {DAILY_CAPACITY} alarm/hari -> over_capacity = {bool(r['over_capacity'])}")
    if not active.empty:
        print(f"Rentang waktu alarm aktif    : {active['timestamp'].min()[11:16]} s.d. {active['timestamp'].max()[11:16]}")
        print(f"Probabilitas min–max (aktif) : {format_id_num(active['probability'].min(), 4)} s.d. {format_id_num(active['probability'].max(), 4)}")
        oc = active["outcome"].value_counts().to_dict()
        print(f"Hasil inspeksi alarm hari ini: TP={oc.get('TP', 0)}, FP={oc.get('FP', 0)}")
    else:
        print("Rentang waktu alarm aktif    : Tidak ada alarm aktif pada tanggal ini.")
    fn_cnt = int((day_df["outcome"] == "FN").sum())
    tn_cnt = int((day_df["outcome"] == "TN").sum())
    print(f"Slot non-alarm hari ini      : TN={tn_cnt}, FN={fn_cnt}")

    print("-" * 72)
    print("Ringkasan agregat seluruh periode test (T11_alarm_harian_test.csv):")
    print(f"  Total hari lengkap         : {len(t11)} hari ({int(t11['slots'].sum())} slot)")
    print(f"  Total alarm aktif          : {int(t11['alarms'].sum())} alarm (puncak: {int(t11['alarms'].max())} alarm/hari)")
    print(f"  Hari melebihi batas (>{DAILY_CAPACITY})  : {int(t11['over_capacity'].sum())} / {len(t11)} hari")
    dist = t11["alarms"].value_counts().sort_index().to_dict()
    print(f"  Distribusi alarm/hari      : {dist}")
    print("=" * 72)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Demo CLI Tugas 15 — Sistem Alarm Konsumsi Energi Industri Baja"
    )
    parser.add_argument("--uas-dir", type=str, default=None, help="Path folder 'UAS Pembelajaran Mesin'")
    parser.add_argument("--ringkasan", action="store_true", help="Tahap 1: Tampilkan ringkasan artefak & reproduksi")
    parser.add_argument("--demo-default", action="store_true", help="Tahap 2: Jalankan sampel normal (TN) & alarm aktif (TP)")
    parser.add_argument("--timestamp", type=str, default=None, help="Tahap 2: Prediksi untuk satu timestamp spesifik (YYYY-MM-DD HH:MM:SS)")
    parser.add_argument("--tampilkan-gagal", action="store_true", help="Sertakan contoh kontras kegagalan (FN akhir pekan)")
    parser.add_argument("--ungkap-aktual", action="store_true", default=True, help="Tampilkan nilai aktual Usage_kWh pasca-slot (default: True)")
    parser.add_argument("--sembunyikan-aktual", action="store_true", help="Sembunyikan nilai aktual untuk simulasi interaktif")
    parser.add_argument("--harian", type=str, nargs="?", const="2018-10-29", default=None, help="Tahap 3: Agregasi alarm harian (default: 2018-10-29)")
    args = parser.parse_args()

    uas_dir = resolve_uas_dir(args.uas_dir)
    reveal = not args.sembunyikan_aktual

    if not any([args.ringkasan, args.demo_default, args.timestamp, args.harian]):
        # Jalankan seluruh alur demo 3 menit secara berurutan jika tidak ada flag
        show_ringkasan(uas_dir)
        show_demo_default(uas_dir, reveal_actual=reveal, include_failure=True)
        show_harian(uas_dir, "2018-10-29")
        return 0

    if args.ringkasan:
        show_ringkasan(uas_dir)
    if args.demo_default:
        show_demo_default(uas_dir, reveal_actual=reveal, include_failure=args.tampilkan_gagal)
    if args.timestamp:
        df = load_predictions(uas_dir)
        show_sample(df, args.timestamp, reveal_actual=reveal, label="PILIHAN PENGGUNA")
    if args.harian:
        show_harian(uas_dir, args.harian)
    return 0


if __name__ == "__main__":
    sys.exit(main())

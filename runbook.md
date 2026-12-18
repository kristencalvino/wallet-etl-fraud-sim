# Runbook: ETL Daily Transactions Pipeline

## 1. Tujuan
Menangani kegagalan atau anomali data pada proses ETL transaksi harian (`src/etl_pipeline.py`) agar data yang dipakai untuk analisis atau investigasi tetap akurat, lengkap, dan tidak ganda.

## 2. Gejala Umum
- File output bersih tidak ter-update sesuai jadwal.
- Muncul `[ERROR]` di `pipeline.log`.
- Jumlah baris di `rejected_rows.csv` melonjak tidak wajar.

## 3. Langkah Pengecekan (Triage)
1. **Cek Log Error:** Buka `pipeline.log`, catat waktu kejadian dan pesan error terakhir.
2. **Cek Upstream Source:** Pastikan `data/transactions_dummy.csv` tersedia, tidak kosong, dan nama kolom sesuai skema (`tx_id`, `user_id`, `amount`, `status`, `device_id`, `location`, `created_at`).
3. **Cek Data Rejected:** Buka `rejected_rows.csv` dan lihat kolom `reject_reason` (`missing_required_field` vs `duplicate_tx_id`).
4. **Cek Idempotency Sebelum Rerun:** Pastikan menjalankan ulang skrip tidak menyebabkan data ganda di tujuan (output saat ini menimpa file bersih & membuang duplikat `tx_id`).

## 4. Kriteria Eskalasi ke Senior Engineer
Segera eskalasi jika:
- File sumber transaksi tidak muncul lebih dari 30 menit dari jadwal.
- Perubahan skema kolom terjadi tanpa pemberitahuan.
- Proporsi `rejected_rows.csv` lebih dari 5% dari total transaksi harian.

## 5. Format Laporan Singkat (Post-Incident Note)
- **Waktu Insiden:** YYYY-MM-DD HH:MM
- **Dampak:** Jumlah baris atau tabel terdampak
- **Akar Masalah:** Contoh: duplikat `tx_id` atau `amount` kosong
- **Tindakan & Status:** Selesai rerun atau menunggu perbaikan upstream

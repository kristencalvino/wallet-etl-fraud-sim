# Fraud Triage Summary (Simulated Dataset)

> **Disclaimer:** Dibuat dari dataset dummy/simulasi untuk keperluan latihan investigasi dan portofolio magang.

## 1. Ringkasan Data & Prioritas Tiket
- **Total data mentah:** 13 baris transaksi
- **Data bersih:** 11 baris
- **Data terisolasi:** 1 duplikat (`TX009`) dan 1 nilai kosong (`TX010`)

| Prioritas | User ID | Kategori Anomali | Ringkasan Indikator | Rekomendasi Tindakan |
| :--- | :--- | :--- | :--- | :--- |
| **P1 (High)** | `U103` | Brute Force / Card Testing + High Value | 3x `FAILED` beruntun (02:01–02:03) lalu 1x `SUCCESS` Rp5.000.000 (02:05) | Hold sementara, verifikasi OTP/biometrik, tinjau sumber dana |
| **P1 (High)** | `U104` | Account Takeover (Multi-Device & Lokasi) | Pindah dari `DEV_D` (Jakarta Pusat, 13:00) ke `DEV_Z` (Medan, 13:04), nominal naik 25x (Rp100.000 -> Rp2.500.000) | Bekukan sementara akses `DEV_Z`, hubungi pemilik akun |
| **P3 (Low)** | `U105` | Anomali Data (`NULL`) | `TX010` berstatus `SUCCESS` tetapi `amount` kosong | Eskalasi ke tim Data/IT untuk rekonsiliasi log |

## 2. Kronologi Singkat
- **`U103` (`TX004`–`TX007`):** Percobaan gagal berulang pada jam dini hari mengindikasikan *testing* sebelum transaksi besar. Cek juga keterkaitan `DEV_C` dengan akun lain.
- **`U104` (`TX008`–`TX009`):** Perpindahan Jakarta Pusat ke Medan dalam 4 menit tidak wajar secara fisik; `TX009` juga tercatat ganda di data mentah sehingga perlu dibersihkan sebelum hitung estimasi kerugian.

## 3. Usulan Perbaikan Proses
- Pasang *alert* aturan dasar: `>= 3 FAILED dalam 5 menit`, perpindahan lokasi jauh dalam waktu singkat, dan transaksi `>= Rp2.000.000` dari perangkat baru.
- Pisahkan antrean tiket *data error* (`TX010`) dari tiket *fraud* agar fokus investigasi tidak terpecah.

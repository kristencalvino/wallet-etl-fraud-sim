# 3. Daftar 5 query SQL
queries = {
    "1. Cek Duplikat (Data Engineer)": """
        SELECT tx_id, COUNT(*) AS jumlah_muncul
        FROM transactions
        GROUP BY tx_id
        HAVING COUNT(*) > 1;
    """,
    "2. Cek Data NULL (Data Engineer)": """
        SELECT *
        FROM transactions
        WHERE amount IS NULL OR user_id IS NULL OR status IS NULL;
    """,
    "3. Nominal Tidak Wajar >= 2 Juta (Fraud)": """
        SELECT tx_id, user_id, amount, device_id, location, created_at
        FROM transactions
        WHERE amount >= 2000000 AND status = 'SUCCESS'
        ORDER BY amount DESC;
    """,
    "4. Gagal >= 3x Beruntun (Fraud / Brute Force)": """
        SELECT user_id, device_id, COUNT(*) AS total_gagal
        FROM transactions
        WHERE status = 'FAILED'
        GROUP BY user_id, device_id
        HAVING COUNT(*) >= 3;
    """,
    "5. Multi-Device / Multi-Lokasi (Account Takeover)": """
        SELECT user_id,
               COUNT(DISTINCT device_id) AS jumlah_device,
               COUNT(DISTINCT location) AS jumlah_lokasi
        FROM transactions
        GROUP BY user_id
        HAVING COUNT(DISTINCT device_id) > 1 OR COUNT(DISTINCT location) > 1;
    """
}

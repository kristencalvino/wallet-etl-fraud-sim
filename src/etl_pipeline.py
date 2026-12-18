import pandas as pd
import logging
from datetime import datetime

# Setup logging ke file dan terminal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("pipeline.log"),
        logging.StreamHandler()
    ]
)

def run_etl(input_path="transactions_dummy.csv"):
    logging.info("Pipeline ETL dimulai.")
    try:
        # 1. EXTRACT
        df = pd.read_csv(input_path)
        total_raw = len(df)
        logging.info(f"Extract selesai: {total_raw} baris dibaca dari {input_path}.")

        # 2. TRANSFORM & DATA QUALITY CHECK
        # Pisahkan baris dengan nilai kosong di kolom wajib
        required_cols = ["tx_id", "user_id", "amount", "status", "created_at"]
        rejected_df = df[df[required_cols].isna().any(axis=1)].copy()
        rejected_df["reject_reason"] = "missing_required_field"

        valid_df = df.dropna(subset=required_cols).copy()

        # Buang duplikat tx_id (simpan kemunculan pertama)
        dup_mask = valid_df.duplicated(subset=["tx_id"], keep="first")
        dup_df = valid_df[dup_mask].copy()
        dup_df["reject_reason"] = "duplicate_tx_id"

        # Gabungkan semua baris yang ditolak
        all_rejected = pd.concat([rejected_df, dup_df], ignore_index=True)

        # Data bersih
        clean_df = valid_df[~dup_mask].copy()
        clean_df["amount"] = pd.to_numeric(clean_df["amount"], errors="coerce")
        clean_df["created_at"] = pd.to_datetime(clean_df["created_at"], errors="coerce")

        # 3. LOAD
        clean_df.to_csv("clean_transactions.csv", index=False)
        all_rejected.to_csv("rejected_rows.csv", index=False)

        logging.info(
            f"Load selesai | Clean: {len(clean_df)} baris | Rejected: {len(all_rejected)} baris "
            f"(null={len(rejected_df)}, duplicate={len(dup_df)})."
        )
        logging.info("Pipeline ETL selesai dengan status SUCCESS.")

    except FileNotFoundError:
        logging.error(f"File tidak ditemukan: {input_path}. Periksa upstream source.")
    except Exception as e:
        logging.exception(f"Pipeline gagal dengan error: {e}")

if __name__ == "__main__":
    run_etl()

import pandas as pd

# 1. Cek log
with open("pipeline.log", "r") as f:
    print(f.read())

# 2. Lihat hasil clean & rejected
print("=== CLEAN ===")
display(pd.read_csv("clean_transactions.csv"))

print("=== REJECTED ===")
display(pd.read_csv("rejected_rows.csv"))

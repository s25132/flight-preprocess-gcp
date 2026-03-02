import os
import pandas as pd
from google.cloud import storage

BUCKET = os.environ.get("BUCKET", "flight_india_dataset")
RAW_BLOB = os.environ.get("RAW_BLOB", "raw/Clean_Dataset.csv")
OUT_BLOB = os.environ.get("OUT_BLOB", "processed/flights_processed.parquet")

def download_blob(bucket, blob_name, dest):
    client = storage.Client()
    blob = client.bucket(bucket).blob(blob_name)
    blob.download_to_filename(dest)

def upload_blob(bucket, src, blob_name):
    client = storage.Client()
    blob = client.bucket(bucket).blob(blob_name)
    blob.upload_from_filename(src)

def main():
    raw_path = "/tmp/raw.csv"
    out_path = "/tmp/out.parquet"

    download_blob(BUCKET, RAW_BLOB, raw_path)

    df = pd.read_csv(raw_path)
    df["row_count"] = len(df)

    df.to_parquet(out_path, index=False)
    upload_blob(BUCKET, out_path, OUT_BLOB)

    print("Processing finished successfully")

if __name__ == "__main__":
    main()
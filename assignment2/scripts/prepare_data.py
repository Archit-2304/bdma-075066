"""
Assignment 2 data preparation
Input: data/raw/Online Retail.xlsx
Output: data/processed/online_retail_clean.csv and results/data_quality_log.json
Run: python scripts/prepare_data.py
"""
from pathlib import Path
import pandas as pd
import json

ROOT = Path(__file__).resolve().parents[1]
src = ROOT / "data" / "raw" / "Online Retail.xlsx"
out_dir = ROOT / "data" / "processed"
results_dir = ROOT / "results"
out_dir.mkdir(parents=True, exist_ok=True)
results_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_excel(src)
raw_rows = len(df)
df.columns = [str(c).strip() for c in df.columns]
for col in ["InvoiceNo", "StockCode", "Country"]:
    df[col] = df[col].astype(str).str.strip()

duplicates = int(df.duplicated().sum())
df = df.drop_duplicates()
after_dedup = len(df)

cancel_mask = df["InvoiceNo"].str.upper().str.startswith("C")
cancellations = int(cancel_mask.sum())
df = df.loc[~cancel_mask].copy()
after_cancel = len(df)

before_valid = len(df)
df = df.loc[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)].copy()
df = df.loc[df["InvoiceDate"].notna() & df["InvoiceNo"].notna()
            & df["StockCode"].notna() & df["Country"].notna()].copy()
invalid_removed = before_valid - len(df)

df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["CustomerID"] = pd.to_numeric(df["CustomerID"], errors="coerce").astype("Int64")
df = df.rename(columns={
    "InvoiceNo":"invoiceNo", "StockCode":"stockCode", "Description":"description",
    "Quantity":"quantity", "InvoiceDate":"invoiceDate", "UnitPrice":"unitPrice",
    "CustomerID":"customerId", "Country":"country", "Revenue":"revenue"
})
df["invoiceDate"] = pd.to_datetime(df["invoiceDate"]).dt.strftime("%Y-%m-%dT%H:%M:%S")
df.to_csv(out_dir / "online_retail_clean.csv", index=False)

log = {
    "raw_rows": raw_rows, "exact_duplicates_removed": duplicates,
    "rows_after_deduplication": after_dedup,
    "cancellation_rows_removed": cancellations,
    "rows_after_cancellation_exclusion": after_cancel,
    "invalid_quantity_price_or_required_field_rows_removed": invalid_removed,
    "clean_rows": len(df),
    "missing_customer_ids_retained": int(df["customerId"].isna().sum()),
    "missing_descriptions_retained": int(df["description"].isna().sum()),
    "rules": [
        "Remove exact duplicate rows.",
        "Exclude invoices whose invoice number begins with C (cancellations).",
        "Exclude rows with quantity <= 0 or unit price <= 0 from completed-sales analysis.",
        "Retain missing customer IDs and descriptions; exclude null customer IDs only from customer-level analysis.",
        "Calculate line revenue as quantity multiplied by unit price."
    ]
}
(results_dir / "data_quality_log.json").write_text(json.dumps(log, indent=2))
print(json.dumps(log, indent=2))

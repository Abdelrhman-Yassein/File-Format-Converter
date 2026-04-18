# FILE-FORMAT-CONVERTER
### CSV to JSON Conversion Utility for Retail Database

A Python utility that converts retail database CSV files to JSON (JSONL) format using schema-based column mapping. Supports batch processing of multiple datasets.

---

## Project Structure

```
project/
│
├── data/
│   ├── retail_db/                  # Source data directory
│   │   ├── schemas.json            # Column definitions for all datasets
│   │   ├── orders/
│   │   │   └── part-*             # Raw CSV files
│   │   ├── order_items/
│   │   │   └── part-*
│   │   └── ...                    # Other dataset folders
│   │
│   └── retail_db_json/            # Output directory (auto-created)
│       ├── orders/
│       │   └── *.json
│       ├── order_items/
│       │   └── *.json
│       └── ...
│
├── ffc-venv/                      # Python virtual environment
│
├── app.py                         # Main conversion script
├── requirements.txt               # Python dependencies
└── README.md
```

---

## How It Works

The converter follows this workflow:

1. Loads column schemas from `data/retail_db/schemas.json`
2. For each dataset, finds all `part-*` CSV files in the source directory
3. Reads each CSV file using column names defined in the schema
4. Converts the DataFrame to **JSONL format** (one JSON object per line)
5. Saves output to `data/retail_db_json/{dataset_name}/`

---

## Requirements

- Python 3.14.3
- pandas 3.0.2

---

## Setup

**1. Activate the virtual environment**

```bash
# On macOS / Linux
source ffc-venv/bin/activate

# On Windows
ffc-venv\Scripts\activate
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## Usage

**Convert all datasets**

```bash
python app.py
```

**Convert specific datasets only**

```bash
python app.py '["orders", "order_items"]'
```

**Use custom source / target directories**

```bash
export SRC_BASE_DIR=data/retail_db
export TGT_BASE_DIR=data/retail_db_json
python app.py
```

---

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `SRC_BASE_DIR` | `data/retail_db` | Path to source CSV data |
| `TGT_BASE_DIR` | `data/retail_db_json` | Path to output JSON data |

---

## schemas.json Format

Each dataset must have an entry in `schemas.json` with column definitions and their positions:

```json
{
  "orders": [
    { "column_name": "order_id",       "column_position": 1 },
    { "column_name": "order_date",     "column_position": 2 },
    { "column_name": "order_customer_id", "column_position": 3 },
    { "column_name": "order_status",   "column_position": 4 }
  ],
  "order_items": [
    { "column_name": "order_item_id",         "column_position": 1 },
    { "column_name": "order_item_order_id",   "column_position": 2 },
    { "column_name": "order_item_product_id", "column_position": 3 },
    { "column_name": "order_item_quantity",   "column_position": 4 },
    { "column_name": "order_item_subtotal",   "column_position": 5 },
    { "column_name": "order_item_product_price", "column_position": 6 }
  ]
}
```

---

## Output Format

Each output file is in **JSONL** format — one JSON record per line:

```json
{"order_id": 1, "order_date": "2013-07-25 00:00:00.0", "order_customer_id": 11599, "order_status": "CLOSED"}
{"order_id": 2, "order_date": "2013-07-25 00:00:00.0", "order_customer_id": 256, "order_status": "PENDING_PAYMENT"}
```

---

## Functions

| Function | Description |
|---|---|
| `get_column_name(schemas, ds_name)` | Returns column names sorted by `column_position` |
| `read_csv(file, schemas)` | Reads a CSV file using schema-defined column names |
| `to_json(df, ds_name, file, tgt_base_dir)` | Saves DataFrame as JSONL to the target directory |
| `file_converter(src_base_dir, tgt_base_dir, ds_name)` | Converts all `part-*` files for a single dataset |
| `process_all_files(ds_names)` | Orchestrates batch conversion of all (or selected) datasets |

---

## Error Handling

- If no `part-*` files are found for a dataset, a `NameError` is raised and logged — processing continues for remaining datasets.
- Output directories are created automatically if they do not exist.

---

## Author

**Abdelrhman Yassein** — Data Engineer

## 🤝 Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/abdelrhman-yassein/)

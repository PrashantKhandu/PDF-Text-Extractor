# PDF Text & Table Extraction

## Overview

This project focuses on extracting **plain text** as well as **tabular data** from PDF files.
Many PDFs contain important information embedded in tables, which are not captured properly by simple text extraction. This solution ensures that:

* Text outside tables is extracted accurately
* Tables inside PDFs are detected and extracted
* Table data is converted into structured formats (CSV / DataFrame)

---

## Features

* Extract normal text from PDF pages
* Detect and extract tables from PDFs
* Convert tables into structured formats (CSV / Pandas DataFrame)
* Works with multi-page PDFs
* Handles PDFs containing mixed text and tables

---

## Tech Stack

* **Python**
* **pdfplumber** – for text and table extraction
* **camelot** / **tabula-py** – for advanced table extraction
* **pandas** – for table processing
* **PyPDF2** – optional basic text extraction
* **pymongo** - MongoDB connector
* **pytesseract** - Extract the text from pdf file
---

## Project Folder Structure

```
pdf-text-table-extractor/
│
├── data/
│   ├── input/
│   │   └── sample.pdf
│   │
│   └── output/
│       ├── extracted_text.txt
│       ├── tables/
│       │   ├── table_page_1.csv
│       │   ├── table_page_2.csv
│       │   └── combined_tables.csv
│
├── src/
│   ├── extract_text.py
│   ├── extract_tables.py
│   ├── pdf_utils.py
│
├── requirements.txt
├── README.md
└── main.py
```
---

## File Descriptions

### `main.py`

* Entry point of the application
* Calls text and table extraction modules

### `src/extract_text.py`

* Extracts plain text from PDF pages
* Ignores table regions (if supported)

### `src/extract_tables.py`

* Detects tables inside PDFs
* Extracts tables and saves them as CSV files

### `src/pdf_utils.py`

* Common helper functions
* PDF loading, page iteration, logging utilities

### `data/input/`
* Contains input PDF files

### `data/output/`
* Stores extracted text and tables
---

## Installation

```
pip install -r requirements.txt
```

### `requirements.txt`

```
pdfplumber
camelot-py
tabula-py
pandas
PyPDF2
```

### Output

* Extracted text saved to:
  ```
        data/output/extracted_text.txt
  ```
* Tables saved as:
  ```
        data/output/tables/*.csv
  ```
---

## Table Extraction Approach

1. Identify table regions in each PDF page
2. Extract rows and columns accurately
3. Convert extracted tables into Pandas DataFrames
4. Export tables to CSV for analytics or downstream processing
---

## Example Use Cases

* Financial reports
* Bank statements
* Research papers
* Government PDFs
* Invoices and audit reports

---
## Author

**Prashant Bhoje**
Software Engineer | Big Data, Databricks & PySpark Enthusiast

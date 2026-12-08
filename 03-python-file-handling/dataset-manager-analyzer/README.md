# Dataset Manager & Analyzer

A Python project that manages structured student records in a CSV dataset (`students.csv`), computes summary statistics, and exports analysis results to JSON (`analysis.json`).

## Features

- Automatically initializes `students.csv` with headers if missing
- Full CRUD operations: View, Search, Add (with duplicate ID check), Update, and Delete records
- Input validation for age and marks (`0–100`)
- Compute dataset statistics (total students, average, highest, and lowest marks)
- Export computed statistics to `analysis.json`
- Display dataset metadata (file name, total records, file size, absolute path)

## Concepts Used

- `csv` module (`writer`, `DictReader`, `DictWriter`)
- `json` module (`json.dump`)
- `os` module (`os.path.exists`, `os.path.getsize`, `os.path.abspath`)
- Functions, lists, and dictionaries
- Exception handling (`ValueError`, `FileNotFoundError`, `OSError`)

## How to Run

```bash
python dataset_manager_analyzer.py
```

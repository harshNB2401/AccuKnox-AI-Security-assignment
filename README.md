# AccuKnox AI Security Engineer Assessment

This repository contains my solutions, documented assumptions, and code links for the **AI Security Engineer Trainee** assessment.

---

## Assignment 1: Data Engineering, APIs & SQLite

1. **Books REST API to SQLite (`assignment_1_data_eng/book_store.py`)**  
   Fetches book records in JSON format from a REST API, stores them in SQLite (`books.db`) using parameterized queries, and displays the retrieved rows.
2. **Student Test Scores & Bar Chart (`assignment_1_data_eng/scores_chart.py`)**  
   Fetches student test score records from an API, calculates the class average, and saves a bar chart visualization (`student_scores_chart.png`).
3. **CSV Import to SQLite (`assignment_1_data_eng/csv_to_sqlite.py`)**  
   Reads user records from `sample_users.csv`, validates email formatting, and inserts clean records into SQLite (`users.db`).
4. **Most Complex Python Code**  
   [Automated Market Trend & Data Harvesting Pipeline](https://github.com/harshNB2401/Automated-Market-Trend-And-Data-Harvesting-Pipeline) — Modular Selenium and Pandas harvesting pipeline with session persistence, fallback selectors, and `unittest` mocks.
5. **Most Complex Database Code**  
   [Web Pentest 3NF Relational Telemetry Module](https://github.com/harshNB2401/Web-Application-Penetration-Testing-Automated-Vulnerability-Assessment-Tool) — Normalized 3NF SQLite schema with atomic JSON ingestion, composite indexes, `RANK()` window functions, and MTTR CTE queries.

*(See `ASSUMPTIONS.md` and `assignment_1_data_eng/complexity_pointers.md` for full notes and assumptions.)*

---

## Repository Layout

```text
AccuKnox-AI-Security-assignment/
├── assignment_1_data_eng/
│   ├── book_store.py              # Task 1: REST API -> SQLite
│   ├── scores_chart.py            # Task 2: Scores API -> Average -> Bar Chart
│   ├── csv_to_sqlite.py           # Task 3: CSV Validation -> SQLite
│   ├── sample_users.csv           # Sample input CSV for Task 3
│   ├── books.db                   # Output database from Task 1
│   ├── users.db                   # Output database from Task 3
│   ├── student_scores_chart.png   # Output visualization from Task 2
│   ├── complexity_pointers.md     # Notes on complex Python & DB repositories
│   └── requirements.txt           # Python dependencies
├── ASSUMPTIONS.md                 # Documented assumptions for Assignment 1
└── README.md
```

---

## How to Run Assignment 1 Locally

```bash
git clone https://github.com
cd AccuKnox-AI-Security-assignment
pip install -r assignment_1_data_eng/requirements.txt

python assignment_1_data_eng/book_store.py
python assignment_1_data_eng/scores_chart.py
python assignment_1_data_eng/csv_to_sqlite.py
```

# Documented Assumptions — AccuKnox AI Security Engineer Assessment

Per the assessment instructions, all architectural, data-source, and security assumptions made across Assignment 1, Assignment 2, and Assignment 3 are documented below.

---

## Assignment 1: Data Engineering, APIs & SQLite

### 1. Books REST API to SQLite (`assignment_1_data_eng/book_store.py`)
- **API Source:** Since no specific book API URL was mandated, I used the public Open Library Subjects REST API (`https://openlibrary.org`) to retrieve real JSON records containing `title`, `authors`, and `first_publish_year`.
- **Missing Metadata Handling:** Public book records occasionally omit author lists or publication years. Rather than letting missing fields crash the ingestion loop, the script defaults missing authors to `"Unknown Author"` and stores missing years as SQL `NULL` (`None` in Python).
- **Idempotency & SQL Injection Prevention:** Enforced a `UNIQUE(title, author)` constraint with `INSERT OR IGNORE` so running the script multiple times does not create duplicate rows, and used parameterized `?` queries to prevent SQL injection.

### 2. Student Test Scores & Visualization (`assignment_1_data_eng/scores_chart.py`)
- **Dataset & API Source:** Because no live student-score endpoint was provided, the script queries `https://dummyjson.com` via HTTP `GET` to retrieve real student names and derives reproducible numeric test scores (`0–100`) from user attributes so the pipeline executes genuine network requests without requiring a separate local mock server.
- **Metric & Chart Design:** Calculated the arithmetic mean across all retrieved records (with an empty-list guard against `ZeroDivisionError`) and plotted a high-resolution Matplotlib bar chart (`student_scores_chart.png`) featuring exact bar value labels and a dashed reference line for the class average.

### 3. CSV User Import to SQLite (`assignment_1_data_eng/csv_to_sqlite.py`)
- **Untrusted Input Assumption:** Treated `sample_users.csv` as untrusted external input. Intentionally included malformed email syntax and a duplicate email row in `sample_users.csv` to verify that whitespace trimming, regex email validation, and `UNIQUE(email)` constraints filter out bad data cleanly without halting execution.
- **Relative Paths:** All database (`books.db`, `users.db`), CSV, and chart paths are resolved relative to the repository root so the scripts run identically across Windows, Linux, and macOS environments.

---

## Assignment 2: LLM Chatbot & Vector Database Selection

- **Security-First Chatbot Assumption:** Assumed the LLM chatbot operates in an enterprise environment where untrusted user prompts interact with internal knowledge bases and APIs—requiring input guardrails (prompt-injection checks and PII/secret redaction) and a least-privilege tool sandbox alongside standard RAG and memory layers.
- **Vector Database Workload Assumption:** Defined a realistic security-triage scenario (5 million incident playbooks, CVE advisories, and adversarial prompt signatures requiring `<30 ms` query latency, strict `tenant_id` and `severity` metadata filtering, and self-hosted Zero Trust deployment) to evaluate **Qdrant** against **pgvector** and **Pinecone**.

---

## Assignment 3: Project Showcase

- **Reference Project:** Selected the **Automated Market Trend & Data Harvesting Pipeline (MTRM)** (`https://github.com/harshNB2401/Automated-Market-Trend-And-Data-Harvesting-Pipeline`) as a production-grade example of handling dynamic DOM changes, session persistence, rate limits, and noisy data normalization at 95%+ uptime.

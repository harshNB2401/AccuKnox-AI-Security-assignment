# Complex Code Links (Problem Statement 1)

## 1. Most Complex Python Code
- **Link:** https://github.com/harshNB2401/Automated-Market-Trend-And-Data-Harvesting-Pipeline
- **Key Files:** `src/scraper.py`, `src/browser.py`, `src/parser.py`, `src/main.py`, `tests/`

### Why It Was Tricky to Build
- Dynamic web pages and network requests fail unpredictably, so I split browser setup, scraping, parsing, and output export into separate modules rather than keeping everything in one script.
- Parsing abbreviated engagement counts (like `"1.2K"` or `"2.5M"`) and handling missing fields without crashing required defensive checks and fallback XPath/JS selectors.
- Managing persistent session cookies and credentials safely via `.env` variables while keeping unit tests fast with `unittest` mocks took careful isolation.

---

## 2. Most Complex Database Code
- **Link:** https://github.com/harshNB2401/Web-Application-Penetration-Testing-Automated-Vulnerability-Assessment-Tool
- **Key Files:** `database/schema.sql`, `database/db_manager.py`, `database/analytics_queries.sql`

### Why It Was Tricky to Build
- Instead of storing scan outputs in flat files, I normalized the telemetry across 4 related tables (`targets`, `scan_sessions`, `findings`, `remediation_logs`) in 3NF with strict `FOREIGN KEY` and `CHECK` constraints.
- Writing `db_manager.py` to parse category-based scanner reports inside atomic transactions (`with self.conn:`) and parameterized queries ensured failed runs roll back without corrupting data.
- Building analytical SQL queries using `LEFT JOIN` + `HAVING`, `RANK() OVER (PARTITION BY ...)` window functions, and `WITH` CTEs to calculate Mean Time to Remediate (MTTR) required careful timestamp and aggregation logic.

# Most Complex Python & Database Code

## Most Complex Python Code
Link: https://github.com/harshNB2401/Automated-Market-Trend-And-Data-Harvesting-Pipeline

Why it was tricky to build:
- Dynamic web pages and network calls fail unpredictably, so I had to split browser setup, scraping, parsing, and output writing into separate files instead of keeping everything in one script.
- Parsing engagement text like "1.2K" or missing fields without crashing the whole run took defensive checks and fallback selectors.
- Keeping credentials and session data out of Git while still making the script easy to run locally required env-based config and careful `.gitignore` rules.

## Most Complex Database Code
Link: https://github.com/harshNB2401/<your-repo-or-sql-file-link>

Why it was tricky to build:
- Designing tables with proper primary/unique keys and types so repeated runs don't create duplicate or broken records.
- Using parameterized queries and transactions so bad or special-character inputs don't corrupt the database or fail mid-batch.
- Writing clear queries/filters to pull only the exact records needed without messy post-processing.
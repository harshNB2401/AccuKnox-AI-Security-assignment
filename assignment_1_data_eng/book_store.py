from pathlib import Path
import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json?q=python&limit=10"
DB_PATH = Path(__file__).resolve().parent / "books.db"
FALLBACK_BOOKS = [
    ("Clean Code", "Robert C. Martin", 2008),
    ("Automate the Boring Stuff with Python", "Al Sweigart", 2015),
]
def fetch_books() -> list[tuple[str, str, int | None]]:
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        print(f"API request failed ({exc}). Using fallback sample books.")
        return FALLBACK_BOOKS

    books: list[tuple[str, str, int | None]] = []
    for doc in payload.get("docs", []):
        title = doc.get("title")
        if not title:
            continue

        authors = doc.get("author_name")
        if isinstance(authors, list) and authors:
            author = ", ".join(str(a) for a in authors)
        else:
            author = "Unknown"

        year = doc.get("first_publish_year")
        publication_year = year if isinstance(year, int) else None

        books.append((str(title).strip(), author, publication_year))

    return books if books else FALLBACK_BOOKS
def init_db(conn: sqlite3.Connection) -> None:
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication_year INTEGER,
                UNIQUE(title, author, publication_year)
            )
            """
        )
def save_and_display_books(
    conn: sqlite3.Connection, books: list[tuple[str, str, int | None]]
) -> None:
    with conn:
        conn.executemany(
            """
            INSERT OR IGNORE INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
            """,
            books,
        )

    rows = conn.execute(
        "SELECT id, title, author, publication_year FROM books ORDER BY id"
    ).fetchall()

    print(f"\nStored Books in SQLite ({len(rows)} total):")
    print("-" * 75)
    for book_id, title, author, year in rows:
        year_str = str(year) if year is not None else "N/A"
        print(f"{book_id:>2} | {title[:35]:<35} | {author[:22]:<22} | {year_str}")
def main() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        init_db(conn)
        books = fetch_books()
        save_and_display_books(conn, books)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
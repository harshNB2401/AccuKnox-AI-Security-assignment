import csv
from pathlib import Path
import sqlite3

CSV_PATH = Path(__file__).resolve().parent / "sample_users.csv"
DB_PATH = Path(__file__).resolve().parent / "users.db"

def load_users_from_csv(csv_path: Path) -> list[tuple[str, str]]:
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    valid_users: list[tuple[str, str]] = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row_num, row in enumerate(reader, start=2):
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()

            if not name or "@" not in email or "." not in email.split("@")[-1]:
                print(f"Skipping invalid row {row_num}: {row}")
                continue

            valid_users.append((name, email))

    return valid_users
def init_db(conn: sqlite3.Connection) -> None:
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
            """
        )


def import_and_display_users(conn: sqlite3.Connection, users: list[tuple[str, str]]) -> None:
    with conn:
        conn.executemany(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            users,
        )

    rows = conn.execute(
        "SELECT id, name, email FROM users ORDER BY id"
    ).fetchall()

    print(f"\nStored Users in SQLite ({len(rows)} total):")
    print("-" * 60)
    for user_id, name, email in rows:
        print(f"{user_id:>2} | {name:<22} | {email}")

def main() -> None:
    users = load_users_from_csv(CSV_PATH)
    conn = sqlite3.connect(DB_PATH)
    try:
        init_db(conn)
        import_and_display_users(conn, users)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
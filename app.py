import sqlite3
from pathlib import Path
from datetime import date

DB_PATH = "library.db"


def get_connection():
    """Open a connection to the SQLite database."""
    return sqlite3.connect(DB_PATH)


def init_db(conn: sqlite3.Connection):
    """Create tables if they do not already exist."""
    cur = conn.cursor()

    # Authors table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS authors (
            author_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            name           TEXT NOT NULL,
            country        TEXT
        );
    """)

    # Members table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS members (
            member_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name      TEXT NOT NULL,
            join_date      DATE NOT NULL
        );
    """)

    # Books table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id        INTEGER PRIMARY KEY AUTOINCREMENT,
            title          TEXT NOT NULL,
            author_id      INTEGER NOT NULL,
            published_year INTEGER,
            genre          TEXT,
            FOREIGN KEY (author_id) REFERENCES authors(author_id)
        );
    """)

    # Loans table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS loans (
            loan_id     INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id     INTEGER NOT NULL,
            member_id   INTEGER NOT NULL,
            loan_date   DATE NOT NULL,
            due_date    DATE NOT NULL,
            return_date DATE,
            FOREIGN KEY (book_id) REFERENCES books(book_id),
            FOREIGN KEY (member_id) REFERENCES members(member_id)
        );
    """)

    conn.commit()


def seed_data(conn: sqlite3.Connection):
    """Insert sample data if the tables are empty."""
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM authors;")
    (author_count,) = cur.fetchone()
    if author_count > 0:
        # Assume data already exists; don't insert again
        return

    # Authors
    cur.executemany("""
        INSERT INTO authors (name, country)
        VALUES (?, ?);
    """, [
        ("J. K. Rowling", "United Kingdom"),
        ("Brandon Sanderson", "United States"),
        ("Agatha Christie", "United Kingdom"),
    ])

    # Members
    cur.executemany("""
        INSERT INTO members (full_name, join_date)
        VALUES (?, ?);
    """, [
        ("Alice Johnson", "2024-01-10"),
        ("Brian Smith",   "2024-02-05"),
        ("Carla Rivera",  "2024-03-20"),
    ])

    # Books
    cur.executemany("""
        INSERT INTO books (title, author_id, published_year, genre)
        VALUES (?, ?, ?, ?);
    """, [
        ("Harry Potter and the Sorcerer's Stone", 1, 1997, "Fantasy"),
        ("Harry Potter and the Chamber of Secrets", 1, 1998, "Fantasy"),
        ("Mistborn: The Final Empire", 2, 2006, "Fantasy"),
        ("The Way of Kings", 2, 2010, "Fantasy"),
        ("Murder on the Orient Express", 3, 1934, "Mystery"),
    ])

    # Loans
    cur.executemany("""
        INSERT INTO loans (book_id, member_id, loan_date, due_date, return_date)
        VALUES (?, ?, ?, ?, ?);
    """, [
        (1, 1, "2024-04-01", "2024-04-15", "2024-04-10"),
        (2, 1, "2024-04-20", "2024-05-05", None),
        (3, 2, "2024-04-05", "2024-04-19", "2024-04-22"),
        (4, 3, "2024-05-01", "2024-05-15", None),
        (5, 2, "2024-05-03", "2024-05-17", "2024-05-16"),
    ])

    conn.commit()


def show_books_with_authors(conn: sqlite3.Connection):
    """Retrieve and print all books with their authors (SELECT + JOIN)."""
    print("\nAll books with authors:")
    cur = conn.cursor()
    cur.execute("""
        SELECT b.book_id, b.title, a.name AS author_name, b.genre
        FROM books b
        JOIN authors a ON b.author_id = a.author_id
        ORDER BY a.name, b.title;
    """)
    rows = cur.fetchall()
    for book_id, title, author_name, genre in rows:
        print(f"[{book_id}] {title} ({genre}) - {author_name}")


def add_new_member(conn: sqlite3.Connection, full_name: str):
    """Insert a new member (INSERT)."""
    print(f"\nAdding new member: {full_name}")
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO members (full_name, join_date)
        VALUES (?, ?);
    """, (full_name, date.today().isoformat()))
    conn.commit()
    print(f"New member_id = {cur.lastrowid}")
    return cur.lastrowid


def update_member_name(conn: sqlite3.Connection, member_id: int, new_name: str):
    """Update a member's name (UPDATE)."""
    print(f"\nUpdating member {member_id} name to '{new_name}'")
    cur = conn.cursor()
    cur.execute("""
        UPDATE members
        SET full_name = ?
        WHERE member_id = ?;
    """, (new_name, member_id))
    conn.commit()
    print(f"Rows updated: {cur.rowcount}")


def delete_one_loan(conn: sqlite3.Connection):
    """Delete a single loan record (DELETE)."""
    print("\nDeleting one loan record (if any exist).")
    cur = conn.cursor()
    cur.execute("SELECT loan_id FROM loans LIMIT 1;")
    row = cur.fetchone()
    if not row:
        print("No loans to delete.")
        return

    (loan_id,) = row
    cur.execute("DELETE FROM loans WHERE loan_id = ?;", (loan_id,))
    conn.commit()
    print(f"Deleted loan_id = {loan_id}")


def show_loans_with_members(conn: sqlite3.Connection):
    """Show current loans with member and book info (JOIN)."""
    print("\nCurrent loans (with members and books):")
    cur = conn.cursor()
    cur.execute("""
        SELECT m.full_name, b.title, l.loan_date, l.due_date, l.return_date
        FROM loans l
        JOIN members m ON l.member_id = m.member_id
        JOIN books b   ON l.book_id = b.book_id
        ORDER BY l.loan_date;
    """)
    rows = cur.fetchall()
    for full_name, title, loan_date, due_date, return_date in rows:
        status = "returned" if return_date else "out"
        print(f"{full_name} - '{title}' on {loan_date} (due {due_date}) [{status}]")


def show_loan_counts_per_member(conn: sqlite3.Connection):
    """Use an aggregate function (COUNT) to summarize data."""
    print("\nTotal loans per member:")
    cur = conn.cursor()
    cur.execute("""
        SELECT m.full_name, COUNT(l.loan_id) AS total_loans
        FROM members m
        LEFT JOIN loans l ON m.member_id = l.member_id
        GROUP BY m.full_name
        ORDER BY total_loans DESC;
    """)
    rows = cur.fetchall()
    for full_name, total_loans in rows:
        print(f"{full_name}: {total_loans} loan(s)")


def main():
    # Create DB file if it doesn't exist yet
    if not Path(DB_PATH).exists():
        print(f"Creating new SQLite database at '{DB_PATH}'")

    with get_connection() as conn:
        init_db(conn)
        seed_data(conn)

        # Demonstrate SELECT + JOIN
        show_books_with_authors(conn)

        # Demonstrate INSERT
        new_member_id = add_new_member(conn, "Daniel Green")

        # Demonstrate UPDATE
        update_member_name(conn, new_member_id, "Daniel Greene")

        # Demonstrate DELETE
        delete_one_loan(conn)

        # Demonstrate JOIN again (loans with members + books)
        show_loans_with_members(conn)

        # Demonstrate aggregate (COUNT)
        show_loan_counts_per_member(conn)


if __name__ == "__main__":
    main()

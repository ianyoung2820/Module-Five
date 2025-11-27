-- 1. Basic SELECT: list all books
SELECT book_id, title, published_year, genre
FROM books
ORDER BY published_year;

-- 2. JOIN: list all books with their authors
SELECT
    b.book_id,
    b.title,
    a.name AS author_name,
    b.genre
FROM books b
JOIN authors a ON b.author_id = a.author_id
ORDER BY a.name, b.title;

-- 3. Filtered JOIN: all books currently checked out (return_date IS NULL)
SELECT
    l.loan_id,
    m.full_name AS member,
    b.title,
    l.loan_date,
    l.due_date
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b   ON l.book_id = b.book_id
WHERE l.return_date IS NULL
ORDER BY l.due_date;

-- 4. Aggregate: how many books each member has checked out (all-time)
SELECT
    m.full_name,
    COUNT(l.loan_id) AS total_loans
FROM members m
LEFT JOIN loans l ON m.member_id = l.member_id
GROUP BY m.full_name
ORDER BY total_loans DESC;

-- 5. Aggregate with filter: late returns
SELECT
    m.full_name,
    b.title,
    l.loan_date,
    l.due_date,
    l.return_date
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b   ON l.book_id = b.book_id
WHERE l.return_date IS NOT NULL
  AND l.return_date > l.due_date
ORDER BY l.return_date;

-- 6. Insert a new member (CRUD - CREATE)
INSERT INTO members (full_name, join_date)
VALUES ('Daniel Green', CURRENT_DATE);

-- 7. Update a due date (CRUD - UPDATE)
UPDATE loans
SET due_date = due_date + INTERVAL '3 days'
WHERE loan_id = 2;

-- 8. Delete a loan record (CRUD - DELETE) - maybe use this only in demo
DELETE FROM loans
WHERE loan_id = 5;

-- 9. Slightly more complex example: number of books per author
SELECT
    a.name AS author_name,
    COUNT(b.book_id) AS book_count
FROM authors a
LEFT JOIN books b ON a.author_id = b.author_id
GROUP BY a.name
ORDER BY book_count DESC;

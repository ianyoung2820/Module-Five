-- Optional: create and use a database (depends on your DB system)
-- PostgreSQL:
-- CREATE DATABASE library_db;
-- \c library_db;

-- MySQL:
-- CREATE DATABASE library_db;
-- USE library_db;

-- Drop tables if they already exist (for easy re-runs)
DROP TABLE IF EXISTS loans;
DROP TABLE IF EXISTS books;
DROP TABLE IF EXISTS members;
DROP TABLE IF EXISTS authors;

-- Authors table
CREATE TABLE authors (
    author_id      SERIAL PRIMARY KEY,
    name           VARCHAR(100) NOT NULL,
    country        VARCHAR(50)
);

-- Members table
CREATE TABLE members (
    member_id      SERIAL PRIMARY KEY,
    full_name      VARCHAR(100) NOT NULL,
    join_date      DATE NOT NULL
);

-- Books table
CREATE TABLE books (
    book_id        SERIAL PRIMARY KEY,
    title          VARCHAR(200) NOT NULL,
    author_id      INTEGER NOT NULL,
    published_year INTEGER,
    genre          VARCHAR(50),
    CONSTRAINT fk_books_authors
        FOREIGN KEY (author_id) REFERENCES authors(author_id)
);

-- Loans table
CREATE TABLE loans (
    loan_id        SERIAL PRIMARY KEY,
    book_id        INTEGER NOT NULL,
    member_id      INTEGER NOT NULL,
    loan_date      DATE NOT NULL,
    due_date       DATE NOT NULL,
    return_date    DATE,
    CONSTRAINT fk_loans_books
        FOREIGN KEY (book_id) REFERENCES books(book_id),
    CONSTRAINT fk_loans_members
        FOREIGN KEY (member_id) REFERENCES members(member_id)
);

# Overview

For this project, I wanted to get more practical experience working with a real relational database from inside a program, not just by running SQL by hand. I built a small “library” system where a Python script talks to a SQLite database and keeps track of authors, books, members, and book loans. The script creates the tables if they don’t exist, inserts some sample data, and then runs a series of queries to show what’s in the database.

The main program is `app.py`. When I run it, it connects to a local SQLite file called `library.db`, builds the schema, and seeds the database the first time. After that, it demonstrates how to insert a new member, update that member’s name, delete a loan record, and query the database using joins and aggregate functions. The output is printed in the terminal so it’s easy to see what each query is doing.

My purpose in writing this software was to practice how an actual application builds SQL commands, sends them to the database, receives results, and then uses those results in a useful way. I also wanted to get more comfortable with basic CRUD operations, joins between tables, and simple reporting using aggregate functions.

[Software Demo Video](https://youtube.com/YOUR_LINK_HERE)

# Relational Database

I used a **SQLite** relational database for this project because it is lightweight and easy to use with Python. The database is stored in a single file named `library.db` in the project folder. The Python script connects to it using the built-in `sqlite3` module.

The database has four tables:

- **authors**  
  Stores information about book authors.  
  Columns: `author_id` (primary key), `name`, `country`.

- **members**  
  Stores information about library members.  
  Columns: `member_id` (primary key), `full_name`, `join_date`.

- **books**  
  Stores information about books and links each book to an author.  
  Columns: `book_id` (primary key), `title`, `author_id`, `published_year`, `genre`.  
  `author_id` is a foreign key referencing `authors(author_id)`.

- **loans**  
  Tracks which member borrowed which book and when.  
  Columns: `loan_id` (primary key), `book_id`, `member_id`, `loan_date`, `due_date`, `return_date`.  
  `book_id` and `member_id` are foreign keys referencing `books(book_id)` and `members(member_id)`.

Together, these tables form a simple relational model that shows how data about authors, books, and members is connected through keys and relationships.

# Development Environment

I used **Python 3** and the built-in **sqlite3** library to develop this project. The code was written and tested in **Visual Studio Code** on Windows, using the Python extension for linting and running the script.

- Programming language: **Python**
- Database: **SQLite** (via `library.db` file)
- Libraries:
  - `sqlite3` for database connections and SQL commands
  - `pathlib` for working with the database file path
  - `datetime` for setting member join dates

To run the project, I open a terminal in the project folder and run:

```bash
python app.py

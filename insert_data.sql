-- Insert authors
INSERT INTO authors (name, country) VALUES
('J. K. Rowling', 'United Kingdom'),
('Brandon Sanderson', 'United States'),
('Agatha Christie', 'United Kingdom');

-- Insert members
INSERT INTO members (full_name, join_date) VALUES
('Alice Johnson', '2024-01-10'),
('Brian Smith',   '2024-02-05'),
('Carla Rivera',  '2024-03-20');

-- Insert books
INSERT INTO books (title, author_id, published_year, genre) VALUES
('Harry Potter and the Sorcerer''s Stone', 1, 1997, 'Fantasy'),
('Harry Potter and the Chamber of Secrets', 1, 1998, 'Fantasy'),
('Mistborn: The Final Empire', 2, 2006, 'Fantasy'),
('The Way of Kings', 2, 2010, 'Fantasy'),
('Murder on the Orient Express', 3, 1934, 'Mystery');

-- Insert loans
INSERT INTO loans (book_id, member_id, loan_date, due_date, return_date) VALUES
(1, 1, '2024-04-01', '2024-04-15', '2024-04-10'),
(2, 1, '2024-04-20', '2024-05-05', NULL),         -- still checked out
(3, 2, '2024-04-05', '2024-04-19', '2024-04-22'), -- returned late
(4, 3, '2024-05-01', '2024-05-15', NULL),
(5, 2, '2024-05-03', '2024-05-17', '2024-05-16');

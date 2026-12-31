-- Creates the teacher list. Replace the example rows with your own
-- in a local copy named teacher_emails.sql (ignored by git).
CREATE DATABASE emails;
USE emails;

CREATE TABLE teachers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL
);

INSERT INTO teachers (name, email) VALUES ('Example Teacher', 'teacher@example.com');
INSERT INTO teachers (name, email) VALUES ('Second Teacher', 'teacher2@example.com');

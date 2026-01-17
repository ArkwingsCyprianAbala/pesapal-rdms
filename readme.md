# Mini RDBMS with REPL (Python)

A beginner-friendly mini Relational Database Management System (RDBMS) built in Python.  
The project implements a simple SQL parser, execution engine, schema validation, indexing,
file-based storage, and an interactive REPL exposed through a Flask web interface.

The goal of this project is to understand how databases work internally rather than just
how to use them.

---

## Features

- Custom SQL-like language
- SQL Parser supporting:
  - CREATE TABLE
  - INSERT
  - SELECT
  - UPDATE
  - DELETE
- Schema validation (INT, TEXT, NULL handling)
- Primary key and unique constraints
- File-based storage engine
- Basic indexing for faster lookups
- Interactive REPL (Read–Eval–Print Loop)
- Flask-powered web interface
- Clean and beginner-friendly architecture

---

## What This Project Teaches

- How SQL queries are parsed
- How CRUD operations work internally
- How schemas and constraints are enforced
- Why indexes improve performance
- How a REPL system works
- How backend systems are structured

---

## Project Structure

pesapal-rdms/
├── web/
│   ├── app.py
│   └── templates/
│       └── index.html
├── rdbms/
│   ├── parser.py
│   ├── executor.py
│   ├── schema.py
│   ├── storage.py
│   ├── index.py
│   └── __init__.py
├── data/
├── requirements.txt
└── README.md

---

## Installation

1. Clone the repository

git clone https://github.com/ArkwingsCyprianAbala/pesapal-rdms.git  
cd pesapal-rdms

2. Create and activate a virtual environment

python3 -m venv venv  
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

---

## Running the Application

python3 web/app.py

Open your browser and visit:

http://127.0.0.1:5000

You will see an interactive SQL REPL interface.

---

## Example Usage

Create a table

CREATE TABLE users (id INT PRIMARY, name TEXT UNIQUE);

Insert data

INSERT INTO users VALUES (NULL, 'Alice');
INSERT INTO users VALUES (NULL, 'Bob');

Select data

SELECT * FROM users;
SELECT name FROM users WHERE id = 1;

Update data

UPDATE users SET name='Charlie' WHERE id=2;

Delete data

DELETE FROM users WHERE id=1;

---

## REPL Explanation

The system follows the Read–Eval–Print Loop model:

Read    – Accepts SQL input  
Parse   – Converts SQL into structured commands  
Evaluate– Executes commands on stored data  
Print   – Displays results  
Loop    – Waits for the next command  

This makes the database interactive and easy to experiment with.

---

## Architecture Overview

User Input  
  ↓  
SQL Parser  
  ↓  
Executor  
  ↓  
Schema Validator → Index Manager  
  ↓  
Storage Engine  
  ↓  
Output  

Each component is isolated and focused on a single responsibility.

---

## Tech Stack

- Python 3
- Flask
- Regular Expressions
- JSON-based storage

---

## Limitations

- No JOIN support
- No transactions
- No concurrency handling
- No advanced query optimization

These limitations are intentional to keep the project educational.

---

## Future Improvements

- JOIN operations
- Transactions (BEGIN / COMMIT)
- Authentication and permissions
- Advanced indexing strategies
- CLI-based REPL
- Query optimization

---

## AI Usage Disclosure

AI tools were used for guidance and explanations.
All code was written, tested, and fully understood by the author.

---

## License

MIT License

---

## Author

Arkwings Cyprian Abala  
Backend Developer | Python | Node.js | Systems Design

Built to demonstrate problem-solving, learning ability, and backend engineering fundamentals.

from rdbms.executor import Executor

db = Executor()

# Insert test data
db.insert("users", [2, "Alice"])
db.insert("users", [3, "Bob"])

# SELECT *
print(db.select("users", ["*"]))

# SELECT specific column
print(db.select("users", ["name"]))

# SELECT with WHERE
print(db.select("users", ["name"], where=("id", 2)))

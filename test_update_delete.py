from rdbms.executor import Executor

db = Executor()

# UPDATE
updated = db.update("users", {"name": "UpdatedName"}, where=("id", 1))
print("Updated:", updated)

# DELETE
deleted = db.delete("users", where=("id", 3))
print("Deleted:", deleted)

# Verify
print(db.select("users", ["*"]))

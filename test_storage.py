#!/usr/bin/python3

from rdbms.storage import StorageEngine

db = StorageEngine()

schema = {
    "columns": {"id": "INT", "name": "TEXT"},
    "primary_key": "id",
    "unique": []
}

db.create_table("users", schema)
print(db.load_schema("users"))
#!/usr/bin/python3

from rdbms.schema import SchemaValidator
from rdbms.storage import StorageEngine
from rdbms.index import IndexManager


class Executor:
    def __init__(self):
        self.storage = StorageEngine()
        self.index_manager = IndexManager()

    # -------------------------
    # INSERT
    # -------------------------
    def insert(self, table, values):
        # Load schema and existing data
        schema = self.storage.load_schema(table)
        data = self.storage.load_data(table)

        columns = list(schema["columns"].keys())

        if len(values) != len(columns):
            raise ValueError("Column count does not match value count")

        # Build row as a dictionary: column -> value
        row = {}
        for col, val in zip(columns, values):
            row[col] = val

        # AUTO-INCREMENT primary key (assumes first column is PK)
        pk = schema.get("primary_key")
        if pk and row.get(pk) is None:
            max_id = max([r[pk] for r in data if r[pk] is not None], default=0)
            row[pk] = max_id + 1

        # Validate row
        validator = SchemaValidator(schema)
        validator.validate_row(row)

        # Save data
        data.append(row)
        self.storage.save_data(table, data)

        # Rebuild indexes
        for column in schema.get("unique", []):
            self.index_manager.create_index(table, column, data)

    # -------------------------
    # SELECT
    # -------------------------
    def select(self, table, columns=None, where=None):
        schema = self.storage.load_schema(table)
        data = self.storage.load_data(table)

        # WHERE filtering
        if where:
            column, value = where
            index = self.index_manager.load_index(table, column)

            if index and value in index:
                data = [data[i] for i in index[value]]
            else:
                data = [row for row in data if row.get(column) == value]

        # Column projection
        if columns and columns != ["*"]:
            return [{col: row.get(col) for col in columns} for row in data]

        return data

    # -------------------------
    # UPDATE
    # -------------------------
    def update(self, table, updates, where=None):
        schema = self.storage.load_schema(table)
        data = self.storage.load_data(table)

        updated_count = 0

        for row in data:
            if where:
                where_col, where_val = where
                if row.get(where_col) != where_val:
                    continue

            for col, new_value in updates.items():
                if col not in schema["columns"]:
                    raise ValueError(f"Unknown column {col}")
                row[col] = new_value

            # Validate updated row
            validator = SchemaValidator(schema)
            validator.validate_row(row)

            updated_count += 1

        self.storage.save_data(table, data)

        # Rebuild indexes
        for column in schema.get("unique", []):
            self.index_manager.create_index(table, column, data)

        return updated_count

    # -------------------------
    # DELETE
    # -------------------------
    def delete(self, table, where=None):
        if not where:
            raise ValueError("DELETE without WHERE is not allowed")

        data = self.storage.load_data(table)
        column, value = where

        new_data = [row for row in data if row.get(column) != value]
        deleted_count = len(data) - len(new_data)

        self.storage.save_data(table, new_data)

        # Rebuild indexes
        schema = self.storage.load_schema(table)
        for column in schema.get("unique", []):
            self.index_manager.create_index(table, column, new_data)

        return deleted_count

    # -------------------------
    # EXECUTE
    # -------------------------
    def execute(self, parsed):
        action = parsed["action"]

        if action == "create":
            self.storage.create_table(parsed["table"], parsed["schema"])
            return "OK"

        if action == "insert":
            self.insert(parsed["table"], parsed["values"])
            return "OK"

        if action == "select":
            return self.select(parsed["table"], parsed["columns"], parsed["where"])

        if action == "update":
            return self.update(parsed["table"], parsed["updates"], parsed["where"])

        if action == "delete":
            return self.delete(parsed["table"], parsed["where"])

        raise ValueError("Unknown action")

#!/usr/bin/python3
import re


class SQLParser:
    def parse(self, query):
        query = query.strip().rstrip(";")

        if query.upper().startswith("CREATE TABLE"):
            return self.parse_create(query)
        if query.upper().startswith("INSERT INTO"):
            return self.parse_insert(query)
        if query.upper().startswith("SELECT"):
            return self.parse_select(query)
        if query.upper().startswith("UPDATE"):
            return self.parse_update(query)
        if query.upper().startswith("DELETE"):
            return self.parse_delete(query)

        raise ValueError("Unsupported SQL command")

    # -------------------------
    # CREATE TABLE
    # -------------------------
    def parse_create(self, query):
        match = re.match(r"CREATE TABLE (\w+)\s*\((.+)\)", query, re.I)
        if not match:
            raise ValueError("Invalid CREATE TABLE syntax")

        table = match.group(1)
        columns_raw = match.group(2).split(",")

        columns = {}
        primary_key = None
        unique = []

        for col in columns_raw:
            parts = col.strip().split()
            name = parts[0]
            col_type = parts[1]

            columns[name] = col_type

            if "PRIMARY" in parts:
                primary_key = name
            if "UNIQUE" in parts:
                unique.append(name)

        return {
            "action": "create",
            "table": table,
            "schema": {
                "columns": columns,
                "primary_key": primary_key,
                "unique": unique
            }
        }

    # -------------------------
    # INSERT
    # -------------------------
    def parse_insert(self, query):
        match = re.match(r"INSERT INTO (\w+)\s+VALUES\s*\((.+)\)", query, re.I)
        if not match:
            raise ValueError("Invalid INSERT syntax")

        table = match.group(1)
        raw_values = match.group(2).split(",")
        values = []

        for v in raw_values:
            v = v.strip()

            # Handle NULL
            if v.upper() == "NULL":
                values.append(None)

            # Handle quoted strings
            elif v.startswith("'") and v.endswith("'"):
                values.append(v[1:-1])

            # Handle integers
            elif v.isdigit():
                values.append(int(v))

            else:
                raise ValueError(f"Invalid value in INSERT: {v}")

        return {
            "action": "insert",
            "table": table,
            "values": values
        }

    # -------------------------
    # SELECT
    # -------------------------
    def parse_select(self, query):
        match = re.match(
            r"SELECT (.+) FROM (\w+)(?: WHERE (\w+) = (.+))?",
            query,
            re.I
        )
        if not match:
            raise ValueError("Invalid SELECT syntax")

        columns = [c.strip() for c in match.group(1).split(",")]
        table = match.group(2)

        where = None
        if match.group(3):
            value = match.group(4).strip()

            if value.upper() == "NULL":
                value = None
            elif value.startswith("'") and value.endswith("'"):
                value = value[1:-1]
            elif value.isdigit():
                value = int(value)
            else:
                raise ValueError("Invalid WHERE value")

            where = (match.group(3), value)

        return {
            "action": "select",
            "table": table,
            "columns": columns,
            "where": where
        }

    # -------------------------
    # UPDATE
    # -------------------------
    def parse_update(self, query):
        match = re.match(
            r"UPDATE (\w+) SET (\w+)=(.+) WHERE (\w+)=(.+)",
            query,
            re.I
        )
        if not match:
            raise ValueError("Invalid UPDATE syntax")

        table = match.group(1)
        column = match.group(2)

        value = match.group(3).strip()
        if value.upper() == "NULL":
            value = None
        elif value.startswith("'") and value.endswith("'"):
            value = value[1:-1]
        elif value.isdigit():
            value = int(value)
        else:
            raise ValueError("Invalid UPDATE value")

        where_value = match.group(5).strip()
        if where_value.upper() == "NULL":
            where_value = None
        elif where_value.startswith("'") and where_value.endswith("'"):
            where_value = where_value[1:-1]
        elif where_value.isdigit():
            where_value = int(where_value)
        else:
            raise ValueError("Invalid WHERE value")

        return {
            "action": "update",
            "table": table,
            "updates": {column: value},
            "where": (match.group(4), where_value)
        }

    # -------------------------
    # DELETE
    # -------------------------
    def parse_delete(self, query):
        match = re.match(
            r"DELETE FROM (\w+) WHERE (\w+)=(.+)",
            query,
            re.I
        )
        if not match:
            raise ValueError("Invalid DELETE syntax")

        value = match.group(3).strip()
        if value.upper() == "NULL":
            value = None
        elif value.startswith("'") and value.endswith("'"):
            value = value[1:-1]
        elif value.isdigit():
            value = int(value)
        else:
            raise ValueError("Invalid DELETE value")

        return {
            "action": "delete",
            "table": match.group(1),
            "where": (match.group(2), value)
        }

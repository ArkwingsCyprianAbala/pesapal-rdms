#!/usr/bin/python3

class SchemaValidator:
    """
    Ensures that the data is valid before it gets stored.
    Checks that each item matches the blueprint before it is allowed in
    """

    def __init__(self, schema):
        self.schema = schema

    def validate_row(self, row):
        for column, value in row.items():
            col_type = self.schema["columns"][column]

            # Allow NULL for any column
            if value is None:
                continue

            # INT validation
            if col_type.upper() == "INT":
                if not isinstance(value, int):
                    raise TypeError(f"{column} must be INT")

            # TEXT validation
            elif col_type.upper() == "TEXT":
                if not isinstance(value, str):
                    raise TypeError(f"{column} must be TEXT")

            else:
                raise TypeError(f"Unsupported column type: {col_type}")

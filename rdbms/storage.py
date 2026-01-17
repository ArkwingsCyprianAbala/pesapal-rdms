#!/usr/bin/python3

import os
import json

DATA_DIR = "data"


class StorageEngine:
    """
    Storage of python dictionaries in Json files
    and loading them back as python objects
    """

    def __init__(self):
        os.makedirs(DATA_DIR, exist_ok=True)

    def create_table(self, table_name, schema):
        """
        Created tables to store user data in form of JSON
        """
        table_path = os.path.join(DATA_DIR, table_name)
        os.makedirs(table_path, exist_ok=True)

        with open(os.path.join(table_path, "schema.json"), "w") as f:
            json.dump(schema, f, indent=4)

        with open(os.path.join(table_path, "data.json"), "w") as f:
            json.dump([], f)

    def load_schema(self, table_name):
        """
        Loads schema information from the JSON files
        """

        with open(f"{DATA_DIR}/{table_name}/schema.json") as f:
            return json.load(f)

    def load_data(self, table_name):
        """
        Load user data in relation to the schema format from the JSON files
        """
        with open(f"{DATA_DIR}/{table_name}/data.json") as f:
            return json.load(f)

    def save_data(self, table_name, rows):
        """
        Saving User data into the JSON files
        """
        with open(f"{DATA_DIR}/{table_name}/data.json", "w") as f:
            json.dump(rows, f, indent=4)

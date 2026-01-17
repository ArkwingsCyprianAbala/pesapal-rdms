#!/usr/bin/python3

import os
import json

DATA_DIR = "data"


class IndexManager:
    """
    Handles indexes to make searching much faster
    """
    
    def index_path(self, table, column):
        return f"{DATA_DIR}/{table}/indexes/{column}.idx"

    def create_index(self, table, column, data):
        index_dir = f"{DATA_DIR}/{table}/indexes"
        os.makedirs(index_dir, exist_ok=True)

        index = {}
        for i, row in enumerate(data):
            value = row.get(column)
            index.setdefault(value, []).append(i)

        with open(self.index_path(table, column), "w") as f:
            json.dump(index, f, indent=4)

    def load_index(self, table, column):
        path = self.index_path(table, column)
        if not os.path.exists(path):
            return None

        with open(path) as f:
            return json.load(f)

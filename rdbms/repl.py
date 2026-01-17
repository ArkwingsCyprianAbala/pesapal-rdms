#!/usr/bin/python3


from rdbms.parser import SQLParser
from rdbms.executor import Executor


class RDBMSRepl:
    def __init__(self):
        self.parser = SQLParser()
        self.executor = Executor()

    def start(self):
        print("Welcome to Pesapal RDBMS")
        print("Type 'exit' or 'quit' to leave\n")

        while True:
            try:
                query = input("rdbms> ").strip()
                if not query:
                    continue

                if query.lower() in ("exit", "quit"):
                    print("Bye 👋")
                    break

                parsed = self.parser.parse(query)
                result = self.executor.execute(parsed)

                self.print_result(result)

            except Exception as e:
                print(f"Error: {e}")

    def print_result(self, result):
        if result == "OK":
            print("OK")
            return

        if isinstance(result, list):
            if not result:
                print("(empty)")
                return

            headers = result[0].keys()
            print(" | ".join(headers))

            for row in result:
                print(" | ".join(str(v) for v in row.values()))

if __name__ == "__main__":
    RDBMSRepl().start()

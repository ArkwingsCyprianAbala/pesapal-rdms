from flask import Flask, request, redirect, url_for
from rdbms.parser import SQLParser
from rdbms.executor import Executor

app = Flask(__name__)
parser = SQLParser()
db = Executor()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        query = f"INSERT INTO users VALUES (NULL, '{name}');"
        parsed = parser.parse(query)
        db.execute(parsed)
        return redirect(url_for("index"))

    parsed = parser.parse("SELECT * FROM users;")
    users = db.execute(parsed)

    html = "<h1>Users</h1>"
    html += """
    <form method="post">
        <input name="name" placeholder="Name" required>
        <button>Add</button>
    </form>
    <ul>
    """

    for u in users:
        html += f"<li>{u['name']} \
            <a href='/delete/{u['id']}'>Delete</a></li>"

    html += "</ul>"
    return html


@app.route("/delete/<int:user_id>")
def delete(user_id):
    query = f"DELETE FROM users WHERE id={user_id};"
    parsed = parser.parse(query)
    db.execute(parsed)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)

import os, sqlite3
from flask import Flask, request, jsonify, render_template

def create_app(db_path=None):
    app = Flask(__name__)
    app.config["DB_PATH"] = db_path or os.environ.get("DB_PATH", "students.db")

    def db():
        c = sqlite3.connect(app.config["DB_PATH"])
        c.row_factory = sqlite3.Row
        return c

    with db() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, email TEXT NOT NULL, course TEXT)""")

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/students")
    def list_students():
        with db() as c:
            rows = c.execute("SELECT * FROM students").fetchall()
        return jsonify([dict(r) for r in rows])

    @app.post("/students")
    def add_student():
        d = request.get_json()
        with db() as c:
            cur = c.execute("INSERT INTO students(name,email,course) VALUES(?,?,?)",
                            (d["name"], d["email"], d.get("course", "")))
        return jsonify({"id": cur.lastrowid, **d}), 201

    @app.put("/students/<int:sid>")
    def update_student(sid):
        d = request.get_json()
        with db() as c:
            c.execute("UPDATE students SET name=?, email=?, course=? WHERE id=?",
                      (d["name"], d["email"], d.get("course", ""), sid))
        return jsonify({"id": sid, **d})

    @app.delete("/students/<int:sid>")
    def delete_student(sid):
        with db() as c:
            c.execute("DELETE FROM students WHERE id=?", (sid,))
        return "", 204

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

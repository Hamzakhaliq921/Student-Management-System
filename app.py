import os, sqlite3
from flask import Flask, request, jsonify

PAGE = """<!doctype html><title>Student Management System</title>
<h1>Student Management System</h1>
<input id=n placeholder=Name> <input id=e placeholder=Email> <input id=c placeholder=Course>
<button onclick=add()>Add</button>
<ul id=list></ul>
<script>
async function load(){let r=await fetch('/students');let d=await r.json();
 list.innerHTML=d.map(s=>`<li>${s.id}. ${s.name} (${s.email}) - ${s.course}
 <button onclick="upd(${s.id})">Update</button>
 <button onclick="del(${s.id})">Delete</button></li>`).join('')}
async function add(){await fetch('/students',{method:'POST',headers:{'Content-Type':'application/json'},
 body:JSON.stringify({name:n.value,email:e.value,course:c.value})});load()}
async function upd(id){let name=prompt('New name?');if(!name)return;
 await fetch('/students/'+id,{method:'PUT',headers:{'Content-Type':'application/json'},
 body:JSON.stringify({name:name,email:e.value||'updated@mail.com',course:c.value})});load()}
async function del(id){await fetch('/students/'+id,{method:'DELETE'});load()}
load()
</script>"""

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
        return PAGE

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

from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
DB_FILE = "todo.db"

def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                text     TEXT    NOT NULL,
                done     INTEGER NOT NULL DEFAULT 0,
                priority TEXT    NOT NULL DEFAULT 'normal',
                created  TEXT    NOT NULL
            )
        """)
        db.commit()

@app.route("/")
def index():
    db = get_db()
    tasks = db.execute(
        "SELECT * FROM tasks ORDER BY done ASC, id DESC"
    ).fetchall()
    total      = len(tasks)
    done_count = sum(1 for t in tasks if t["done"])
    return render_template("index.html", tasks=tasks,
                           total=total, done_count=done_count)

@app.route("/add", methods=["POST"])
def add_task():
    text     = request.form.get("task", "").strip()
    priority = request.form.get("priority", "normal")
    if text:
        db = get_db()
        db.execute(
            "INSERT INTO tasks (text, priority, created) VALUES (?, ?, ?)",
            (text, priority, datetime.now().strftime("%d %b %Y"))
        )
        db.commit()
    return redirect(url_for("index"))

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    db = get_db()
    task = db.execute("SELECT done FROM tasks WHERE id=?", (task_id,)).fetchone()
    if task:
        db.execute("UPDATE tasks SET done=? WHERE id=?",
                   (0 if task["done"] else 1, task_id))
        db.commit()
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    db.commit()
    return redirect(url_for("index"))

@app.route("/clear-done", methods=["POST"])
def clear_done():
    db = get_db()
    db.execute("DELETE FROM tasks WHERE done=1")
    db.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)

import os

import psycopg
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)


def query(sql, params=()):
    """Ruleaza o interogare si intoarce randurile (daca exista)."""
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        cur = conn.execute(sql, params)
        return cur.fetchall() if cur.description else []


@app.get("/")
def index():
    tasks = query("SELECT id, title, done FROM tasks ORDER BY done, id DESC")
    return render_template("index.html", tasks=tasks)


@app.post("/add")
def add():
    title = request.form.get("title", "").strip()
    if title:
        query("INSERT INTO tasks (title) VALUES (%s)", (title[:200],))
    return redirect(url_for("index"))


@app.post("/toggle/<int:task_id>")
def toggle(task_id):
    query("UPDATE tasks SET done = NOT done WHERE id = %s", (task_id,))
    return redirect(url_for("index"))


@app.post("/delete/<int:task_id>")
def delete(task_id):
    query("DELETE FROM tasks WHERE id = %s", (task_id,))
    return redirect(url_for("index"))
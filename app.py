import os
import sqlite3
from contextlib import closing

from flask import Flask, redirect, render_template_string, request
from flask_wtf.csrf import CSRFProtect

app = Flask(__name__)
app.config["SECRET_KEY"] = os.urandom(32)
CSRFProtect(app)

PAGE = """
<h1>My To-Do List</h1>
<form method="post" action="/add">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <input name="title" placeholder="New task" required maxlength="100">
  <button>Add task</button>
</form>
<ul>
{% for task in tasks %}
  <li>{{ task[1] }}
    <form method="post" action="/delete/{{ task[0] }}" style="display:inline">
      <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
      <button>Done</button>
    </form>
  </li>
{% endfor %}
</ul>
"""


def run_query(sql, params=()):
    with closing(sqlite3.connect(os.environ.get("DB_PATH", "todo.db"))) as db:
        with db:
            return db.execute(sql, params).fetchall()


run_query("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL)")


@app.get("/")
def home():
    return render_template_string(PAGE, tasks=run_query("SELECT id, title FROM tasks"))


@app.post("/add")
def add():
    title = request.form.get("title", "").strip()[:100]
    if title:
        run_query("INSERT INTO tasks (title) VALUES (?)", (title,))
    return redirect("/")


@app.post("/delete/<int:task_id>")
def delete(task_id):
    run_query("DELETE FROM tasks WHERE id = ?", (task_id,))
    return redirect("/")

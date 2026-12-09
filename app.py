"""Simple Flask todo application with in-memory storage."""

from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# In-memory todo list (resets on server restart)
todos = []


@app.route("/")
def home():
    """Render the todo list page."""
    return render_template("index.html", todos=todos)


@app.route("/add", methods=["POST"])
def add():
    """Add a new task from form data."""
    task = request.form.get("task")
    if task:
        todos.append(task)
    return redirect("/")


@app.route("/delete/<int:index>")
def delete(index):
    """Delete a task by index if valid."""
    if 0 <= index < len(todos):
        todos.pop(index)
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

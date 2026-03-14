"""
Flask Todo List application.

This module implements a simple web app for managing
daily tasks using Bootstrap styling.

Features includes:
- adding new task
- update existing task
- delete existing task
- flash messages for user feedback

Routes:
- '/': main page for showing all tasks using form
- '/update/<int:id>': update task by id
- '/delete/<int:id>': delete task by id
"""

from flask import Flask, render_template, request, redirect, url_for, flash


app = Flask(__name__)
app.config.from_mapping(SECRET_KEY="dev")


fake_db = [
    {
        "id": 1,
        "title": "Wake up",
        "completed": True,
    },
{
        "id": 2,
        "title": "Make coffee",
        "completed": True,
    },
{
        "id": 3,
        "title": "Coding",
        "completed": False,
    },
]

def get_last_id():
    if len(fake_db) > 0:
        return max(todo["id"] for todo in fake_db) + 1
    else:
        return 1


@app.route("/")
def home():
    all_is_completed = all(todo["completed"] for todo in fake_db)

    return render_template("index.html",
                            todo_list=fake_db,
                            all_is_completed=all_is_completed)


@app.route("/app", methods=["POST"])
def create_todo():
    title = request.form.get("title", "").strip()
    if title:
        fake_db.append({
            "id": get_last_id(),
            "title": title,
            "completed": False
        })
    else:
        flash("Todo cannot be empty!", "error")

    return redirect(url_for("home"))


@app.route("/update/<int:id>")
def update(id):
    for todo in fake_db:
        if todo["id"] == id:
            todo["completed"] = not todo["completed"]
            break
    else:
        flash("There's no task with this id", "error")

    return redirect(url_for("home"))


@app.route("/delete/<int:id>")
def delete(id):
    for todo in fake_db:
        if todo["id"] == id:
            fake_db.remove(todo)
            break
    else:
        flash("There's no task with this id", "error")

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request, redirect
from models import db, Task

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.route("/")
def index():
    tasks = Task.query.all()

    return render_template(
        "index.html",
        tasks=tasks
    )


@app.route("/add", methods=["POST"])
def add_task():

    title = request.form["title"]

    priority = request.form["priority"]

    task = Task(
        title=title,
        priority=priority
    )

    db.session.add(task)

    db.session.commit()

    return redirect("/")



@app.route("/delete/<int:id>")
def delete_task(id):

    task = Task.query.get_or_404(id)

    db.session.delete(task)

    db.session.commit()

    return redirect("/")


@app.route("/complete/<int:id>")
def complete_task(id):

    task = Task.query.get_or_404(id)

    task.completed = True

    db.session.commit()

    return redirect("/")



@app.route("/priority/<int:id>", methods=["POST"])
def update_priority(id):

    task = Task.query.get_or_404(id)

    task.priority = request.form["priority"]

    db.session.commit()

    return redirect("/")



if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(
    host="0.0.0.0",
    port=5000,
    debug=False
)

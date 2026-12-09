from flask import (
    Flask,
    render_template,
    request,
    redirect
)

from models import db
from viewer import Viewer
from task_reporter import TaskReporter

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///tasks.db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/")
def index():

    return render_template(
        "index.html",
        tasks=Viewer.get_all_tasks(),
        report=TaskReporter.get_report()
    )


@app.route("/add", methods=["POST"])
def add_task():

    Viewer.add_task(
        request.form["title"],
        request.form["priority"]
    )

    return redirect("/")


@app.route("/delete/<int:id>")
def delete_task(id):

    Viewer.delete_task(id)

    return redirect("/")


@app.route("/complete/<int:id>")
def complete_task(id):

    Viewer.complete_task(id)

    return redirect("/")


@app.route("/priority/<int:id>", methods=["POST"])
def update_priority(id):

    Viewer.update_priority(
        id,
        request.form["priority"]
    )

    return redirect("/")


@app.route("/report")
def report():

    report_data = {
        "total_tasks":
            TaskReporter.get_total_tasks(),

        "completed_tasks":
            TaskReporter.get_completed_tasks(),

        "incomplete_tasks":
            TaskReporter.get_incomplete_tasks(),

        "completion_rate":
            TaskReporter.get_completion_rate(),

        "high_priority":
            TaskReporter.get_priority_count("High"),

        "medium_priority":
            TaskReporter.get_priority_count("Medium"),

        "low_priority":
            TaskReporter.get_priority_count("Low")
    }

    return report_data


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
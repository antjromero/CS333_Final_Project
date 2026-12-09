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


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)

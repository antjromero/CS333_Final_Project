from app import app
from models import db, Task

with app.app_context():

    task = Task(
        title="Finish Project",
        priority="High"
    )

    db.session.add(task)
    db.session.commit()

    task2 = Task(
        title="Start Project",
        priority="High"
    )

    db.session.add(task2)
    db.session.commit()

    print("Task Added")
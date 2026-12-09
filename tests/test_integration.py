import pytest

from app import app
from models import db, Task
from viewer import Viewer
from task_reporter import TaskReporter


@pytest.fixture
def test_app():

    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with app.app_context():

        db.drop_all()
        db.create_all()

        yield

        db.session.remove()
        db.drop_all()




def test_add_task_and_generate_report(test_app):

    Viewer.add_task(
        "Homework",
        "High"
    )

    Viewer.add_task(
        "Laundry",
        "Low"
    )

    assert TaskReporter.get_total_tasks() == 2

    report = TaskReporter.get_report()

    assert report["total_tasks"] == 2
    assert report["completed_tasks"] == 0
    assert report["incomplete_tasks"] == 2




def test_complete_task_updates_report(test_app):

    Viewer.add_task(
        "Study Flask",
        "Medium"
    )

    task = Viewer.get_all_tasks()[0]

    Viewer.complete_task(task.id)

    assert (
        TaskReporter.get_completed_tasks()
        == 1
    )

    assert (
        TaskReporter.get_incomplete_tasks()
        == 0
    )



def test_priority_reporting(test_app):

    Viewer.add_task(
        "Task 1",
        "High"
    )

    Viewer.add_task(
        "Task 2",
        "High"
    )

    Viewer.add_task(
        "Task 3",
        "Low"
    )

    report = TaskReporter.get_report()

    assert report["high_priority"] == 2
    assert report["low_priority"] == 1



def test_priority_update_affects_report(test_app):

    Viewer.add_task(
        "Homework",
        "Low"
    )

    task = Viewer.get_all_tasks()[0]

    Viewer.update_priority(
        task.id,
        "High"
    )

    report = TaskReporter.get_report()

    assert report["high_priority"] == 1
    assert report["low_priority"] == 0




def test_delete_task_affects_report(test_app):

    Viewer.add_task(
        "Homework",
        "High"
    )

    Viewer.add_task(
        "Laundry",
        "Low"
    )

    task = Viewer.get_all_tasks()[0]

    Viewer.delete_task(task.id)

    report = TaskReporter.get_report()

    assert report["total_tasks"] == 1



def test_completion_percentage(test_app):

    Viewer.add_task(
        "Task 1",
        "High"
    )

    Viewer.add_task(
        "Task 2",
        "High"
    )

    Viewer.add_task(
        "Task 3",
        "Low"
    )

    tasks = Viewer.get_all_tasks()

    Viewer.complete_task(tasks[0].id)
    Viewer.complete_task(tasks[1].id)

    assert (
        TaskReporter.get_completion_rate()
        == 66.67
    )




